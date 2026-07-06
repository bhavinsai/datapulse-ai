# 🎬 DataPulse AI — 3-Minute Demo Video Script

## Overview
- **Total Duration:** 3:00 minutes
- **Format:** Screen recording with voiceover
- **Tool:** Use OBS Studio, Loom, or any screen recorder
- **Resolution:** 1920×1080 (Full HD)

---

## ⏱️ Script with Timestamps

### [0:00 — 0:20] Opening & Problem Statement (20 seconds)

**SHOW:** Title slide from presentation (`presentation/index.html` → Slide 1)

**SAY:**
> "Hi! I'm [Your Name], and this is DataPulse AI — a conversational analytics agent built for APAC e-commerce SMEs.
>
> APAC's e-commerce market is worth 1.23 trillion dollars, with 97% being small businesses. But here's the problem — these business owners sit on mountains of sales data but can't write a single SQL query to analyze it. They make decisions based on gut feeling, losing thousands of dollars to missed trends and bad inventory planning."

---

### [0:20 — 0:40] Solution Introduction (20 seconds)

**SHOW:** Switch to the web app (`app/index.html`) — Welcome screen visible

**SAY:**
> "DataPulse AI solves this with a simple idea — just ask a question in plain English, and our multi-agent AI system does the rest.
>
> Let me show you how it works. On the left, you can see quick query templates. In the center is our chat interface. And at the top, you'll notice the agent pipeline — five specialized AI agents that process every query."

---

### [0:40 — 1:15] Demo Query 1: Revenue by Country (35 seconds)

**ACTION:** Click the "Revenue by Country" quick query chip

**SAY:**
> "Let's start with a common business question — revenue by country this quarter."

**SHOW:** Watch the agent pipeline animate (dots light up one by one)

> "Watch the pipeline at the top — first, the Orchestrator Agent analyzes my question. Then the Schema Agent discovers the relevant tables in BigQuery. Next, the SQL Agent generates an optimized query — notice it even shows the estimated cost. And finally, the Insight Agent analyzes the results."

**SHOW:** Results appear — SQL block, data table, bar chart, insight card

> "And here are the results — a beautifully formatted data table showing Japan leads at 487K dollars, a bar chart for visual comparison, and most importantly — an AI-powered insight card with specific recommendations. It tells me to increase Japan inventory by 15% and launch a premium line for Australia."

---

### [1:15 — 1:50] Demo Query 2: Revenue Trends (35 seconds)

**ACTION:** Type in the chat: "Show me monthly revenue trends for the last 6 months"

**SAY:**
> "Now let me ask about revenue trends. I'll just type it naturally — 'Show me monthly revenue trends for the last 6 months.'"

**SHOW:** Agent pipeline animates, then line chart appears

> "The system automatically chose a line chart because it detected a time-series pattern. We see revenue grew 58% from January to June, with a dual-axis showing both revenue and order volume. The AI flagged an interesting April dip and recommended planning mid-quarter promotions to smooth seasonal fluctuations."

---

### [1:50 — 2:15] Demo Query 3: Loss Analysis (25 seconds)

**ACTION:** Click the "Loss Analysis" quick query chip

**SAY:**
> "Here's where DataPulse AI really shines — finding money leaks. Let me check which products are losing money in Singapore."

**SHOW:** Results with revenue vs cost bar chart

> "Instantly, the agent identifies 5 loss-making products with total losses of 6,443 dollars. Budget Earbuds X1 has the worst margin at negative 26%. The AI recommends discontinuing low-volume losers and switching Fast Fashion Tees to local APAC suppliers. This kind of insight typically requires a data analyst — now any business owner can find it in seconds."

---

### [2:15 — 2:40] Architecture & Technology (25 seconds)

**SHOW:** Switch to presentation — Architecture slide (Slide 7) or Technology slide (Slide 8)

**SAY:**
> "Under the hood, DataPulse AI uses Google Cloud's full AI and data stack. Four specialized ADK agents — Schema Discovery, SQL Generation, Insight Analysis, and Visualization — are orchestrated using Google's Agent Development Kit.
>
> Gemini 2.0 Flash powers the natural language understanding and business reasoning. BigQuery serves as the serverless data warehouse with built-in cost guardrails. And the entire system is designed to be deployable on Cloud Run for auto-scaling."

---

### [2:40 — 3:00] Closing & Impact (20 seconds)

**SHOW:** Switch back to web app, showing the sidebar with all features

**SAY:**
> "DataPulse AI transforms raw data into business decisions — no SQL, no dashboards, no data teams required. For APAC's millions of SMEs, this means faster decisions, fewer losses, and data-driven growth across borders.
>
> Thank you for watching! Check out our GitHub repository for the full source code and try the live demo yourself."

**SHOW:** Thank You slide (Slide 11)

---

## 📝 Recording Tips

1. **Before Recording:**
   - Open `app/index.html` in Chrome (full screen, no bookmarks bar)
   - Open `presentation/index.html` in a second tab
   - Clear browser history for a clean URL bar
   - Set display resolution to 1920×1080

2. **During Recording:**
   - Speak slowly and clearly
   - Pause for 1-2 seconds when switching between app and presentation
   - Let the agent pipeline animation complete before speaking about results
   - Point out specific numbers from the charts and tables

3. **After Recording:**
   - Trim any dead air
   - Add background music (subtle, royalty-free)
   - Ensure total length is between 2:45 and 3:00
   - Export as MP4, 1080p

4. **Tools:**
   - **OBS Studio** (free) — Best for screen recording
   - **Loom** (free tier) — Easiest with webcam overlay
   - **ScreenPal** — Quick recording with editing

---

## 🎯 Key Points to Emphasize

During the demo, make sure to highlight these differentiators:

- ✅ **Multi-agent architecture** (4 specialized agents, not a single chatbot)
- ✅ **Cost guardrails** (dry-run estimation before every query)
- ✅ **Visual outputs** (auto-generated charts, not just text)
- ✅ **Actionable recommendations** (specific business actions with numbers)
- ✅ **APAC-focused** (6 countries, multi-currency, cross-border analytics)
- ✅ **Full Google Cloud stack** (Gemini + ADK + BigQuery + Vertex AI)
