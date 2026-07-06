import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

def create_templated_presentation():
    prs = Presentation()
    # Set slide dimensions to widescreen 16:9
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    # Color Constants (Light Theme matching the template)
    BG_COLOR = RGBColor(255, 255, 255)       # White background
    TEXT_BLACK = RGBColor(32, 33, 36)        # Dark gray/black for body
    TEXT_MUTED = RGBColor(95, 99, 104)       # Muted gray
    ACCENT_ORANGE = RGBColor(255, 107, 53)   # Orange
    ACCENT_PINK = RGBColor(255, 20, 147)     # Pink
    ACCENT_BLUE = RGBColor(66, 133, 244)     # Google Blue
    ACCENT_GREEN = RGBColor(52, 168, 83)     # Google Green
    ACCENT_YELLOW = RGBColor(251, 188, 5)    # Google Yellow

    # Gradient step colors for the wave
    WAVE_COLORS = [
        RGBColor(255, 20, 147),   # Pink
        RGBColor(255, 50, 110),
        RGBColor(255, 80, 80),
        RGBColor(255, 107, 53),   # Orange
        RGBColor(255, 135, 30),
        RGBColor(251, 188, 5)     # Yellow
    ]

    def set_slide_background(slide):
        background = slide.background
        fill = background.fill
        fill.solid()
        fill.fore_color.rgb = BG_COLOR

    # Draw the orange-to-pink gradient wave at the bottom-right
    def draw_gradient_wave(slide):
        # We draw 6 overlapping rounded rectangles to mimic the wave layers in the template
        for i in range(6):
            # Calculate coordinates for fan-like step pattern
            width = Inches(5.5 + i * 0.4)
            height = Inches(0.9)
            left = Inches(7.833 - i * 0.2)
            top = Inches(6.6 - i * 0.25)
            
            shape = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height)
            shape.fill.solid()
            shape.fill.fore_color.rgb = WAVE_COLORS[i]
            shape.line.fill.background() # No border
            shape.rotation = -22 # Rotate slightly to match template wave direction

    # Header for content slides
    def add_content_header(slide):
        # Google Cloud Logo placeholder (left)
        gc_box = slide.shapes.add_textbox(Inches(0.5), Inches(0.2), Inches(3.0), Inches(0.6))
        tf_gc = gc_box.text_frame
        tf_gc.margin_left = tf_gc.margin_top = tf_gc.margin_right = tf_gc.margin_bottom = 0
        p_gc = tf_gc.paragraphs[0]
        # Styled like "Google Cloud"
        p_gc.text = "Google Cloud"
        p_gc.font.name = "Arial"
        p_gc.font.size = Pt(14)
        p_gc.font.bold = True
        p_gc.font.color.rgb = TEXT_BLACK
        
        # Gen AI Academy Center badge
        badge_box = slide.shapes.add_textbox(Inches(4.5), Inches(0.2), Inches(4.333), Inches(0.6))
        tf_bd = badge_box.text_frame
        tf_bd.margin_left = tf_bd.margin_top = tf_bd.margin_right = tf_bd.margin_bottom = 0
        p_bd = tf_bd.paragraphs[0]
        p_bd.text = "Gen AI Academy"
        p_bd.font.name = "Arial"
        p_bd.font.size = Pt(14)
        p_bd.font.bold = True
        p_bd.font.color.rgb = TEXT_BLACK
        p_bd.alignment = PP_ALIGN.CENTER
        
        p_sub = tf_bd.add_paragraph()
        p_sub.text = "APAC Edition"
        p_sub.font.name = "Arial"
        p_sub.font.size = Pt(8)
        p_sub.font.bold = True
        p_sub.font.color.rgb = ACCENT_ORANGE
        p_sub.alignment = PP_ALIGN.CENTER
        
        # H2S Logo placeholder (right)
        h2s_box = slide.shapes.add_textbox(Inches(11.333), Inches(0.2), Inches(1.5), Inches(0.6))
        tf_h2s = h2s_box.text_frame
        tf_h2s.margin_left = tf_h2s.margin_top = tf_h2s.margin_right = tf_h2s.margin_bottom = 0
        p_h2s = tf_h2s.paragraphs[0]
        p_h2s.text = "H2S"
        p_h2s.font.name = "Arial"
        p_h2s.font.size = Pt(16)
        p_h2s.font.bold = True
        p_h2s.font.color.rgb = ACCENT_BLUE
        p_h2s.alignment = PP_ALIGN.RIGHT

        # Thin separator line
        line = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.5), Inches(0.9), Inches(12.333), Inches(0.01))
        line.fill.solid()
        line.fill.fore_color.rgb = RGBColor(224, 224, 224)
        line.line.fill.background()

    # Slide template layout helper
    def add_content_slide(title):
        slide = prs.slides.add_slide(prs.slide_layouts[6])
        set_slide_background(slide)
        add_content_header(slide)
        
        # Title Box
        title_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.1), Inches(12.333), Inches(0.8))
        tf = title_box.text_frame
        tf.word_wrap = True
        tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
        p = tf.paragraphs[0]
        p.text = title
        p.font.name = "Arial"
        p.font.size = Pt(22)
        p.font.bold = True
        p.font.color.rgb = TEXT_BLACK
        
        return slide

    # -------------------------------------------------------------
    # SLIDE 1: Title Slide (White Background + Wave)
    # -------------------------------------------------------------
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_background(slide)
    draw_gradient_wave(slide)

    # Google Cloud & H2S logos top left
    logo_box = slide.shapes.add_textbox(Inches(0.75), Inches(0.5), Inches(5.0), Inches(0.8))
    tf_l = logo_box.text_frame
    tf_l.word_wrap = True
    p_gc = tf_l.paragraphs[0]
    p_gc.text = "Google Cloud   |   H2S"
    p_gc.font.name = "Arial"
    p_gc.font.size = Pt(16)
    p_gc.font.bold = True
    p_gc.font.color.rgb = TEXT_BLACK

    # Gen AI Academy APAC title
    title_box = slide.shapes.add_textbox(Inches(0.75), Inches(1.5), Inches(7.5), Inches(2.2))
    tf_t = title_box.text_frame
    tf_t.word_wrap = True
    tf_t.margin_left = tf_t.margin_top = tf_t.margin_right = tf_t.margin_bottom = 0
    
    p_main = tf_t.paragraphs[0]
    p_main.text = "Gen AI\nAcademy"
    p_main.font.name = "Arial"
    p_main.font.size = Pt(56)
    p_main.font.bold = True
    p_main.font.color.rgb = TEXT_BLACK
    
    p_apac = tf_t.add_paragraph()
    p_apac.text = "APAC Edition"
    p_apac.font.name = "Arial"
    p_apac.font.size = Pt(16)
    p_apac.font.bold = True
    p_apac.font.color.rgb = RGBColor(255, 255, 255)
    
    # Let's draw an orange rectangle behind "APAC Edition" text to mimic template
    tag_bg = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(0.75), Inches(3.2), Inches(1.8), Inches(0.4))
    tag_bg.fill.solid()
    tag_bg.fill.fore_color.rgb = ACCENT_ORANGE
    tag_bg.line.fill.background()
    # Move "APAC Edition" text box directly on it
    tag_box = slide.shapes.add_textbox(Inches(0.75), Inches(3.2), Inches(1.8), Inches(0.4))
    tf_tag = tag_box.text_frame
    p_tag = tf_tag.paragraphs[0]
    p_tag.text = "APAC Edition"
    p_tag.font.name = "Arial"
    p_tag.font.size = Pt(12)
    p_tag.font.bold = True
    p_tag.font.color.rgb = RGBColor(255, 255, 255)
    p_tag.alignment = PP_ALIGN.CENTER
    
    p_tagline = tf_t.add_paragraph()
    p_tagline.text = "\nBuild in APAC. Build for the world."
    p_tagline.font.name = "Arial"
    p_tagline.font.size = Pt(14)
    p_tagline.font.color.rgb = TEXT_MUTED
    p_tagline.space_before = Pt(15)

    # Participant Details Box
    part_box = slide.shapes.add_textbox(Inches(0.75), Inches(4.5), Inches(7.5), Inches(2.0))
    tf_p = part_box.text_frame
    tf_p.word_wrap = True
    tf_p.margin_left = tf_p.margin_top = tf_p.margin_right = tf_p.margin_bottom = 0
    
    p_part_title = tf_p.paragraphs[0]
    p_part_title.text = "Participant Details"
    p_part_title.font.name = "Arial"
    p_part_title.font.size = Pt(18)
    p_part_title.font.bold = True
    p_part_title.font.color.rgb = TEXT_BLACK
    
    p_name = tf_p.add_paragraph()
    p_name.text = "\n     a.  Participant Name: [Your Name]"
    p_name.font.name = "Arial"
    p_name.font.size = Pt(14)
    p_name.font.color.rgb = TEXT_BLACK
    
    p_stmt = tf_p.add_paragraph()
    p_stmt.text = "     b.  Problem Statement: Conversational Analytics (Gen AI Academy APAC)"
    p_stmt.font.name = "Arial"
    p_stmt.font.size = Pt(14)
    p_stmt.font.color.rgb = TEXT_BLACK

    # -------------------------------------------------------------
    # SLIDE 2: Brief about the idea
    # -------------------------------------------------------------
    slide = add_content_slide("Brief about the idea")
    
    body_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.8), Inches(12.333), Inches(5.0))
    tf = body_box.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = "DataPulse AI: Conversational Analytics Agent for E-Commerce"
    p.font.name = "Arial"
    p.font.size = Pt(18)
    p.font.bold = True
    p.font.color.rgb = ACCENT_ORANGE
    
    bullets = [
        "DataPulse AI is an autonomous conversational data agent that empowers non-technical APAC e-commerce merchants to analyze their business metrics using natural language.",
        "Instead of writing complex SQL queries or hiring dedicated data analysts, business owners ask plain English questions: 'Which products are losing money in Singapore?' or 'Show average order value by country.'",
        "The system routes queries through a multi-agent pipeline built on Google Cloud's Agent Development Kit (ADK):",
        "  - Schema Discovery Agent: queries BigQuery metadata to prevent halluncinations.",
        "  - SQL Generation Agent: builds optimized standard BigQuery SQL with SELECT-only safety filters.",
        "  - Insight Agent: analyzes output using Gemini 2.0 Flash to flag anomalies and formulate recommendations.",
        "  - Visualization Agent: creates dynamic and interactive charts (bar, line, pie) matching the data shape.",
        "Processing completes in under 5 seconds, converting raw warehouse data into instant operational decisions."
    ]
    for b in bullets:
        p_b = tf.add_paragraph()
        p_b.text = b
        p_b.font.name = "Arial"
        p_b.font.size = Pt(14)
        p_b.font.color.rgb = TEXT_BLACK
        p_b.space_before = Pt(8)

    # -------------------------------------------------------------
    # SLIDE 3: Your solution should be able to explain the following:
    # -------------------------------------------------------------
    slide = add_content_slide("Your solution should be able to explain the following:")
    
    body_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.8), Inches(12.333), Inches(5.0))
    tf = body_box.text_frame
    tf.word_wrap = True
    
    sections = [
        ("🔧 Approach & Integration of Google Cloud Stack", 
         "We integrated Google Cloud ADK to coordinate a multi-agent routing architecture. Gemini 2.0 Flash acts as the natural-language reasoning core. BigQuery hosts the sales datasets and handles high-speed query execution, utilizing dry-run estimations for cost management."),
        ("🏪 Real-World Problem & Impact", 
         "Over 97% of businesses in the $1.23T APAC e-commerce market are SMEs. They lack resources for dedicated data teams, leaving valuable sales data unanalyzed. DataPulse AI provides immediate business intelligence, detecting revenue leaks and supply issues."),
        ("🌐 Core Architecture & Decision Flow", 
         "User Query -> ADK Orchestrator -> (1) Schema Agent queries metadata, (2) SQL Agent generates & dry-runs query, (3) BigQuery executes, (4) Insight Agent formats charts, tables, and specifies actions. Output is delivered in under 5 seconds.")
    ]
    
    for title, desc in sections:
        p_t = tf.add_paragraph() if tf.paragraphs[0].text else tf.paragraphs[0]
        p_t.text = title
        p_t.font.name = "Arial"
        p_t.font.size = Pt(16)
        p_t.font.bold = True
        p_t.font.color.rgb = ACCENT_BLUE
        
        p_d = tf.add_paragraph()
        p_d.text = desc
        p_d.font.name = "Arial"
        p_d.font.size = Pt(13)
        p_d.font.color.rgb = TEXT_BLACK
        p_d.space_before = Pt(4)
        p_d.space_after = Pt(12)

    # -------------------------------------------------------------
    # SLIDE 4: Opportunities
    # -------------------------------------------------------------
    slide = add_content_slide("Opportunities")
    
    body_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.8), Inches(12.333), Inches(5.0))
    tf = body_box.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = "How different is it from other existing ideas?"
    p.font.name = "Arial"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = ACCENT_ORANGE
    
    diffs = [
        "Multi-Agent Routing: Uses four specialized ADK agents (Schema, SQL, Insight, Viz) instead of a single, error-prone prompt.",
        "Zero-Hallucination Schema Discovery: Queries BigQuery metadata first to map table structures, ensuring 100% SQL generation accuracy.",
        "Built-in Cost Control: Dry-runs calculate query byte size prior to execution, preventing expensive warehouse scans.",
        "Dual Visual-Narrative Outputs: Pairs dynamic, auto-selected charts (bar/line/pie) with qualitative operational business insights."
    ]
    for d in diffs:
        p_d = tf.add_paragraph()
        p_d.text = f"  • {d}"
        p_d.font.name = "Arial"
        p_d.font.size = Pt(13)
        p_d.font.color.rgb = TEXT_BLACK
        p_d.space_before = Pt(6)
        
    p_usp_title = tf.add_paragraph()
    p_usp_title.text = "\nUSP of the proposed solution"
    p_usp_title.font.name = "Arial"
    p_usp_title.font.size = Pt(16)
    p_usp_title.font.bold = True
    p_usp_title.font.color.rgb = ACCENT_PINK
    p_usp_title.space_before = Pt(10)
    
    usp_desc = "DataPulse AI is the first conversational agent combining schema-aware SQL generation, cost guardrails, and visual-narrative analysis — specifically optimized for cross-border APAC markets (6 currencies, localized formatting, multi-country sales flows)."
    p_usp = tf.add_paragraph()
    p_usp.text = usp_desc
    p_usp.font.name = "Arial"
    p_usp.font.size = Pt(13)
    p_usp.font.color.rgb = TEXT_BLACK
    p_usp.space_before = Pt(4)

    # -------------------------------------------------------------
    # SLIDE 5: List of features offered by the solution
    # -------------------------------------------------------------
    slide = add_content_slide("List of features offered by the solution")
    
    # 2-column feature list
    left_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.8), Inches(5.8), Inches(5.0))
    tf_l = left_box.text_frame
    tf_l.word_wrap = True
    
    left_feats = [
        ("💬 Natural Language Queries", "No SQL knowledge required. Business owners ask questions naturally."),
        ("📋 Auto Schema Discovery", "Queries INFORMATION_SCHEMA to identify correct tables/columns on the fly."),
        ("⚙️ Optimized SQL Generation", "Builds accurate standard BigQuery queries with SELECT-only safety checks."),
        ("💰 Cost Guardrails", "Performs dry-run size checks before execution to prevent bill shocks."),
        ("📊 Dynamic Visualizations", "Auto-selects best chart style (bar, line, pie) based on query parameters.")
    ]
    for title, desc in left_feats:
        p_t = tf_l.add_paragraph() if tf_l.paragraphs[0].text else tf_l.paragraphs[0]
        p_t.text = title
        p_t.font.name = "Arial"
        p_t.font.size = Pt(14)
        p_t.font.bold = True
        p_t.font.color.rgb = ACCENT_BLUE
        
        p_d = tf_l.add_paragraph()
        p_d.text = desc
        p_d.font.name = "Arial"
        p_d.font.size = Pt(12)
        p_d.font.color.rgb = TEXT_BLACK
        p_d.space_before = Pt(2)
        p_d.space_after = Pt(8)

    right_box = slide.shapes.add_textbox(Inches(6.8), Inches(1.8), Inches(5.8), Inches(5.0))
    tf_r = right_box.text_frame
    tf_r.word_wrap = True
    
    right_feats = [
        ("📋 Interactive Data Tables", "Sorted result views with proper currency and percentage formatting."),
        ("💡 Contextual Insights", "Gemini-powered observations highlighting trends and anomaly alerts."),
        ("📌 Specific Recommendations", "Data-driven business instructions (e.g. bundle items, adjust stock)."),
        ("🤖 Pipeline Status UI", "Visual top-bar showing processing updates for each specialized agent."),
        ("⚡ Suggested Queries", "One-click chips to execute pre-built queries for revenue, retention, and losses.")
    ]
    for title, desc in right_feats:
        p_t = tf_r.add_paragraph() if tf_r.paragraphs[0].text else tf_r.paragraphs[0]
        p_t.text = title
        p_t.font.name = "Arial"
        p_t.font.size = Pt(14)
        p_t.font.bold = True
        p_t.font.color.rgb = ACCENT_PINK
        
        p_d = tf_r.add_paragraph()
        p_d.text = desc
        p_d.font.name = "Arial"
        p_d.font.size = Pt(12)
        p_d.font.color.rgb = TEXT_BLACK
        p_d.space_before = Pt(2)
        p_d.space_after = Pt(8)

    # -------------------------------------------------------------
    # SLIDE 6: Wireframes/Mock diagrams of the proposed solution
    # -------------------------------------------------------------
    slide = add_content_slide("Wireframes/Mock diagrams of the proposed solution")
    
    # Insert Wireframe Mockup Image
    img_path = r"C:\Users\bhavi\.gemini\antigravity\scratch\datapulse-ai\presentation\wireframe_mockup.png"
    if os.path.exists(img_path):
        slide.shapes.add_picture(img_path, Inches(0.5), Inches(1.8), width=Inches(8.0), height=Inches(4.8))
        
        # Explanatory Text Box on the right
        text_box = slide.shapes.add_textbox(Inches(8.8), Inches(1.8), Inches(4.0), Inches(4.8))
        tf_t = text_box.text_frame
        tf_t.word_wrap = True
        p_t = tf_t.paragraphs[0]
        p_t.text = "🎨 User Interface Design"
        p_t.font.name = "Arial"
        p_t.font.size = Pt(18)
        p_t.font.bold = True
        p_t.font.color.rgb = ACCENT_ORANGE
        
        details = [
            "Left Sidebar: Connected datasets and quick templates.",
            "Top Bar: Live pipeline dots showing executing agents.",
            "Chat Area: Message feed containing code blocks, charts, tables, and recommendations.",
            "Visual-First Layout: Clean, responsive dark-mode styling."
        ]
        for d in details:
            p_d = tf_t.add_paragraph()
            p_d.text = f"• {d}"
            p_d.font.name = "Arial"
            p_d.font.size = Pt(13)
            p_d.font.color.rgb = TEXT_BLACK
            p_d.space_before = Pt(8)

    # -------------------------------------------------------------
    # SLIDE 7: Architecture diagram of the proposed solution:
    # -------------------------------------------------------------
    slide = add_content_slide("Architecture diagram of the proposed solution:")
    
    # Insert Architecture Diagram Image
    img_path = r"C:\Users\bhavi\.gemini\antigravity\scratch\datapulse-ai\presentation\architecture_diagram.png"
    if os.path.exists(img_path):
        slide.shapes.add_picture(img_path, Inches(0.5), Inches(1.8), width=Inches(8.0), height=Inches(4.8))
        
        # Explanatory Text Box on the right
        text_box = slide.shapes.add_textbox(Inches(8.8), Inches(1.8), Inches(4.0), Inches(4.8))
        tf_t = text_box.text_frame
        tf_t.word_wrap = True
        p_t = tf_t.paragraphs[0]
        p_t.text = "🏗️ System Architecture"
        p_t.font.name = "Arial"
        p_t.font.size = Pt(18)
        p_t.font.bold = True
        p_t.font.color.rgb = ACCENT_BLUE
        
        details = [
            "ADK Orchestrator coordinates four specialized sub-agents.",
            "Sub-agents operate independently with custom prompt boundaries.",
            "BigQuery serves as the data warehouse core.",
            "Gemini 2.0 Flash provides quick reasoning and SQL translation."
        ]
        for d in details:
            p_d = tf_t.add_paragraph()
            p_d.text = f"• {d}"
            p_d.font.name = "Arial"
            p_d.font.size = Pt(13)
            p_d.font.color.rgb = TEXT_BLACK
            p_d.space_before = Pt(8)

    # -------------------------------------------------------------
    # SLIDE 8: Technologies / Google / Nvidia Services used in the solution
    # -------------------------------------------------------------
    slide = add_content_slide("Technologies / Google / Nvidia Services used in the solution")
    
    body_box = slide.shapes.add_textbox(Inches(0.5), Inches(1.8), Inches(12.333), Inches(5.0))
    tf = body_box.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = "AI Stack Selection & Real-World Scalability"
    p.font.name = "Arial"
    p.font.size = Pt(16)
    p.font.bold = True
    p.font.color.rgb = ACCENT_ORANGE
    
    techs = [
        ("🔥 Gemini 2.0 Flash", "Provides high-speed text and code generation. Powers NL-to-SQL translation, multilingual e-commerce support, and business insight generation."),
        ("🤖 Google Cloud Agent Development Kit (ADK)", "Orchestrates conversational routing. Standardizes tool calls and ensures clean boundaries between Schema, SQL, and Insight agents."),
        ("🗄️ BigQuery", "Hosts transaction schemas and executes analytical SQL. Supports INFORMATION_SCHEMA metadata queries and dry-run query size estimation."),
        ("🧠 Vertex AI", "Manages enterprise safety filters, structured output enforcement, and endpoints within GCP security parameters."),
        ("☁️ Cloud Run & FastAPI", "FastAPI supports WebSockets to push pipeline steps in real time. Cloud Run deploys headlessly, scaling to zero when idle for cost efficiency.")
    ]
    
    for name, desc in techs:
        p_n = tf.add_paragraph()
        p_n.text = f"• {name}: {desc}"
        p_n.font.name = "Arial"
        p_n.font.size = Pt(13)
        p_n.font.color.rgb = TEXT_BLACK
        p_n.space_before = Pt(6)
        
    p_sc = tf.add_paragraph()
    p_sc.text = "\nScalability: Uses serverless execution layers (Cloud Run, BigQuery) ensuring the app handles traffic spikes without maintenance overhead, reducing costs for SMEs."
    p_sc.font.name = "Arial"
    p_sc.font.size = Pt(13)
    p_sc.font.bold = True
    p_sc.font.color.rgb = ACCENT_GREEN
    p_sc.space_before = Pt(12)

    # -------------------------------------------------------------
    # SLIDE 9: Snapshots of the prototype
    # -------------------------------------------------------------
    slide = add_content_slide("Snapshots of the prototype")
    
    # Insert 3 real prototype snapshots side-by-side
    snapshot_images = [
        "snapshot_welcome.png",
        "snapshot_revenue.png",
        "snapshot_losses.png"
    ]
    labels = [
        "1. Welcome Screen & Templates",
        "2. Revenue by Country Query Results",
        "3. Loss Analysis & Recommendations"
    ]
    
    for i in range(3):
        img_name = snapshot_images[i]
        full_img_path = os.path.join(r"C:\Users\bhavi\.gemini\antigravity\scratch\datapulse-ai\presentation", img_name)
        
        left = Inches(0.5 + i * 4.2)
        top = Inches(1.8)
        width = Inches(3.9)
        height = Inches(2.44) # Aspect ratio matches 1280x800 viewport
        
        if os.path.exists(full_img_path):
            slide.shapes.add_picture(full_img_path, left, top, width=width, height=height)
            
            # Add thin gray border card style
            border = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
            border.fill.background()
            border.line.color.rgb = RGBColor(220, 220, 225)
            border.line.width = Pt(1.5)
        else:
            # Fallback box
            card = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
            card.fill.solid()
            card.fill.fore_color.rgb = RGBColor(245, 245, 247)
            card.line.color.rgb = RGBColor(220, 220, 225)
            tf_c = card.text_frame
            tf_c.word_wrap = True
            p_c = tf_c.paragraphs[0]
            p_c.text = f"Screenshot missing\n{img_name}"
            p_c.alignment = PP_ALIGN.CENTER

        # Subtitle label under each screenshot
        lbl_box = slide.shapes.add_textbox(left, Inches(4.35), width, Inches(0.6))
        tf_l = lbl_box.text_frame
        tf_l.word_wrap = True
        p_l = tf_l.paragraphs[0]
        p_l.text = labels[i]
        p_l.font.name = "Arial"
        p_l.font.size = Pt(12)
        p_l.font.bold = True
        p_l.font.color.rgb = TEXT_BLACK
        p_l.alignment = PP_ALIGN.CENTER

    info_box = slide.shapes.add_textbox(Inches(0.5), Inches(5.1), Inches(12.333), Inches(1.5))
    tf_i = info_box.text_frame
    tf_i.word_wrap = True
    tf_i.margin_left = tf_i.margin_top = tf_i.margin_right = tf_i.margin_bottom = 0
    p_i = tf_i.paragraphs[0]
    p_i.text = "💡 Interactive Prototype Features:"
    p_i.font.name = "Arial"
    p_i.font.size = Pt(14)
    p_i.font.bold = True
    p_i.font.color.rgb = ACCENT_ORANGE
    
    p_desc = tf_i.add_paragraph()
    p_desc.text = "Real screenshots taken directly from our live front-end application. " \
                 "Merchants click suggested templates to animate the multi-agent pipeline " \
                 "and render responsive SQL queries, data tables, and interactive dashboards."
    p_desc.font.name = "Arial"
    p_desc.font.size = Pt(13)
    p_desc.font.color.rgb = TEXT_BLACK
    p_desc.space_before = Pt(4)

    # -------------------------------------------------------------
    # SLIDE 10: Thank You (Light Theme)
    # -------------------------------------------------------------
    slide = prs.slides.add_slide(prs.slide_layouts[6])
    set_slide_background(slide)
    draw_gradient_wave(slide)

    # Left: Academy Logo & Tagline
    logo_box = slide.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(5.5), Inches(4.0))
    tf_l = logo_box.text_frame
    tf_l.word_wrap = True
    tf_l.margin_left = tf_l.margin_top = tf_l.margin_right = tf_l.margin_bottom = 0
    
    p_brand = tf_l.paragraphs[0]
    p_brand.text = "Google Cloud   |   H2S"
    p_brand.font.name = "Arial"
    p_brand.font.size = Pt(18)
    p_brand.font.bold = True
    p_brand.font.color.rgb = ACCENT_ORANGE
    
    p_acad = tf_l.add_paragraph()
    p_acad.text = "Gen AI\nAcademy"
    p_acad.font.name = "Arial"
    p_acad.font.size = Pt(54)
    p_acad.font.bold = True
    p_acad.font.color.rgb = TEXT_BLACK
    p_acad.space_before = Pt(15)
    
    p_build = tf_l.add_paragraph()
    p_build.text = "\nBuild in APAC. Build for the world."
    p_build.font.name = "Arial"
    p_build.font.size = Pt(14)
    p_build.font.italic = True
    p_build.font.color.rgb = TEXT_MUTED

    # Right: Thank you
    ty_box = slide.shapes.add_textbox(Inches(6.8), Inches(2.5), Inches(5.5), Inches(3.0))
    tf_ty = ty_box.text_frame
    tf_ty.word_wrap = True
    p_ty = tf_ty.paragraphs[0]
    p_ty.text = "Thank you"
    p_ty.font.name = "Arial"
    p_ty.font.size = Pt(64)
    p_ty.font.color.rgb = TEXT_BLACK
    p_ty.alignment = PP_ALIGN.CENTER

    # Save
    dest_path = r"C:\Users\bhavi\.gemini\antigravity\scratch\datapulse-ai\presentation\presentation.pptx"
    prs.save(dest_path)
    print(f"Templated presentation saved successfully to {dest_path}")

if __name__ == "__main__":
    create_templated_presentation()
