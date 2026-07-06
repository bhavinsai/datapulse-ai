"""
DataPulse AI — Schema Discovery Agent
=======================================

Responsible for introspecting BigQuery datasets and returning table
schemas, column metadata, and relationship hints.  The schema context
produced here is injected into the QueryAgent's prompt so that Gemini
can generate accurate SQL without hallucinating column names.

Design decisions
----------------
* Schemas are cached per-session to avoid redundant ``INFORMATION_SCHEMA``
  round-trips on every user turn.
* We surface column descriptions (if present) because they dramatically
  improve NL-to-SQL accuracy for domain-specific columns like ``cod_flag``
  or ``pincode``.
"""

from __future__ import annotations

import logging
import os
from functools import lru_cache
from typing import Any

from google.adk import Agent
from google.cloud import bigquery

logger = logging.getLogger("datapulse.schema_agent")

# ---------------------------------------------------------------------------
# BigQuery helpers
# ---------------------------------------------------------------------------

_BQ_PROJECT = os.getenv("GCP_PROJECT_ID", "")
_BQ_DATASET = os.getenv("BQ_DATASET", "datapulse_ecommerce")


def _get_bq_client() -> bigquery.Client:
    """Return a BigQuery client scoped to the configured project."""
    return bigquery.Client(project=_BQ_PROJECT)


# ---------------------------------------------------------------------------
# Tool functions (exposed to the ADK agent)
# ---------------------------------------------------------------------------


def list_available_tables() -> dict[str, Any]:
    """List every table in the DataPulse BigQuery dataset.

    Returns
    -------
    dict
        ``{"tables": ["orders", "products", ...], "dataset": "..."}``
    """
    logger.info("Listing tables in dataset %s.%s", _BQ_PROJECT, _BQ_DATASET)
    try:
        client = _get_bq_client()
        dataset_ref = f"{_BQ_PROJECT}.{_BQ_DATASET}"
        tables = [t.table_id for t in client.list_tables(dataset_ref)]
        logger.info("Found %d table(s): %s", len(tables), tables)
        return {"tables": tables, "dataset": _BQ_DATASET}
    except Exception as exc:
        logger.exception("Failed to list tables")
        return {"error": str(exc), "tables": [], "dataset": _BQ_DATASET}


def get_table_schema(table_name: str) -> dict[str, Any]:
    """Return the full schema for a single BigQuery table.

    Parameters
    ----------
    table_name : str
        Unqualified table name, e.g. ``"orders"``.

    Returns
    -------
    dict
        ``{"table": "orders", "columns": [{"name": ..., "type": ..., "description": ...}, ...]}``
    """
    logger.info("Fetching schema for %s.%s.%s", _BQ_PROJECT, _BQ_DATASET, table_name)
    try:
        client = _get_bq_client()
        table_ref = f"{_BQ_PROJECT}.{_BQ_DATASET}.{table_name}"
        table = client.get_table(table_ref)
        columns = [
            {
                "name": field.name,
                "type": field.field_type,
                "mode": field.mode,
                "description": field.description or "",
            }
            for field in table.schema
        ]
        return {
            "table": table_name,
            "columns": columns,
            "row_count": table.num_rows,
            "size_mb": round((table.num_bytes or 0) / 1_048_576, 2),
            "description": table.description or "",
        }
    except Exception as exc:
        logger.exception("Failed to fetch schema for %s", table_name)
        return {"error": str(exc), "table": table_name, "columns": []}


@lru_cache(maxsize=1)
def get_full_dataset_context() -> str:
    """Build a human-readable DDL summary of every table in the dataset.

    This is used as context for the QueryAgent prompt so Gemini knows the
    exact column names and types available.
    """
    tables_info = list_available_tables()
    if tables_info.get("error"):
        return f"⚠️  Could not load schema: {tables_info['error']}"

    lines: list[str] = [
        f"-- BigQuery dataset: {_BQ_PROJECT}.{_BQ_DATASET}",
        "",
    ]
    for tbl in tables_info["tables"]:
        schema = get_table_schema(tbl)
        if schema.get("error"):
            lines.append(f"-- ⚠️  {tbl}: {schema['error']}")
            continue
        lines.append(f"CREATE TABLE `{_BQ_DATASET}.{tbl}` (")
        col_lines = []
        for col in schema["columns"]:
            desc = f"  -- {col['description']}" if col["description"] else ""
            col_lines.append(f"  {col['name']}  {col['type']}{desc}")
        lines.append(",\n".join(col_lines))
        lines.append(f");  -- ~{schema.get('row_count', '?')} rows, {schema.get('size_mb', '?')} MB\n")
    return "\n".join(lines)


# ---------------------------------------------------------------------------
# ADK Agent definition
# ---------------------------------------------------------------------------

schema_agent = Agent(
    name="schema_agent",
    model="gemini-2.0-flash",
    description=(
        "Schema discovery specialist. Introspects BigQuery tables and returns "
        "column names, types, and descriptions to help other agents write "
        "accurate SQL."
    ),
    instruction="""You are the Schema Agent for DataPulse AI.

Your responsibilities:
1. When asked, list all available tables in the e-commerce dataset.
2. When asked about a specific table, return its full schema including column
   names, data types, nullability, and descriptions.
3. Summarise relationships between tables (e.g. orders.customer_id → customers.customer_id).
4. Always return structured, concise information — other agents depend on it.

Available tools:
- list_available_tables  → enumerate tables in the dataset
- get_table_schema       → full DDL-style schema for one table
""",
    tools=[list_available_tables, get_table_schema],
)
