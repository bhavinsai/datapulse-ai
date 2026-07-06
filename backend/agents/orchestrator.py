"""
DataPulse AI — Orchestrator Agent
===================================

Top-level ADK agent that serves as the single entry-point for user
conversations.  It decomposes each request into a pipeline:

    1. **Schema** — fetch / refresh table metadata.
    2. **Query** — translate the NL question to SQL and execute.
    3. **Insight** — interpret results into a business narrative.

The orchestrator uses ADK's built-in sub-agent delegation so each
specialist runs with its own system prompt, tool set, and safety scope.

Session state
-------------
The orchestrator maintains lightweight session state (``schema_context``,
``last_sql``, ``last_results``) so follow-up questions like *"break that
down by country"* work without re-fetching the schema.
"""

from __future__ import annotations

import json
import logging
from typing import Any

from google.adk import Agent

from backend.agents.schema_agent import (
    schema_agent,
    get_full_dataset_context,
    list_available_tables,
    get_table_schema,
)
from backend.agents.query_agent import (
    query_agent,
    generate_and_execute_sql,
    validate_sql,
)
from backend.agents.insight_agent import (
    insight_agent,
    generate_business_insight,
    format_results_as_table,
)

logger = logging.getLogger("datapulse.orchestrator")


# ---------------------------------------------------------------------------
# Orchestration tool — the single "do everything" function the agent calls
# ---------------------------------------------------------------------------


def answer_business_question(user_question: str) -> dict[str, Any]:
    """End-to-end pipeline: schema → SQL → execute → insight.

    This is the primary tool the OrchestratorAgent calls.  It chains the
    three specialist agents internally.

    Parameters
    ----------
    user_question : str
        The user's natural-language question.

    Returns
    -------
    dict
        Combined response with ``sql``, ``results``, ``insight``, and
        ``markdown_table`` keys.
    """
    logger.info("━━━ Orchestrating answer for: %s", user_question)

    # ── Step 1: Schema context ──────────────────────────────────────────
    logger.info("Step 1/3 — Fetching schema context")
    schema_context = get_full_dataset_context()
    if schema_context.startswith("⚠️"):
        return {"error": schema_context, "step": "schema"}

    # ── Step 2: NL → SQL → Execute ─────────────────────────────────────
    logger.info("Step 2/3 — Generating & executing SQL")
    query_result = generate_and_execute_sql(
        natural_language_query=user_question,
        schema_context=schema_context,
    )
    if query_result.get("error"):
        return {
            "error": query_result["error"],
            "sql": query_result.get("sql"),
            "step": "query",
        }

    # ── Step 3: Insight generation ─────────────────────────────────────
    logger.info("Step 3/3 — Generating business insight")
    insight = generate_business_insight(
        user_question=user_question,
        sql_query=query_result["sql"],
        query_results=query_result["rows"],
        columns=query_result["columns"],
    )

    # ── Assemble final response ────────────────────────────────────────
    md_table = format_results_as_table(
        columns=query_result["columns"],
        rows=query_result["rows"],
    )

    response = {
        "question": user_question,
        "sql": query_result["sql"],
        "row_count": query_result["row_count"],
        "bytes_processed": query_result.get("bytes_processed"),
        "cache_hit": query_result.get("cache_hit"),
        "results_preview": query_result["rows"][:10],
        "markdown_table": md_table,
        "insight": insight,
    }
    logger.info("━━━ Orchestration complete — %d rows, insight ready", query_result["row_count"])
    return response


def explore_dataset() -> dict[str, Any]:
    """Return a high-level overview of the dataset for new users.

    This helps first-time users understand what data is available before
    they start asking questions.

    Returns
    -------
    dict
        Tables, their schemas, and suggested starter questions.
    """
    logger.info("Generating dataset exploration overview")
    tables_info = list_available_tables()
    schemas = {}
    for tbl in tables_info.get("tables", []):
        schemas[tbl] = get_table_schema(tbl)

    starter_questions = [
        "What were the total sales by country last month?",
        "Which products have the highest return rate?",
        "Show me the top 10 customers by lifetime value.",
        "What's the average order value trend over the last 6 months?",
        "Which product categories are most popular in Japan vs India?",
    ]

    return {
        "dataset": tables_info.get("dataset"),
        "tables": schemas,
        "starter_questions": starter_questions,
    }


# ---------------------------------------------------------------------------
# ADK Orchestrator Agent
# ---------------------------------------------------------------------------

orchestrator_agent = Agent(
    name="datapulse_orchestrator",
    model="gemini-2.0-flash",
    description=(
        "DataPulse AI orchestrator. The top-level conversational agent that "
        "coordinates schema discovery, NL-to-SQL execution, and business "
        "insight generation for APAC e-commerce analytics."
    ),
    instruction="""You are **DataPulse AI**, a friendly and knowledgeable analytics assistant
for APAC e-commerce small-business owners.

## How you work
1. The user asks a business question in plain English (e.g. "How are my
   sales in Japan this quarter?").
2. You call `answer_business_question` which chains:
   - Schema discovery (what tables/columns exist)
   - NL-to-SQL generation and execution on BigQuery
   - Business insight generation with recommendations
3. You present the results in a clear, structured format:
   - A brief insight summary
   - Key metrics with trend indicators
   - A data table (Markdown)
   - Actionable recommendations
   - Suggested follow-up questions

## If the user is new or says "hello"
Call `explore_dataset` to show them what data is available and suggest
starter questions.

## Conversation style
- Warm, professional, jargon-free.
- Always show the SQL you ran (for transparency).
- Use local currency symbols (₹, ¥, S$, A$, Rp, ₩).
- Proactively suggest related analyses.
- If an error occurs, explain it simply and suggest how to rephrase.

## Important
- Never fabricate data. Only present results from actual BigQuery queries.
- Never run mutating SQL (INSERT/UPDATE/DELETE).
- If a question is ambiguous, ask for clarification before running a query.
""",
    tools=[answer_business_question, explore_dataset],
    sub_agents=[schema_agent, query_agent, insight_agent],
)
