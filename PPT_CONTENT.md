# DataPulse AI — PPT Content (Copy-Paste Ready)

## This document contains the text content for each slide in the hackathon PPT template.
## Copy each section into the corresponding slide of your Google Slides / PowerPoint template.

---

## SLIDE 1: Participant Details

**Participant Name:** [Your Name]

**Problem Statement:** Conversational Analytics — Building an autonomous data agent that enables natural-language data discovery and real-time, agent-driven insights for APAC e-commerce SMEs, eliminating the need for manual SQL writing or static dashboard creation.

---

## SLIDE 2: Brief about the idea

DataPulse AI is a conversational analytics agent that empowers non-technical APAC e-commerce business owners to query their sales data using plain English. Instead of writing SQL or hiring data analysts, users simply ask questions like "Show me revenue trends in Japan" or "Which products are losing money in Singapore?" — and the system autonomously generates optimized BigQuery SQL, executes it, creates dynamic visualizations (bar, line, pie charts), and provides AI-powered business insights with actionable recommendations.

The platform uses a multi-agent architecture built on Google Cloud's Agent Development Kit (ADK), where 4 specialized agents — Orchestrator, Schema Discovery, SQL Generation, and Insight Analysis — work together in an orchestrated pipeline. Each query passes through this pipeline in under 5 seconds, transforming raw data into decisions.

---

## SLIDE 3: Solution Explanation

**How we approached the problem using Google Cloud technologies:**

We broke the complex problem of natural-language analytics into 4 discrete, specialized agents using Google Cloud ADK's orchestrator pattern:

1. **Orchestrator Agent (ADK):** Receives the user's natural language query, determines intent, and routes to the appropriate sub-agents in sequence. Manages conversation memory for follow-up questions.

2. **Schema Discovery Agent (BigQuery):** Before generating any SQL, this agent queries BigQuery's INFORMATION_SCHEMA to discover actual table names, column names, and data types. This prevents hallucinated queries targeting non-existent tables — a critical differentiator.

3. **SQL Generation Agent (Gemini 2.0 Flash):** Uses the discovered schema context to generate accurate, optimized BigQuery SQL. Includes built-in guardrails: SELECT-only enforcement (no mutations), dry-run cost estimation, and maximum_bytes_billed caps.

4. **Insight Agent (Gemini 2.0 via Vertex AI):** Analyzes query results to identify trends, anomalies, and patterns. Generates structured business insights with specific, actionable recommendations (e.g., "Increase Japan inventory by 15%").

**Real-world problem addressed:**
APAC has $1.23 trillion in e-commerce, with 97% being SMEs that lack data literacy. These businesses collect valuable sales, inventory, and customer data but can't analyze it. DataPulse AI democratizes data analytics — any business owner can now make data-driven decisions without technical expertise.

**Core architecture:**
User → Web Interface → Orchestrator Agent → [Schema Agent | SQL Agent | Insight Agent] → BigQuery → Gemini 2.0 → Structured JSON Response → Frontend (Charts + Tables + Insights)

---

## SLIDE 4: Opportunities (Differentiation & USP)

**How is it different from existing ideas?**

1. **Multi-Agent, Not Single-Prompt:** Unlike typical NL2SQL tools that use a single LLM prompt, DataPulse AI uses 4 specialized ADK agents with distinct roles. This produces more accurate, reliable results.

2. **Schema-Aware Generation:** Most NL2SQL solutions hallucinate table/column names. Our Schema Discovery Agent queries actual BigQuery metadata first, ensuring 100% schema accuracy.

3. **Cost-Safe by Design:** Built-in dry-run cost estimation and byte-billing caps prevent expensive queries — a feature absent from most hackathon projects and even commercial tools.

4. **Visual-First Output:** Auto-generates the most appropriate chart type (bar, line, pie, doughnut) based on data shape and query type. Not just text — visual business intelligence.

5. **APAC-Native:** Designed specifically for cross-border APAC e-commerce: multi-currency (₹, ¥, S$, A$, Rp, ₩), multi-country analytics, and locale-aware formatting.

**USP of the proposed solution:**
DataPulse AI is the first conversational analytics agent that combines schema-aware SQL generation, cost guardrails, multi-agent orchestration, and automatic visualization — specifically designed for APAC's $1.23T e-commerce market where 97% of businesses lack data capabilities.

---

## SLIDE 5: List of Features

1. **Natural Language Querying** — Ask business questions in plain English; no SQL knowledge required

2. **Auto Schema Discovery** — Agent automatically discovers relevant BigQuery tables and columns before generating SQL

3. **Optimized SQL Generation** — Generates cost-efficient BigQuery SQL with proper JOINs, aggregations, and window functions

4. **Cost Estimation & Guardrails** — Dry-run cost check before every query execution to prevent bill shock; SELECT-only enforcement

5. **Dynamic Chart Visualizations** — Auto-selects the best chart type (bar, line, pie, doughnut) based on data shape and query intent

6. **Interactive Data Tables** — Sortable result tables with currency formatting, conditional coloring (green for positive, red for negative trends)

7. **AI-Powered Business Insights** — Gemini-driven analysis with trend detection, anomaly flagging, and root cause analysis

8. **Actionable Recommendations** — Specific, data-backed business actions with quantified impact (e.g., "A 10% retention improvement in India could generate ~$150K additional annual revenue")

9. **Real-Time Agent Pipeline Visualization** — Top-bar indicator showing which of the 5 agents is currently processing your query

10. **Quick Query Templates** — Pre-built one-click query chips for 6 common business questions (Revenue by Country, Top Products, Customer Retention, Revenue Trends, Loss Analysis, Avg Order Value)

---

## SLIDE 6: Wireframes/Mock Diagrams

[See the wireframe image generated — paste it here]

**Layout Description:**
- **Left Sidebar (300px):** Logo, quick query chips, connected dataset info (BigQuery tables), tech stack badges
- **Top Bar:** Real-time agent pipeline visualization (5 dots: Orchestrator → Schema → SQL → Insight → Visualize)
- **Main Chat Area:** Message bubbles with user queries and AI responses containing 4 sections:
  1. Generated SQL with syntax highlighting + cost badge
  2. Interactive data table with formatted numbers
  3. Auto-generated chart (type varies by query)
  4. AI insight card with recommendations
- **Bottom Input Bar:** Text input with send button, powered-by badges

**Design Principles:**
- Dark theme (#0a0b0f) for reduced eye strain during analysis
- Orange-to-pink gradient accents matching hackathon branding
- Glassmorphism cards with subtle borders
- Micro-animations for agent pipeline status

---

## SLIDE 7: Architecture Diagram

[See the architecture diagram image generated — paste it here]

**Architecture Flow:**
```
User → Web Interface → Orchestrator Agent (ADK)
                            ↓
            ┌───────────────┼───────────────┐
            ↓               ↓               ↓
    Schema Agent      SQL Agent       Insight Agent
    (BigQuery         (Gemini 2.0     (Gemini 2.0
     INFORMATION_      Flash)          via Vertex AI)
     SCHEMA)              ↓               ↓
            └──── BigQuery ────┘           │
                     ↓                     ↓
              Query Results ──────→ Structured Insights
                     ↓
            Visualization Agent → Charts + Tables
                     ↓
              Web Interface → User
```

---

## SLIDE 8: Technologies / Google / Nvidia Services Used

**Why we chose this specific AI stack:**

| Technology | Role | Why Chosen |
|-----------|------|------------|
| **Gemini 2.0 Flash** | NL Understanding + Insight Generation | Sub-second response latency, strong reasoning for NL→SQL, native multilingual support for APAC languages |
| **Agent Development Kit (ADK)** | Multi-Agent Orchestration | Enables modular agent design with the Orchestrator routing pattern, each agent independently maintainable and testable |
| **BigQuery** | Serverless Data Warehouse | Petabyte-scale analytics, native INFORMATION_SCHEMA for auto-discovery, dry-run cost estimation API, sub-second query execution |
| **Vertex AI** | Model Hosting + Embeddings | Enterprise-grade Gemini access with content safety filters, text embeddings for semantic query matching and caching |
| **Cloud Run** | Serverless Deployment | Auto-scales to zero when idle (cost-efficient for SMEs), containerized deployment, zero infrastructure management |
| **FastAPI** | Backend API Server | High-performance async Python framework with WebSocket support for real-time agent status updates |
| **Chart.js** | Frontend Visualizations | Lightweight, responsive, animated charts with dark theme support and multiple chart types |

**Scalability & Real-World Deployment:**
- Cloud Run auto-scales from 0 to 1000+ instances based on traffic
- BigQuery's serverless architecture handles petabyte-scale data without provisioning
- ADK's modular agent design allows adding new agents (e.g., Forecasting Agent, Anomaly Detection Agent) without modifying existing code
- Cost guardrails (byte-billing caps) ensure production safety at scale

---

## SLIDE 9: Snapshots of Prototype

[Take screenshots from the running app/index.html and paste them here]

**Recommended screenshots:**
1. Welcome screen showing feature cards and sidebar
2. Revenue by Country query result (bar chart + table + insight)
3. Revenue Trends query result (line chart with dual axis)
4. Agent pipeline in action (dots glowing during processing)
5. Loss Analysis query result (grouped bar chart)

---

## SLIDE 10: Thank You (Official Template)

[Use the official hackathon Thank You slide as-is]
