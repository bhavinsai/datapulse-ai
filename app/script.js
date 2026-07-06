/* ============================================
   DataPulse AI — Interactive Chat Engine
   Gen AI Academy APAC Edition 2026
   ============================================ */

// ===== Simulated Query Responses =====
// These simulate what the multi-agent system would return in production
const DEMO_RESPONSES = {
    "revenue_by_country": {
        sql: `SELECT \n  c.country_name,\n  c.currency_code,\n  COUNT(o.order_id) AS total_orders,\n  ROUND(SUM(o.total_amount_usd), 2) AS total_revenue_usd,\n  ROUND(AVG(o.total_amount_usd), 2) AS avg_order_value\nFROM \`apac_ecommerce.orders\` o\nJOIN \`apac_ecommerce.countries\` c\n  ON o.country_code = c.country_code\nWHERE o.order_date >= DATE_TRUNC(CURRENT_DATE(), QUARTER)\nGROUP BY c.country_name, c.currency_code\nORDER BY total_revenue_usd DESC;`,
        cost: "~2.3 MB processed",
        table: {
            headers: ["Country", "Currency", "Orders", "Revenue (USD)", "Avg Order"],
            rows: [
                ["🇯🇵 Japan", "JPY", "1,247", "$487,320", "$390.79"],
                ["🇦🇺 Australia", "AUD", "893", "$412,850", "$462.32"],
                ["🇮🇳 India", "INR", "1,856", "$298,440", "$160.80"],
                ["🇸🇬 Singapore", "SGD", "634", "$276,190", "$435.63"],
                ["🇰🇷 South Korea", "KRW", "521", "$198,730", "$381.44"],
                ["🇮🇩 Indonesia", "IDR", "1,096", "$142,560", "$130.03"]
            ]
        },
        chart: {
            type: "bar",
            title: "Revenue by Country — Q2 2026",
            labels: ["Japan", "Australia", "India", "Singapore", "South Korea", "Indonesia"],
            datasets: [{
                label: "Revenue (USD)",
                data: [487320, 412850, 298440, 276190, 198730, 142560],
                backgroundColor: [
                    "rgba(255, 107, 53, 0.8)",
                    "rgba(255, 20, 147, 0.8)",
                    "rgba(139, 92, 246, 0.8)",
                    "rgba(59, 130, 246, 0.8)",
                    "rgba(16, 185, 129, 0.8)",
                    "rgba(245, 158, 11, 0.8)"
                ],
                borderColor: [
                    "#FF6B35", "#FF1493", "#8B5CF6", "#3B82F6", "#10B981", "#F59E0B"
                ],
                borderWidth: 2,
                borderRadius: 6
            }]
        },
        insight: {
            summary: "Japan leads APAC revenue at $487K (+18% QoQ), driven by premium electronics demand. Australia shows the highest average order value ($462) indicating a preference for premium products.",
            recommendation: "📌 Action: Increase inventory allocation for Japan by 15% and launch a premium product line targeting Australian customers. Consider localized marketing campaigns for India where volume is high but AOV is lowest."
        }
    },
    "top_products_japan": {
        sql: `SELECT \n  p.product_name,\n  p.category,\n  COUNT(o.order_id) AS units_sold,\n  ROUND(SUM(o.total_amount_usd), 2) AS total_revenue,\n  ROUND(AVG(o.rating), 1) AS avg_rating\nFROM \`apac_ecommerce.orders\` o\nJOIN \`apac_ecommerce.products\` p\n  ON o.product_id = p.product_id\nWHERE o.country_code = 'JP'\nGROUP BY p.product_name, p.category\nORDER BY total_revenue DESC\nLIMIT 5;`,
        cost: "~1.8 MB processed",
        table: {
            headers: ["Product", "Category", "Units Sold", "Revenue", "Rating"],
            rows: [
                ["Sony WH-1000XM6", "Electronics", "342", "$102,258", "⭐ 4.8"],
                ["Nintendo Switch Pro", "Gaming", "289", "$98,260", "⭐ 4.9"],
                ["Uniqlo AIRism Collection", "Fashion", "1,456", "$72,800", "⭐ 4.5"],
                ["Shiseido Premium Set", "Beauty", "567", "$68,040", "⭐ 4.7"],
                ["Muji Home Organizer Kit", "Home & Living", "834", "$41,700", "⭐ 4.4"]
            ]
        },
        chart: {
            type: "doughnut",
            title: "Top 5 Products in Japan — Revenue Share",
            labels: ["Sony WH-1000XM6", "Nintendo Switch Pro", "Uniqlo AIRism", "Shiseido Premium", "Muji Organizer"],
            datasets: [{
                data: [102258, 98260, 72800, 68040, 41700],
                backgroundColor: [
                    "rgba(255, 107, 53, 0.85)",
                    "rgba(255, 20, 147, 0.85)",
                    "rgba(139, 92, 246, 0.85)",
                    "rgba(59, 130, 246, 0.85)",
                    "rgba(16, 185, 129, 0.85)"
                ],
                borderColor: "#0a0b0f",
                borderWidth: 3
            }]
        },
        insight: {
            summary: "Electronics and Gaming dominate Japan's top sellers, with Sony and Nintendo together accounting for 52% of top-5 revenue. Uniqlo leads in volume (1,456 units) but at lower price points.",
            recommendation: "📌 Action: Bundle Sony headphones with Nintendo Switch for a holiday promotion. Stock up on Uniqlo AIRism for summer — volume is 3x higher than electronics. Shiseido's high rating (4.7) suggests expansion potential in premium beauty."
        }
    },
    "customer_retention": {
        sql: `WITH retention AS (\n  SELECT \n    c.country_code,\n    cn.country_name,\n    COUNT(DISTINCT c.customer_id) AS total_customers,\n    COUNT(DISTINCT CASE \n      WHEN c.total_orders > 1 THEN c.customer_id \n    END) AS returning_customers\n  FROM \`apac_ecommerce.customers\` c\n  JOIN \`apac_ecommerce.countries\` cn\n    ON c.country_code = cn.country_code\n  GROUP BY c.country_code, cn.country_name\n)\nSELECT \n  country_name,\n  total_customers,\n  returning_customers,\n  ROUND(returning_customers * 100.0 / total_customers, 1) AS retention_rate\nFROM retention\nORDER BY retention_rate DESC;`,
        cost: "~3.1 MB processed",
        table: {
            headers: ["Country", "Total Customers", "Returning", "Retention Rate"],
            rows: [
                ["🇯🇵 Japan", "1,890", "1,285", "67.9%"],
                ["🇦🇺 Australia", "1,245", "810", "65.1%"],
                ["🇸🇬 Singapore", "876", "548", "62.6%"],
                ["🇰🇷 South Korea", "734", "421", "57.4%"],
                ["🇮🇳 India", "2,340", "1,218", "52.1%"],
                ["🇮🇩 Indonesia", "1,567", "689", "44.0%"]
            ]
        },
        chart: {
            type: "bar",
            title: "Customer Retention Rate by APAC Country",
            labels: ["Japan", "Australia", "Singapore", "South Korea", "India", "Indonesia"],
            datasets: [{
                label: "Retention Rate (%)",
                data: [67.9, 65.1, 62.6, 57.4, 52.1, 44.0],
                backgroundColor: (ctx) => {
                    const value = ctx.raw;
                    if (value >= 65) return "rgba(16, 185, 129, 0.8)";
                    if (value >= 55) return "rgba(245, 158, 11, 0.8)";
                    return "rgba(239, 68, 68, 0.8)";
                },
                borderColor: (ctx) => {
                    const value = ctx.raw;
                    if (value >= 65) return "#10B981";
                    if (value >= 55) return "#F59E0B";
                    return "#EF4444";
                },
                borderWidth: 2,
                borderRadius: 6
            }]
        },
        insight: {
            summary: "Japan leads retention at 67.9%, likely due to strong brand loyalty culture. Indonesia has the lowest retention at 44% — a significant gap of 24 percentage points from the top performer. India has the largest customer base (2,340) but below-average retention.",
            recommendation: "📌 Action: Implement a loyalty rewards program targeting Indonesia and India to improve retention. Japan's model (post-purchase engagement, quality guarantees) can serve as a blueprint. A 10% retention improvement in India alone could generate ~$150K additional annual revenue."
        }
    },
    "revenue_trends": {
        sql: `SELECT \n  FORMAT_DATE('%Y-%m', o.order_date) AS month,\n  ROUND(SUM(o.total_amount_usd), 2) AS monthly_revenue,\n  COUNT(o.order_id) AS total_orders,\n  COUNT(DISTINCT o.customer_id) AS unique_customers\nFROM \`apac_ecommerce.orders\` o\nWHERE o.order_date >= DATE_SUB(CURRENT_DATE(), INTERVAL 6 MONTH)\nGROUP BY month\nORDER BY month;`,
        cost: "~1.5 MB processed",
        table: {
            headers: ["Month", "Revenue", "Orders", "Unique Customers"],
            rows: [
                ["2026-01", "$245,670", "2,134", "1,876"],
                ["2026-02", "$268,340", "2,287", "1,945"],
                ["2026-03", "$312,890", "2,678", "2,234"],
                ["2026-04", "$298,450", "2,543", "2,098"],
                ["2026-05", "$356,720", "3,012", "2,567"],
                ["2026-06", "$389,150", "3,245", "2,789"]
            ]
        },
        chart: {
            type: "line",
            title: "Monthly Revenue Trend — Last 6 Months",
            labels: ["Jan 2026", "Feb 2026", "Mar 2026", "Apr 2026", "May 2026", "Jun 2026"],
            datasets: [
                {
                    label: "Revenue (USD)",
                    data: [245670, 268340, 312890, 298450, 356720, 389150],
                    borderColor: "#FF6B35",
                    backgroundColor: "rgba(255, 107, 53, 0.1)",
                    fill: true,
                    tension: 0.4,
                    pointRadius: 5,
                    pointHoverRadius: 8,
                    pointBackgroundColor: "#FF6B35",
                    pointBorderColor: "#0a0b0f",
                    pointBorderWidth: 2,
                    borderWidth: 3
                },
                {
                    label: "Orders",
                    data: [2134, 2287, 2678, 2543, 3012, 3245],
                    borderColor: "#8B5CF6",
                    backgroundColor: "rgba(139, 92, 246, 0.05)",
                    fill: true,
                    tension: 0.4,
                    pointRadius: 4,
                    pointHoverRadius: 7,
                    pointBackgroundColor: "#8B5CF6",
                    pointBorderColor: "#0a0b0f",
                    pointBorderWidth: 2,
                    borderWidth: 2,
                    yAxisID: "y1"
                }
            ]
        },
        chartOptions: {
            scales: {
                y: { 
                    position: "left",
                    grid: { color: "rgba(255,255,255,0.04)" },
                    ticks: { color: "#8b8fa3", callback: (v) => "$" + (v/1000) + "K" }
                },
                y1: { 
                    position: "right",
                    grid: { display: false },
                    ticks: { color: "#8b8fa3" }
                }
            }
        },
        insight: {
            summary: "Revenue shows a strong upward trend with +58% growth from January ($245K) to June ($389K). April saw a slight dip (-4.6%) likely due to post-Q1 seasonal adjustment, but May-June recovery is robust. Unique customers grew 49% in the same period.",
            recommendation: "📌 Action: The growth trajectory suggests Q3 could break $400K/month. Invest in customer acquisition campaigns now to capitalize on momentum. The April dip pattern suggests planning a mid-quarter promotion to smooth seasonal fluctuations."
        }
    },
    "loss_analysis": {
        sql: `SELECT \n  p.category,\n  p.product_name,\n  COUNT(o.order_id) AS units_sold,\n  ROUND(SUM(o.total_amount_usd), 2) AS revenue,\n  ROUND(SUM(o.cost_usd), 2) AS total_cost,\n  ROUND(SUM(o.total_amount_usd) - SUM(o.cost_usd), 2) AS profit,\n  ROUND((SUM(o.total_amount_usd) - SUM(o.cost_usd)) * 100 / SUM(o.cost_usd), 1) AS margin_pct\nFROM \`apac_ecommerce.orders\` o\nJOIN \`apac_ecommerce.products\` p ON o.product_id = p.product_id\nWHERE o.country_code = 'SG'\n  AND (o.total_amount_usd - o.cost_usd) < 0\nGROUP BY p.category, p.product_name\nORDER BY profit ASC\nLIMIT 5;`,
        cost: "~2.8 MB processed",
        table: {
            headers: ["Category", "Product", "Units", "Revenue", "Cost", "Profit", "Margin"],
            rows: [
                ["Electronics", "Budget Earbuds X1", "234", "$4,680", "$6,318", "-$1,638", "-25.9%"],
                ["Fashion", "Fast Fashion Tees", "567", "$5,670", "$7,371", "-$1,701", "-23.1%"],
                ["Home", "Imported Candle Set", "123", "$3,690", "$4,797", "-$1,107", "-23.1%"],
                ["Beauty", "Trial Sample Kits", "345", "$3,450", "$4,313", "-$863", "-20.0%"],
                ["Food", "Imported Snack Box", "189", "$5,670", "$6,804", "-$1,134", "-16.7%"]
            ]
        },
        chart: {
            type: "bar",
            title: "Loss-Making Products in Singapore",
            labels: ["Budget Earbuds X1", "Fast Fashion Tees", "Imported Candle Set", "Trial Sample Kits", "Imported Snack Box"],
            datasets: [
                {
                    label: "Revenue",
                    data: [4680, 5670, 3690, 3450, 5670],
                    backgroundColor: "rgba(59, 130, 246, 0.7)",
                    borderColor: "#3B82F6",
                    borderWidth: 2,
                    borderRadius: 6
                },
                {
                    label: "Cost",
                    data: [6318, 7371, 4797, 4313, 6804],
                    backgroundColor: "rgba(239, 68, 68, 0.7)",
                    borderColor: "#EF4444",
                    borderWidth: 2,
                    borderRadius: 6
                }
            ]
        },
        insight: {
            summary: "5 products are losing money in Singapore, with total losses of -$6,443. Budget Earbuds X1 has the worst margin at -25.9%, while Fast Fashion Tees has the highest absolute loss at -$1,701. The common pattern: low-priced items with high import/logistics costs for Singapore.",
            recommendation: "📌 Action: Immediately discontinue Budget Earbuds X1 and Imported Candle Set (low volume, high losses). For Fast Fashion Tees, negotiate bulk shipping rates or switch to local APAC suppliers. Convert Trial Sample Kits to a paid premium tier at $15+ to recover margins."
        }
    },
    "avg_order_value": {
        sql: `WITH current_q AS (\n  SELECT country_code, ROUND(AVG(total_amount_usd), 2) AS current_aov\n  FROM \`apac_ecommerce.orders\`\n  WHERE order_date >= DATE_TRUNC(CURRENT_DATE(), QUARTER)\n  GROUP BY country_code\n),\nprev_q AS (\n  SELECT country_code, ROUND(AVG(total_amount_usd), 2) AS prev_aov\n  FROM \`apac_ecommerce.orders\`\n  WHERE order_date >= DATE_SUB(DATE_TRUNC(CURRENT_DATE(), QUARTER), INTERVAL 3 MONTH)\n    AND order_date < DATE_TRUNC(CURRENT_DATE(), QUARTER)\n  GROUP BY country_code\n)\nSELECT \n  cn.country_name,\n  cq.current_aov,\n  pq.prev_aov,\n  ROUND((cq.current_aov - pq.prev_aov) * 100 / pq.prev_aov, 1) AS change_pct\nFROM current_q cq\nJOIN prev_q pq ON cq.country_code = pq.country_code\nJOIN \`apac_ecommerce.countries\` cn ON cq.country_code = cn.country_code\nORDER BY cq.current_aov DESC;`,
        cost: "~4.2 MB processed",
        table: {
            headers: ["Country", "Current AOV", "Previous AOV", "Change"],
            rows: [
                ["🇦🇺 Australia", "$462.32", "$428.90", "+7.8%"],
                ["🇸🇬 Singapore", "$435.63", "$418.50", "+4.1%"],
                ["🇯🇵 Japan", "$390.79", "$401.20", "-2.6%"],
                ["🇰🇷 South Korea", "$381.44", "$356.80", "+6.9%"],
                ["🇮🇳 India", "$160.80", "$148.30", "+8.4%"],
                ["🇮🇩 Indonesia", "$130.03", "$138.70", "-6.2%"]
            ]
        },
        chart: {
            type: "bar",
            title: "Average Order Value — Current vs Previous Quarter",
            labels: ["Australia", "Singapore", "Japan", "South Korea", "India", "Indonesia"],
            datasets: [
                {
                    label: "Current Quarter",
                    data: [462.32, 435.63, 390.79, 381.44, 160.80, 130.03],
                    backgroundColor: "rgba(255, 107, 53, 0.8)",
                    borderColor: "#FF6B35",
                    borderWidth: 2,
                    borderRadius: 6
                },
                {
                    label: "Previous Quarter",
                    data: [428.90, 418.50, 401.20, 356.80, 148.30, 138.70],
                    backgroundColor: "rgba(139, 92, 246, 0.5)",
                    borderColor: "#8B5CF6",
                    borderWidth: 2,
                    borderRadius: 6
                }
            ]
        },
        insight: {
            summary: "India shows the strongest AOV growth (+8.4%), indicating successful upselling or premium product adoption. Japan and Indonesia show declines — Japan's -2.6% may reflect increased promotional activity, while Indonesia's -6.2% is concerning and could indicate price-sensitivity issues.",
            recommendation: "📌 Action: Investigate Japan's declining AOV — check if heavy discounting is eroding value. For Indonesia (-6.2%), introduce tiered pricing and 'bundle & save' offers to increase basket size. Replicate India's success factors (likely improved product recommendations) across other markets."
        }
    }
};

// Map queries to response keys
const QUERY_MATCHERS = [
    { patterns: ["revenue", "country", "quarter"], key: "revenue_by_country" },
    { patterns: ["top", "product", "japan"], key: "top_products_japan" },
    { patterns: ["retention", "customer"], key: "customer_retention" },
    { patterns: ["trend", "monthly", "month", "6 month"], key: "revenue_trends" },
    { patterns: ["loss", "losing", "money", "singapore"], key: "loss_analysis" },
    { patterns: ["average order", "aov", "order value", "compare"], key: "avg_order_value" }
];

// ===== State =====
let chartInstances = [];
let messageCount = 0;
let isProcessing = false;

// ===== Initialize =====
document.addEventListener("DOMContentLoaded", () => {
    document.getElementById("queryInput").focus();
});

// ===== UI Functions =====
function toggleSidebar() {
    document.getElementById("sidebar").classList.toggle("open");
}

function autoResize(textarea) {
    textarea.style.height = "auto";
    textarea.style.height = Math.min(textarea.scrollHeight, 120) + "px";
}

function handleKeyDown(event) {
    if (event.key === "Enter" && !event.shiftKey) {
        event.preventDefault();
        sendMessage();
    }
}

function sendSuggestedQuery(button) {
    const query = button.dataset.query;
    document.getElementById("queryInput").value = query;
    sendMessage();
}

// ===== Core Chat Logic =====
async function sendMessage() {
    const input = document.getElementById("queryInput");
    const query = input.value.trim();
    if (!query || isProcessing) return;

    isProcessing = true;
    input.value = "";
    autoResize(input);
    document.getElementById("sendBtn").disabled = true;

    // Hide welcome screen
    const welcome = document.getElementById("welcomeScreen");
    if (welcome) welcome.style.display = "none";

    // Add user message
    addUserMessage(query);

    // Set status
    setStatus("processing", "Thinking...");

    // Simulate multi-agent pipeline
    await simulateAgentPipeline(query);

    isProcessing = false;
    document.getElementById("sendBtn").disabled = false;
}

function addUserMessage(text) {
    const container = document.getElementById("messagesContainer");
    const msgId = `msg-${++messageCount}`;
    
    const html = `
        <div class="message user" id="${msgId}">
            <div class="message-avatar">👤</div>
            <div class="message-content">
                <div class="message-bubble">${escapeHtml(text)}</div>
                <div class="message-meta">
                    <span>${getCurrentTime()}</span>
                </div>
            </div>
        </div>
    `;
    container.insertAdjacentHTML("beforeend", html);
    scrollToBottom();
}

async function simulateAgentPipeline(query) {
    const container = document.getElementById("messagesContainer");
    const msgId = `msg-${++messageCount}`;
    
    // Find matching response
    const responseKey = matchQuery(query);
    const response = DEMO_RESPONSES[responseKey] || DEMO_RESPONSES["revenue_by_country"];

    // Create AI message with agent steps
    const html = `
        <div class="message ai" id="${msgId}">
            <div class="message-avatar">🤖</div>
            <div class="message-content">
                <div class="agent-steps" id="${msgId}-steps">
                    <div class="agent-step" id="${msgId}-step1">
                        <span class="agent-step-icon">⏳</span>
                        <span>Orchestrator: Analyzing your question...</span>
                    </div>
                    <div class="agent-step" id="${msgId}-step2">
                        <span class="agent-step-icon">⏳</span>
                        <span>Schema Agent: Discovering relevant tables...</span>
                    </div>
                    <div class="agent-step" id="${msgId}-step3">
                        <span class="agent-step-icon">⏳</span>
                        <span>SQL Agent: Generating optimized query...</span>
                    </div>
                    <div class="agent-step" id="${msgId}-step4">
                        <span class="agent-step-icon">⏳</span>
                        <span>Insight Agent: Analyzing results...</span>
                    </div>
                </div>
                <div id="${msgId}-result" style="display:none;">
                    <div class="message-bubble"></div>
                </div>
                <div class="message-meta">
                    <span>${getCurrentTime()}</span>
                    <span>• Gemini 2.0 Flash</span>
                </div>
            </div>
        </div>
    `;
    container.insertAdjacentHTML("beforeend", html);
    scrollToBottom();

    // Animate pipeline steps
    const steps = ["orchestrator", "schema", "sql", "insight", "viz"];
    const stepElements = [
        document.getElementById(`${msgId}-step1`),
        document.getElementById(`${msgId}-step2`),
        document.getElementById(`${msgId}-step3`),
        document.getElementById(`${msgId}-step4`)
    ];
    const pipelineSteps = [
        document.getElementById("step-orchestrator"),
        document.getElementById("step-schema"),
        document.getElementById("step-sql"),
        document.getElementById("step-insight"),
        document.getElementById("step-viz")
    ];
    const connectors = document.querySelectorAll(".pipeline-connector");

    // Step 1: Orchestrator
    activatePipelineStep(pipelineSteps[0]);
    setStepRunning(stepElements[0]);
    setStatus("processing", "Orchestrating...");
    await delay(800);
    completePipelineStep(pipelineSteps[0]);
    if (connectors[0]) connectors[0].classList.add("active");
    setStepCompleted(stepElements[0]);

    // Step 2: Schema Discovery
    activatePipelineStep(pipelineSteps[1]);
    setStepRunning(stepElements[1]);
    setStatus("processing", "Discovering schema...");
    await delay(600);
    completePipelineStep(pipelineSteps[1]);
    if (connectors[1]) connectors[1].classList.add("active");
    setStepCompleted(stepElements[1]);

    // Step 3: SQL Generation
    activatePipelineStep(pipelineSteps[2]);
    setStepRunning(stepElements[2]);
    setStatus("processing", "Generating SQL...");
    await delay(1000);
    completePipelineStep(pipelineSteps[2]);
    if (connectors[2]) connectors[2].classList.add("active");
    setStepCompleted(stepElements[2]);

    // Step 4: Insight Generation
    activatePipelineStep(pipelineSteps[3]);
    setStepRunning(stepElements[3]);
    setStatus("processing", "Analyzing results...");
    await delay(700);
    completePipelineStep(pipelineSteps[3]);
    if (connectors[3]) connectors[3].classList.add("active");

    // Step 5: Visualization
    activatePipelineStep(pipelineSteps[4]);
    setStatus("processing", "Creating charts...");
    await delay(500);
    completePipelineStep(pipelineSteps[4]);
    setStepCompleted(stepElements[3]);

    // Show result
    const resultDiv = document.getElementById(`${msgId}-result`);
    resultDiv.style.display = "block";

    // Build the result content
    let resultHtml = `<div class="message-bubble">`;
    resultHtml += `<p>Here's what I found for your query:</p>`;

    // SQL Block
    resultHtml += buildSqlBlock(response.sql, response.cost);

    // Data Table
    resultHtml += buildDataTable(response.table);

    // Chart placeholder
    const chartCanvasId = `chart-${msgId}`;
    resultHtml += buildChartContainer(response.chart.title, chartCanvasId);

    // Insight Card
    resultHtml += buildInsightCard(response.insight);

    resultHtml += `</div>`;
    resultDiv.querySelector(".message-bubble").outerHTML = resultHtml;

    scrollToBottom();

    // Render chart after DOM update
    await delay(100);
    renderChart(chartCanvasId, response.chart, response.chartOptions);

    // Reset status
    setStatus("idle", "Ready");
    resetPipeline(pipelineSteps, connectors);

    scrollToBottom();
}

// ===== Query Matcher =====
function matchQuery(query) {
    const lower = query.toLowerCase();
    let bestMatch = null;
    let bestScore = 0;

    for (const matcher of QUERY_MATCHERS) {
        const score = matcher.patterns.filter(p => lower.includes(p)).length;
        if (score > bestScore) {
            bestScore = score;
            bestMatch = matcher.key;
        }
    }

    return bestMatch || "revenue_by_country";
}

// ===== Pipeline Animation =====
function activatePipelineStep(el) {
    if (el) el.classList.add("active");
}

function completePipelineStep(el) {
    if (el) {
        el.classList.remove("active");
        el.classList.add("done");
    }
}

function resetPipeline(steps, connectors) {
    setTimeout(() => {
        steps.forEach(s => { if (s) { s.classList.remove("active", "done"); } });
        connectors.forEach(c => { if (c) c.classList.remove("active"); });
    }, 3000);
}

function setStepRunning(el) {
    if (el) {
        el.classList.add("running");
        el.querySelector(".agent-step-icon").textContent = "⚡";
    }
}

function setStepCompleted(el) {
    if (el) {
        el.classList.remove("running");
        el.classList.add("completed");
        el.querySelector(".agent-step-icon").textContent = "✅";
    }
}

// ===== Status =====
function setStatus(type, text) {
    const dot = document.querySelector(".status-dot");
    const statusText = document.querySelector(".status-text");
    dot.className = "status-dot " + type;
    statusText.textContent = text;
}

// ===== HTML Builders =====
function buildSqlBlock(sql, cost) {
    const highlighted = highlightSql(sql);
    return `
        <div class="sql-block">
            <div class="sql-header">
                <span>Generated SQL</span>
                <span class="cost-badge">${cost}</span>
            </div>
            <pre class="sql-code">${highlighted}</pre>
        </div>
    `;
}

function buildDataTable(tableData) {
    let html = `<div class="data-table-wrapper"><table class="data-table"><thead><tr>`;
    tableData.headers.forEach(h => { html += `<th>${h}</th>`; });
    html += `</tr></thead><tbody>`;
    
    tableData.rows.forEach(row => {
        html += `<tr>`;
        row.forEach((cell, i) => {
            let cls = "";
            if (typeof cell === "string") {
                if (cell.startsWith("$") || cell.match(/^\d/) || cell.match(/^-?\$/) || cell.match(/^\d+\.\d+%$/)) cls = "number";
                if (cell.startsWith("+")) cls += " positive";
                if (cell.startsWith("-")) cls += " negative";
            }
            html += `<td class="${cls}">${cell}</td>`;
        });
        html += `</tr>`;
    });
    
    html += `</tbody></table></div>`;
    return html;
}

function buildChartContainer(title, canvasId) {
    return `
        <div class="chart-container">
            <div class="chart-title">${title}</div>
            <div class="chart-canvas-wrapper">
                <canvas id="${canvasId}"></canvas>
            </div>
        </div>
    `;
}

function buildInsightCard(insight) {
    return `
        <div class="insight-card">
            <h5>💡 AI Insight</h5>
            <p>${insight.summary}</p>
            <div class="recommendation">${insight.recommendation}</div>
        </div>
    `;
}

// ===== Chart Rendering =====
function renderChart(canvasId, chartConfig, extraOptions = {}) {
    const canvas = document.getElementById(canvasId);
    if (!canvas) return;

    const ctx = canvas.getContext("2d");

    // Default chart options
    const defaultOptions = {
        responsive: true,
        maintainAspectRatio: false,
        plugins: {
            legend: {
                display: chartConfig.datasets.length > 1,
                position: "top",
                labels: {
                    color: "#8b8fa3",
                    font: { family: "'Inter', sans-serif", size: 11 },
                    padding: 16,
                    usePointStyle: true,
                    pointStyleWidth: 10
                }
            },
            tooltip: {
                backgroundColor: "rgba(18, 20, 26, 0.95)",
                titleFont: { family: "'Inter', sans-serif", weight: "600" },
                bodyFont: { family: "'Inter', sans-serif" },
                padding: 12,
                cornerRadius: 8,
                borderColor: "rgba(255, 255, 255, 0.1)",
                borderWidth: 1
            }
        },
        scales: chartConfig.type === "doughnut" || chartConfig.type === "pie" ? {} : {
            x: {
                grid: { color: "rgba(255, 255, 255, 0.04)", drawBorder: false },
                ticks: { color: "#8b8fa3", font: { family: "'Inter', sans-serif", size: 11 } }
            },
            y: {
                grid: { color: "rgba(255, 255, 255, 0.04)", drawBorder: false },
                ticks: { 
                    color: "#8b8fa3", 
                    font: { family: "'Inter', sans-serif", size: 11 },
                    callback: function(value) {
                        if (value >= 1000) return "$" + (value / 1000) + "K";
                        return value;
                    }
                }
            },
            ...(extraOptions.scales || {})
        }
    };

    // Handle function-based backgroundColor (convert to array)
    const processedDatasets = chartConfig.datasets.map(ds => {
        const processed = { ...ds };
        if (typeof ds.backgroundColor === "function") {
            processed.backgroundColor = chartConfig.labels.map((_, i) => {
                return ds.backgroundColor({ raw: ds.data[i] });
            });
        }
        if (typeof ds.borderColor === "function") {
            processed.borderColor = chartConfig.labels.map((_, i) => {
                return ds.borderColor({ raw: ds.data[i] });
            });
        }
        return processed;
    });

    const chart = new Chart(ctx, {
        type: chartConfig.type,
        data: {
            labels: chartConfig.labels,
            datasets: processedDatasets
        },
        options: defaultOptions
    });

    chartInstances.push(chart);
}

// ===== SQL Syntax Highlighting =====
function highlightSql(sql) {
    const keywords = ["SELECT", "FROM", "WHERE", "JOIN", "ON", "GROUP BY", "ORDER BY", 
                       "LIMIT", "AS", "AND", "OR", "NOT", "IN", "BETWEEN", "LIKE", "IS",
                       "NULL", "DESC", "ASC", "DISTINCT", "CASE", "WHEN", "THEN", "END",
                       "WITH", "HAVING", "UNION", "ALL", "EXISTS", "LEFT", "RIGHT", "INNER",
                       "OUTER", "CROSS", "INTERVAL"];
    const functions = ["COUNT", "SUM", "AVG", "MIN", "MAX", "ROUND", "DATE_TRUNC", 
                        "DATE_SUB", "FORMAT_DATE", "CURRENT_DATE", "CONCAT", "COALESCE",
                        "IF", "IFNULL", "CAST", "EXTRACT"];

    let escaped = escapeHtml(sql);

    // Highlight keywords
    keywords.forEach(kw => {
        const regex = new RegExp(`\\b${kw}\\b`, "gi");
        escaped = escaped.replace(regex, `<span class="sql-keyword">${kw}</span>`);
    });

    // Highlight functions
    functions.forEach(fn => {
        const regex = new RegExp(`\\b${fn}\\b`, "gi");
        escaped = escaped.replace(regex, `<span class="sql-function">${fn}</span>`);
    });

    // Highlight strings
    escaped = escaped.replace(/'([^']*)'/g, `<span class="sql-string">'$1'</span>`);

    // Highlight comments
    escaped = escaped.replace(/--(.*?)$/gm, `<span class="sql-comment">--$1</span>`);

    return escaped;
}

// ===== Utility Functions =====
function escapeHtml(text) {
    const div = document.createElement("div");
    div.textContent = text;
    return div.innerHTML;
}

function getCurrentTime() {
    return new Date().toLocaleTimeString("en-US", { 
        hour: "2-digit", 
        minute: "2-digit",
        hour12: true 
    });
}

function delay(ms) {
    return new Promise(resolve => setTimeout(resolve, ms));
}

function scrollToBottom() {
    const chatArea = document.getElementById("chatArea");
    requestAnimationFrame(() => {
        chatArea.scrollTop = chatArea.scrollHeight;
    });
}
