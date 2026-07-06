"""
DataPulse AI — NL-to-SQL Query Agent
======================================

Translates natural-language business questions into BigQuery-compatible SQL,
executes the query, and returns structured results ready for visualisation or
further interpretation by the InsightAgent.

Safety guardrails
-----------------
* Only ``SELECT`` statements are permitted — ``INSERT / UPDATE / DELETE / DROP``
  are rejected before execution.
* A byte-billing limit (``maximum_bytes_billed``) is enforced to prevent
  runaway full-table scans.
* Query results are capped at ``MAX_RESULT_ROWS`` rows to keep payloads small.

Prompt engineering
------------------
The system prompt includes the live DDL context from SchemaAgent so Gemini
never has to guess column names.  We also inject APAC-specific hints (fiscal
calendars, timezone conventions, currency codes) to improve accuracy for the
target market.
"""

from __future__ import annotations

import json
import logging
import os
import re
from typing import Any

from google.adk import Agent
from google.cloud import bigquery

logger = logging.getLogger("datapulse.query_agent")

# ---------------------------------------------------------------------------
# Configuration
# ---------------------------------------------------------------------------

_BQ_PROJECT = os.getenv("GCP_PROJECT_ID", "")
_BQ_DATASET = os.getenv("BQ_DATASET", "datapulse_ecommerce")
_MAX_BYTES_BILLED = int(os.getenv("BQ_MAX_BYTES_BILLED", str(500 * 1024 * 1024)))  # 500 MB
MAX_RESULT_ROWS = int(os.getenv("BQ_MAX_RESULT_ROWS", "500"))

# Dangerous statement pattern — we block anything that is not a SELECT.
_UNSAFE_SQL_RE = re.compile(
    r"\b(INSERT|UPDATE|DELETE|DROP|TRUNCATE|ALTER|CREATE|MERGE|GRANT|REVOKE)\b",
    re.IGNORECASE,
)


def _get_bq_client() -> bigquery.Client:
    return bigquery.Client(project=_BQ_PROJECT)


# ---------------------------------------------------------------------------
# Tool functions
# ---------------------------------------------------------------------------


def generate_and_execute_sql(
    natural_language_query: str,
    schema_context: str,
) -> dict[str, Any]:
    """Generate BigQuery SQL from a natural-language question, execute it, and
    return the results.

    Parameters
    ----------
    natural_language_query : str
        The user's question in plain English, e.g.
        *"What were the top-selling products in India last quarter?"*
    schema_context : str
        DDL-style description of available tables and columns (provided by
        the SchemaAgent).

    Returns
    -------
    dict
        Keys: ``sql``, ``columns``, ``rows``, ``row_count``,
        ``bytes_processed``, ``error`` (if any).
    """
    # ------------------------------------------------------------------
    # Step 1 — Use Gemini to generate SQL
    # ------------------------------------------------------------------
    from google import genai

    gemini_client = genai.Client()

    generation_prompt = f"""You are an expert BigQuery SQL analyst for an APAC e-commerce platform.

### Available Schema
{schema_context}

### Rules
- Write a single BigQuery-compatible SELECT statement.
- Always fully qualify table names as `{_BQ_PROJECT}.{_BQ_DATASET}.<table>`.
- Use standard SQL (no legacy SQL).
- Prefer readable aliases and add comments for complex logic.
- Handle NULL values gracefully with COALESCE / IFNULL.
- For date filtering, use DATE or TIMESTAMP functions — never raw strings.
- When the user asks about "revenue" or "sales", use order_total or unit_price * quantity.
- Return ONLY the SQL query — no explanation, no markdown fences.

### User question
{natural_language_query}
"""

    logger.info("Generating SQL for: %s", natural_language_query)
    try:
        response = gemini_client.models.generate_content(
            model="gemini-2.0-flash",
            contents=generation_prompt,
        )
        raw_sql = response.text.strip()
    except Exception as exc:
        logger.exception("Gemini SQL generation failed")
        return {"error": f"SQL generation failed: {exc}", "sql": None, "rows": []}

    # Strip markdown fences if the model accidentally wraps them
    raw_sql = re.sub(r"^```(?:sql)?\s*", "", raw_sql)
    raw_sql = re.sub(r"\s*```$", "", raw_sql)
    raw_sql = raw_sql.strip()

    logger.info("Generated SQL:\n%s", raw_sql)

    # ------------------------------------------------------------------
    # Step 2 — Safety check
    # ------------------------------------------------------------------
    if _UNSAFE_SQL_RE.search(raw_sql):
        logger.warning("Blocked unsafe SQL: %s", raw_sql)
        return {
            "error": "Only SELECT queries are allowed. Mutating statements are blocked.",
            "sql": raw_sql,
            "rows": [],
        }

    # ------------------------------------------------------------------
    # Step 3 — Execute on BigQuery
    # ------------------------------------------------------------------
    try:
        client = _get_bq_client()
        job_config = bigquery.QueryJobConfig(
            maximum_bytes_billed=_MAX_BYTES_BILLED,
            use_query_cache=True,
        )
        query_job = client.query(raw_sql, job_config=job_config)
        result = query_job.result()

        columns = [field.name for field in result.schema]
        rows = [
            {col: _serialise(row[col]) for col in columns}
            for i, row in enumerate(result)
            if i < MAX_RESULT_ROWS
        ]

        stats = {
            "sql": raw_sql,
            "columns": columns,
            "rows": rows,
            "row_count": len(rows),
            "total_rows": result.total_rows,
            "bytes_processed": query_job.total_bytes_processed,
            "cache_hit": query_job.cache_hit,
        }
        logger.info(
            "Query returned %d rows (%.2f KB processed, cache=%s)",
            stats["row_count"],
            (stats["bytes_processed"] or 0) / 1024,
            stats["cache_hit"],
        )
        return stats

    except Exception as exc:
        logger.exception("BigQuery execution failed")
        return {"error": str(exc), "sql": raw_sql, "rows": []}


def validate_sql(sql: str) -> dict[str, Any]:
    """Dry-run a SQL statement to check for syntax errors without executing it.

    Parameters
    ----------
    sql : str
        The SQL to validate.

    Returns
    -------
    dict
        ``{"valid": True/False, "error": "..."}``
    """
    try:
        client = _get_bq_client()
        job_config = bigquery.QueryJobConfig(dry_run=True, use_query_cache=False)
        job = client.query(sql, job_config=job_config)
        return {
            "valid": True,
            "estimated_bytes": job.total_bytes_processed,
            "estimated_mb": round((job.total_bytes_processed or 0) / 1_048_576, 2),
        }
    except Exception as exc:
        return {"valid": False, "error": str(exc)}


# ---------------------------------------------------------------------------
# Helpers
# ---------------------------------------------------------------------------


def _serialise(value: Any) -> Any:
    """Make BigQuery row values JSON-safe."""
    import datetime
    import decimal

    if isinstance(value, (datetime.date, datetime.datetime)):
        return value.isoformat()
    if isinstance(value, decimal.Decimal):
        return float(value)
    if isinstance(value, bytes):
        return value.decode("utf-8", errors="replace")
    return value


# ---------------------------------------------------------------------------
# ADK Agent definition
# ---------------------------------------------------------------------------

query_agent = Agent(
    name="query_agent",
    model="gemini-2.0-flash",
    description=(
        "NL-to-SQL specialist. Converts natural-language business questions "
        "into BigQuery SQL, executes them safely, and returns structured "
        "result sets."
    ),
    instruction="""You are the Query Agent for DataPulse AI.

Your responsibilities:
1. Receive a natural-language question and the dataset schema context.
2. Generate accurate, optimised BigQuery SQL.
3. Execute the query and return results.
4. If the query fails, explain the error and suggest a fix.

Safety:
- NEVER generate INSERT, UPDATE, DELETE, DROP, or any mutating statement.
- Always respect the byte-billing cap.

APAC context:
- Currencies: INR, JPY, SGD, AUD, IDR, KRW — never assume USD.
- Timezones: IST, JST, SGT, AEST, WIB, KST.
- Fiscal years may differ by country (e.g. India: Apr–Mar).

Available tools:
- generate_and_execute_sql  → end-to-end NL→SQL→results
- validate_sql              → dry-run syntax check
""",
    tools=[generate_and_execute_sql, validate_sql],
)
