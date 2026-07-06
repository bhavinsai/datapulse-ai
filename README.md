# 🚀 DataPulse AI

### Conversational Analytics Agent for APAC E-Commerce SMEs

> *"Just ask a question. Get instant charts, data tables, and actionable business insights."*

[![Google Cloud](https://img.shields.io/badge/Google%20Cloud-4285F4?style=for-the-badge&logo=google-cloud&logoColor=white)](https://cloud.google.com)
[![Gemini](https://img.shields.io/badge/Gemini%202.0-FF6B35?style=for-the-badge&logo=google&logoColor=white)](https://ai.google.dev)
[![BigQuery](https://img.shields.io/badge/BigQuery-3B82F6?style=for-the-badge&logo=google-cloud&logoColor=white)](https://cloud.google.com/bigquery)
[![ADK](https://img.shields.io/badge/ADK-8B5CF6?style=for-the-badge&logo=google&logoColor=white)](https://google.github.io/adk-docs/)
[![Python](https://img.shields.io/badge/Python-3.11+-10B981?style=for-the-badge&logo=python&logoColor=white)](https://python.org)

---

## 📋 Table of Contents

- [Problem Statement](#-problem-statement)
- [Solution](#-solution)
- [Architecture](#-architecture)
- [Features](#-features)
- [Tech Stack](#-tech-stack)
- [Project Structure](#-project-structure)
- [Setup & Installation](#-setup--installation)
- [Demo](#-demo)
- [Screenshots](#-screenshots)
- [Team](#-team)

---

## 🎯 Problem Statement

**APAC's cross-border e-commerce market is worth $1.23 trillion** — yet 97% of businesses (SMEs) are **data-blind**:

- ❌ Can't write SQL queries to analyze their own sales data
- ❌ Can't afford data analysts or BI tools
- ❌ Make decisions based on gut feeling, not data
- ❌ No visibility across multi-country APAC operations
- ❌ Revenue leakage from undetected loss-making products

**Result:** SMEs lose thousands of dollars monthly to poor inventory decisions, missed trends, and pricing mistakes — while sitting on a goldmine of underutilized data.

---

## 💡 Solution

**DataPulse AI** is an autonomous conversational analytics agent that lets non-technical business owners **ask questions in plain English** and get instant insights from their e-commerce data.

```
👤 User: "Which products are losing money in Singapore?"

🤖 DataPulse AI:
  📋 Schema Agent → Found tables: orders, products, countries
  ⚙️ SQL Agent → Generated optimized query (cost: ~2.8 MB)
  💡 Insight Agent → 5 loss-making products identified (-$6,443 total)
  📊 Viz Agent → Bar chart: Revenue vs Cost comparison

  📌 Recommendation: Discontinue Budget Earbuds X1 (-25.9% margin),
     switch Fast Fashion Tees to local APAC suppliers.
```

---

## 🏗️ Architecture

```
┌─────────────┐     ┌──────────────┐     ┌────────────────────────┐
│  Business   │────▶│  Web         │────▶│  Orchestrator Agent    │
│  Owner      │     │  Interface   │     │  (Google ADK)          │
└─────────────┘     └──────────────┘     └────────┬───────────────┘
                                                   │
                    ┌──────────────────────────────┼──────────────────┐
                    │                              │                  │
           ┌────────▼────────┐   ┌────────▼────────┐   ┌─────▼──────┐
           │ Schema Discovery│   │ SQL Generation  │   │  Insight   │
           │ Agent           │   │ Agent           │   │  Agent     │
           │ (INFORMATION_   │   │ (NL → SQL +     │   │ (Gemini    │
           │  SCHEMA)        │   │  Guardrails)    │   │  Analysis) │
           └────────┬────────┘   └────────┬────────┘   └─────┬──────┘
                    │                     │                    │
                    └─────────────────────┼────────────────────┘
                                          │
                              ┌───────────▼───────────┐
                              │   BigQuery             │
                              │   APAC E-Commerce Data │
                              │   (6 countries, 4 tbls)│
                              └────────────────────────┘
```

### Multi-Agent Pipeline

| Agent | Role | Google Cloud Service |
|-------|------|---------------------|
| **Orchestrator** | Routes queries, manages context | ADK Agent Framework |
| **Schema Discovery** | Finds relevant tables/columns | BigQuery INFORMATION_SCHEMA |
| **SQL Generation** | NL → optimized SQL with guardrails | Gemini 2.0 Flash |
| **Insight Analysis** | Analyzes results, recommends actions | Gemini 2.0 Flash (Vertex AI) |

---

## ✨ Features

| Feature | Description |
|---------|-------------|
| 💬 **Natural Language Queries** | Ask business questions in plain English — no SQL required |
| 🔍 **Auto Schema Discovery** | Agent discovers relevant BigQuery tables automatically |
| ⚙️ **Optimized SQL Generation** | Generates cost-efficient BigQuery SQL with JOINs & aggregations |
| 💰 **Cost Guardrails** | Dry-run cost estimation before every query execution |
| 📊 **Dynamic Visualizations** | Auto-selects chart type (bar, line, pie, doughnut) based on data |
| 📋 **Interactive Data Tables** | Formatted results with currency symbols & conditional coloring |
| 💡 **AI Business Insights** | Trend detection, anomaly flagging, root cause analysis |
| 📌 **Actionable Recommendations** | Specific data-backed actions (not generic advice) |
| 🤖 **Real-Time Agent Pipeline** | Visual indicator showing which agent is processing |
| ⚡ **Quick Query Templates** | One-click access to common business questions |

---

## 🛠️ Tech Stack

| Technology | Purpose | Why Chosen |
|-----------|---------|------------|
| **Gemini 2.0 Flash** | NLU + Insight Generation | Sub-second responses, multilingual APAC support |
| **Agent Development Kit (ADK)** | Multi-Agent Orchestration | Modular agent design with routing protocol |
| **BigQuery** | Data Warehouse | Serverless, petabyte-scale, INFORMATION_SCHEMA support |
| **Vertex AI** | Model Hosting | Enterprise security, content safety, embeddings |
| **Cloud Run** | Deployment | Auto-scaling, zero infra management |
| **FastAPI** | Backend API | Async support, WebSocket, Pydantic validation |
| **Chart.js** | Frontend Charts | Responsive, animated data visualizations |

---

## 📁 Project Structure

```
datapulse-ai/
├── app/                          # Frontend Web Application
│   ├── index.html                # Main chat interface
│   ├── style.css                 # Premium dark theme
│   └── script.js                 # Chat engine + Chart.js
│
├── backend/                      # Python Backend
│   ├── main.py                   # FastAPI server
│   ├── agents/
│   │   ├── __init__.py           # Package exports
│   │   ├── orchestrator.py       # ADK Orchestrator Agent
│   │   ├── schema_agent.py       # Schema Discovery Agent
│   │   ├── query_agent.py        # NL-to-SQL Agent
│   │   └── insight_agent.py      # Business Insight Agent
│   ├── requirements.txt          # Python dependencies
│   └── .env.example              # Environment variables template
│
├── data/                         # Sample Data
│   ├── schema.sql                # BigQuery table definitions
│   └── sample_data.json          # Synthetic APAC e-commerce data
│
├── presentation/                 # Hackathon Presentation
│   └── index.html                # HTML slide deck (11 slides)
│
├── DEMO_SCRIPT.md                # 3-minute demo video script
└── README.md                     # This file
```

---

## 🚀 Setup & Installation

### Frontend Demo (No Setup Required)

Simply open the web app in your browser:
```bash
# Open the app directly
open app/index.html
# OR use a local server
python -m http.server 8000 -d app
```

### Backend Setup (Requires Google Cloud)

```bash
# 1. Clone the repository
git clone https://github.com/your-username/datapulse-ai.git
cd datapulse-ai

# 2. Set up Python environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate
pip install -r backend/requirements.txt

# 3. Configure environment variables
cp backend/.env.example backend/.env
# Edit .env with your Google Cloud project details

# 4. Load sample data into BigQuery
bq mk --dataset your-project:apac_ecommerce
bq load --source_format=NEWLINE_DELIMITED_JSON apac_ecommerce.orders data/sample_data.json

# 5. Run the server
uvicorn backend.main:app --reload --port 8000
```

---

## 🎬 Demo

### Quick Start
1. Open `app/index.html` in Chrome
2. Click any **Quick Query** chip in the sidebar (or type your own)
3. Watch the **Agent Pipeline** animate through each step
4. See the results: SQL → Table → Chart → AI Insight

### Pre-Built Demo Queries
- 📊 **Revenue by Country** — Bar chart of Q2 revenue across 6 APAC markets
- 🏆 **Top Products Japan** — Doughnut chart of Japan's best sellers
- 👥 **Customer Retention** — Retention rates with color-coded performance
- 📈 **Revenue Trends** — 6-month line chart with dual-axis (revenue + orders)
- ⚠️ **Loss Analysis** — Singapore's loss-making products with margin data
- 💰 **Avg Order Value** — Quarter-over-quarter AOV comparison

---

## 👥 Team

| Role | Name |
|------|------|
| Developer | [Your Name] |

---

## 📄 License

This project was built for the **Gen AI Academy APAC Edition 2026** hackathon by Google Cloud & H2S.

---

<p align="center">
  <strong>DataPulse AI</strong> — Making data speak the language of business 🚀
  <br>
  <em>Built with ❤️ using Google Cloud</em>
</p>
