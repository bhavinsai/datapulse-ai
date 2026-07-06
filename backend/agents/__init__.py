"""
DataPulse AI — Agent Package
=============================

Multi-agent system for conversational e-commerce analytics, built on
Google Cloud Agent Development Kit (ADK).

Architecture
------------
┌─────────────────────────────────────────────┐
│              OrchestratorAgent              │
│  Routes user queries to specialist agents   │
├──────────┬──────────────┬───────────────────┤
│ Schema   │   Query      │   Insight         │
│ Agent    │   Agent      │   Agent           │
│ (DDL)    │   (NL→SQL)   │   (Explain)       │
└──────────┴──────────────┴───────────────────┘

Agents
------
- **SchemaAgent**: Discovers and caches BigQuery table schemas so downstream
  agents always have up-to-date DDL context.
- **QueryAgent**: Translates natural-language questions into optimised
  BigQuery SQL, executes them, and returns structured results.
- **InsightAgent**: Interprets raw query results and produces actionable
  business insights in plain English.
- **OrchestratorAgent**: Top-level ADK agent that decomposes a user request,
  delegates to the appropriate specialist(s), and assembles a final response.
"""

from backend.agents.schema_agent import schema_agent, get_table_schema, list_available_tables
from backend.agents.query_agent import query_agent, generate_and_execute_sql
from backend.agents.insight_agent import insight_agent, generate_business_insight
from backend.agents.orchestrator import orchestrator_agent

__all__ = [
    "schema_agent",
    "query_agent",
    "insight_agent",
    "orchestrator_agent",
    "get_table_schema",
    "list_available_tables",
    "generate_and_execute_sql",
    "generate_business_insight",
]
