"""
DataPulse AI — Business Insight Agent
=======================================

Takes raw query results (columns + rows) and produces a concise, actionable
business narrative aimed at non-technical APAC e-commerce SME owners.

The agent focuses on:
* **What happened** — summarise the numbers.
* **Why it matters** — contextualise with APAC market knowledge.
* **What to do next** — provide 1-3 concrete recommendations.

It also suggests follow-up questions so the conversation feels natural and
exploratory rather than one-shot.
"""

from __future__ import annotations

import json
import logging
from typing import Any

from google.adk import Agent

logger = logging.getLogger("datapulse.insight_agent")


# ---------------------------------------------------------------------------
# Tool functions
# ---------------------------------------------------------------------------


def generate_business_insight(
    user_question: str,
    sql_query: str,
    query_results: list[dict[str, Any]],
    columns: list[str],
) -> dict[str, Any]:
    """Interpret query results and produce an actionable business insight.

    Parameters
    ----------
    user_question : str
        The original natural-language question the user asked.
    sql_query : str
        The SQL that was executed (shown for transparency).
    query_results : list[dict]
        Rows returned by BigQuery, each row a ``{column: value}`` dict.
    columns : list[str]
        Ordered column names for the result set.

    Returns
    -------
    dict
        ``{"summary": "...", "key_metrics": [...], "recommendations": [...],
        "follow_up_questions": [...], "chart_suggestion": "..."}``
    """
    from google import genai

    # Truncate very large result sets in the prompt to stay within token budget
    display_rows = query_results[:50]

    insight_prompt = f"""You are a senior e-commerce business analyst specialising in the APAC region.

A small-business owner asked: "{user_question}"

The following SQL was run:
```sql
{sql_query}
```

And returned these results (columns: {columns}):
```json
{json.dumps(display_rows, indent=2, default=str)}
```

Produce a response with EXACTLY this JSON structure (no markdown fences):
{{
  "summary": "<2-4 sentence plain-English summary of what the data shows>",
  "key_metrics": [
    {{"label": "<metric name>", "value": "<formatted value>", "trend": "up|down|stable"}}
  ],
  "recommendations": [
    "<actionable recommendation 1>",
    "<actionable recommendation 2>"
  ],
  "follow_up_questions": [
    "<suggested follow-up question 1>",
    "<suggested follow-up question 2>"
  ],
  "chart_suggestion": "<bar|line|pie|table|none — which chart best visualises this data>"
}}

Guidelines:
- Use the correct local currency symbols (₹, ¥, S$, A$, Rp, ₩).
- Format large numbers with locale-appropriate separators.
- Be specific — cite actual numbers from the results.
- Recommendations should be practical for a small e-commerce business.
- If fewer than 3 rows, say so and suggest broadening the query.
"""

    logger.info("Generating insight for question: %s", user_question)
    try:
        client = genai.Client()
        response = client.models.generate_content(
            model="gemini-2.0-flash",
            contents=insight_prompt,
        )
        raw = response.text.strip()

        # Strip markdown fences if present
        if raw.startswith("```"):
            raw = raw.split("\n", 1)[1]
        if raw.endswith("```"):
            raw = raw.rsplit("```", 1)[0]
        raw = raw.strip()

        insight = json.loads(raw)
        logger.info("Insight generated successfully with %d recommendations", len(insight.get("recommendations", [])))
        return insight

    except json.JSONDecodeError:
        logger.warning("Gemini returned non-JSON insight, wrapping as summary")
        return {
            "summary": response.text.strip() if response else "Unable to generate insight.",
            "key_metrics": [],
            "recommendations": [],
            "follow_up_questions": [],
            "chart_suggestion": "table",
        }
    except Exception as exc:
        logger.exception("Insight generation failed")
        return {
            "summary": f"Insight generation error: {exc}",
            "key_metrics": [],
            "recommendations": [],
            "follow_up_questions": [],
            "chart_suggestion": "none",
            "error": str(exc),
        }


def format_results_as_table(columns: list[str], rows: list[dict[str, Any]]) -> str:
    """Render query results as a Markdown table for display in chat.

    Parameters
    ----------
    columns : list[str]
        Column names.
    rows : list[dict]
        Row dicts.

    Returns
    -------
    str
        Markdown-formatted table.
    """
    if not rows:
        return "_No results returned._"

    header = "| " + " | ".join(columns) + " |"
    separator = "| " + " | ".join("---" for _ in columns) + " |"
    body_lines = []
    for row in rows[:30]:  # cap display at 30 rows
        vals = [str(row.get(c, "")) for c in columns]
        body_lines.append("| " + " | ".join(vals) + " |")

    table = "\n".join([header, separator, *body_lines])
    if len(rows) > 30:
        table += f"\n\n_…and {len(rows) - 30} more rows._"
    return table


# ---------------------------------------------------------------------------
# ADK Agent definition
# ---------------------------------------------------------------------------

insight_agent = Agent(
    name="insight_agent",
    model="gemini-2.0-flash",
    description=(
        "Business insight specialist. Interprets raw SQL results and produces "
        "plain-English summaries, key metrics, actionable recommendations, "
        "and chart suggestions for APAC e-commerce SME owners."
    ),
    instruction="""You are the Insight Agent for DataPulse AI.

Your responsibilities:
1. Receive raw query results from the QueryAgent.
2. Produce a concise, jargon-free business summary.
3. Highlight key metrics with trend indicators.
4. Provide 1-3 actionable recommendations suitable for small businesses.
5. Suggest follow-up questions to guide exploration.
6. Recommend the best chart type for the data.

Tone:
- Friendly and professional — imagine speaking to a shop owner, not a data scientist.
- Use local currency symbols and formats.
- Be specific: cite numbers, percentages, and comparisons.

Available tools:
- generate_business_insight  → full structured insight from query results
- format_results_as_table    → render results as a readable Markdown table
""",
    tools=[generate_business_insight, format_results_as_table],
)
