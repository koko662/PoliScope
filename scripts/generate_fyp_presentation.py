# -*- coding: utf-8 -*-
"""
Generate High-Quality, Humanized FYP Defense Presentation for PoliScope.
Authored for: Isha Thapa Magar
Degree: Bachelor of Computer Science (Hons) in Data Science
Faculty of AI & Robotics, Raffles University
"""

import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

# Initialize Presentation
prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
blank_layout = prs.slide_layouts[6]

# Color Palette Definitions
C_NAVY_DARK = RGBColor(15, 23, 42)      # #0F172A
C_NAVY_LIGHT = RGBColor(30, 41, 59)     # #1E293B
C_BLUE_PRIMARY = RGBColor(37, 99, 235)  # #2563EB
C_BLUE_ACCENT = RGBColor(96, 165, 250)  # #60A5FA
C_EMERALD = RGBColor(16, 185, 129)      # #10B981
C_RED_ACCENT = RGBColor(239, 68, 68)    # #EF4444
C_AMBER = RGBColor(245, 158, 11)        # #F59E0B
C_BG_LIGHT = RGBColor(248, 250, 252)    # #F8FAFC
C_CARD_BG = RGBColor(255, 255, 255)     # #FFFFFF
C_BORDER_LIGHT = RGBColor(226, 232, 240)# #E2E8F0
C_TEXT_DARK = RGBColor(30, 41, 59)      # #1E293B
C_TEXT_MUTED = RGBColor(100, 116, 139)  # #64748B
C_WHITE = RGBColor(255, 255, 255)

def apply_background(slide, color):
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
    bg.fill.solid()
    bg.fill.fore_color.rgb = color
    bg.line.fill.background()
    return bg

def add_header(slide, category, title, subtitle=""):
    header_box = slide.shapes.add_textbox(Inches(0.8), Inches(0.45), Inches(11.733), Inches(1.1))
    tf = header_box.text_frame
    tf.word_wrap = True
    tf.margin_left = tf.margin_top = tf.margin_right = tf.margin_bottom = 0
    
    # Category Chip
    p_cat = tf.paragraphs[0]
    p_cat.text = category.upper()
    p_cat.font.size = Pt(9.5)
    p_cat.font.bold = True
    p_cat.font.color.rgb = C_BLUE_PRIMARY
    p_cat.space_after = Pt(2)

    # Title
    p_title = tf.add_paragraph()
    p_title.text = title
    p_title.font.size = Pt(21)
    p_title.font.bold = True
    p_title.font.color.rgb = C_NAVY_DARK
    
    if subtitle:
        p_sub = tf.add_paragraph()
        p_sub.text = subtitle
        p_sub.font.size = Pt(11)
        p_sub.font.color.rgb = C_TEXT_MUTED
        p_sub.space_before = Pt(2)

def add_card(slide, left, top, width, height, bg_color=C_CARD_BG, border_color=C_BORDER_LIGHT):
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    card.fill.solid()
    card.fill.fore_color.rgb = bg_color
    if border_color:
        card.line.color.rgb = border_color
        card.line.width = Pt(1)
    else:
        card.line.fill.background()
    return card

def add_stat_box(slide, left, top, width, height, number_str, label_str, accent_color=C_BLUE_PRIMARY):
    add_card(slide, left, top, width, height, C_CARD_BG, C_BORDER_LIGHT)
    tb = slide.shapes.add_textbox(Inches(left + 0.15), Inches(top + 0.1), Inches(width - 0.3), Inches(height - 0.2))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_top = tf.margin_bottom = tf.margin_left = tf.margin_right = 0
    
    p_num = tf.paragraphs[0]
    p_num.text = number_str
    p_num.font.size = Pt(26)
    p_num.font.bold = True
    p_num.font.color.rgb = accent_color
    p_num.alignment = PP_ALIGN.CENTER
    
    p_lbl = tf.add_paragraph()
    p_lbl.text = label_str
    p_lbl.font.size = Pt(9.5)
    p_lbl.font.color.rgb = C_TEXT_MUTED
    p_lbl.alignment = PP_ALIGN.CENTER

def add_speaker_note(slide, note_text):
    notes_slide = slide.notes_slide
    tf = notes_slide.notes_text_frame
    tf.text = note_text

# ==============================================================================
# SLIDE 1: Title Slide (Dark Modern Theme)
# ==============================================================================
s1 = prs.slides.add_slide(blank_layout)
apply_background(s1, C_NAVY_DARK)

# Accent Top Bar
top_bar = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(0.8), Inches(2.2), Inches(0.08))
top_bar.fill.solid()
top_bar.fill.fore_color.rgb = C_BLUE_ACCENT
top_bar.line.fill.background()

# Title text box
tb1 = s1.shapes.add_textbox(Inches(0.8), Inches(1.2), Inches(11.733), Inches(4.5))
tf1 = tb1.text_frame
tf1.word_wrap = True

p_pres = tf1.paragraphs[0]
p_pres.text = "FINAL YEAR PROJECT DEFENSE | DECEMBER 2024"
p_pres.font.size = Pt(11)
p_pres.font.bold = True
p_pres.font.color.rgb = C_BLUE_ACCENT
p_pres.space_after = Pt(12)

p_main = tf1.add_paragraph()
p_main.text = "POLISCOPE"
p_main.font.size = Pt(44)
p_main.font.bold = True
p_main.font.color.rgb = C_WHITE
p_main.space_after = Pt(4)

p_sub = tf1.add_paragraph()
p_sub.text = "Macroeconomic Risk Intelligence and Political Stability Prediction"
p_sub.font.size = Pt(22)
p_sub.font.color.rgb = RGBColor(203, 213, 225)
p_sub.space_after = Pt(28)

p_meta = tf1.add_paragraph()
p_meta.text = "Candidate: Isha Thapa Magar  |  B.Sc. (Hons) in Data Science\nFaculty of AI & Robotics, Raffles University"
p_meta.font.size = Pt(13)
p_meta.font.color.rgb = RGBColor(148, 163, 184)
p_meta.space_after = Pt(24)

# Badges at bottom
card_b = add_card(s1, 0.8, 5.8, 11.733, 0.85, C_NAVY_LIGHT, None)
tb_b = s1.shapes.add_textbox(Inches(1.0), Inches(5.95), Inches(11.333), Inches(0.55))
tf_b = tb_b.text_frame
p_b = tf_b.paragraphs[0]
p_b.text = "Project Highlights:  41 Sovereign Nations  ·  28 Years Longitudinal Data  ·  Explainable ML (R² = 0.9918)  ·  Interactive Django Web Platform"
p_b.font.size = Pt(11.5)
p_b.font.bold = True
p_b.font.color.rgb = RGBColor(226, 232, 240)

add_speaker_note(s1, "Good morning, respected supervisor and members of the evaluation committee. Today, I am proud to present my Final Year Project, PoliScope—an explainable macroeconomic risk intelligence and political stability prediction platform. Over the next fifteen minutes, I will walk you through the motivation behind this research, our empirical findings across 41 sovereign nations, our machine learning experiments, and the interactive web platform I developed.")

# ==============================================================================
# SLIDE 2: Executive Summary & Project Vision
# ==============================================================================
s2 = prs.slides.add_slide(blank_layout)
apply_background(s2, C_BG_LIGHT)
add_header(s2, "Project Overview", "Executive Summary: What is PoliScope?", "Bridging macroeconomic indicators and political stability forecasting through explainable AI.")

# Left Card: The Core Research Question
add_card(s2, 0.8, 1.8, 5.6, 3.8)
tb_q = s2.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(5.2), Inches(3.4))
tf_q = tb_q.text_frame
tf_q.word_wrap = True
p = tf_q.paragraphs[0]
p.text = "The Central Research Question"
p.font.size = Pt(15)
p.font.bold = True
p.font.color.rgb = C_BLUE_PRIMARY
p.space_after = Pt(10)

p2 = tf_q.add_paragraph()
p2.text = "Can readily available macroeconomic indicators—such as inflation, unemployment, per capita income, and demographic growth—reliably forecast political stability?"
p2.font.size = Pt(12)
p2.font.bold = True
p2.font.color.rgb = C_NAVY_DARK
p2.space_after = Pt(10)

p3 = tf_q.add_paragraph()
p3.text = "PoliScope was built to answer this question by taking 28 years of World Bank governance and development data, training supervised regression models, and making the insights accessible through an interactive web application with real-time scenario simulation dials."
p3.font.size = Pt(11)
p3.font.color.rgb = C_TEXT_MUTED

# Right Card: The Three Pillars
add_card(s2, 6.7, 1.8, 5.8, 3.8)
tb_p = s2.shapes.add_textbox(Inches(6.9), Inches(2.0), Inches(5.4), Inches(3.4))
tf_p = tb_p.text_frame
tf_p.word_wrap = True

p = tf_p.paragraphs[0]
p.text = "The Three Project Pillars"
p.font.size = Pt(15)
p.font.bold = True
p.font.color.rgb = C_NAVY_DARK
p.space_after = Pt(12)

pillars = [
    ("1. Data Harmonization Pipeline", "Automated ingestion, cleaning, and lag-1 feature engineering uniting disparate World Bank WGI and WDI datasets."),
    ("2. Explainable Machine Learning", "Benchmarking Random Forest, Gradient Boosting, and Linear Regression with strict out-of-sample temporal testing (2020–2025)."),
    ("3. Interactive Risk Terminal", "Full-stack Django web application enabling analysts to run real-time 'what-if' economic stress tests without writing code.")
]
for title, desc in pillars:
    p_t = tf_p.add_paragraph()
    p_t.text = title
    p_t.font.size = Pt(11)
    p_t.font.bold = True
    p_t.font.color.rgb = C_BLUE_PRIMARY
    p_d = tf_p.add_paragraph()
    p_d.text = desc
    p_d.font.size = Pt(10)
    p_d.font.color.rgb = C_TEXT_MUTED
    p_d.space_after = Pt(6)

# Bottom Stats
add_stat_box(s2, 0.8, 5.85, 2.7, 1.15, "41", "Sovereign Economies")
add_stat_box(s2, 3.8, 5.85, 2.7, 1.15, "1,247", "Country-Year Observations")
add_stat_box(s2, 6.8, 5.85, 2.7, 1.15, "0.9918", "Out-of-Sample R² Score")
add_stat_box(s2, 9.8, 5.85, 2.7, 1.15, "< 20 ms", "Real-Time Inference Speed")

add_speaker_note(s2, "To summarize PoliScope: we set out to bridge the gap between academic political economy and practical data science. By harmonizing 1,247 country-year records across 41 nations and evaluating three machine learning architectures, we achieved an out-of-sample R² of 0.9918. Most importantly, we packaged this into a working web platform that delivers sub-20 millisecond scenario predictions.")

# ==============================================================================
# SLIDE 3: The Problem with Existing Political Risk Systems
# ==============================================================================
s3 = prs.slides.add_slide(blank_layout)
apply_background(s3, C_BG_LIGHT)
add_header(s3, "Problem Statement", "Why Traditional Political Risk Analysis Fails", "Examining the three critical bottlenecks in current governance and risk assessment frameworks.")

problems = [
    ("1. The Latency Gap", "Annual Lagged Reporting", "Institutional benchmarks like the World Bank Worldwide Governance Indicators (WGI) are published with a 9-to-12-month reporting latency. By the time scores are released, policy windows have passed and critical crises are already underway.", C_RED_ACCENT),
    ("2. The Paywall Barrier", "Proprietary Black Boxes", "Leading commercial intelligence services (e.g., ICRG by PRS Group) charge thousands of dollars for proprietary ratings. Their underlying weighting formulas are hidden trade secrets, preventing academic auditing and open civic oversight.", C_AMBER),
    ("3. The Static Limitation", "Zero Interactive Simulation", "Existing risk tools present static historical scorecards in PDF tables. Analysts cannot test hypothetical questions: 'What happens if our inflation rises by 12% or unemployment jumps by 5%?' Counterfactual testing was virtually impossible.", C_BLUE_PRIMARY)
]

for idx, (head, sub, desc, acc_color) in enumerate(problems):
    x = 0.8 + idx * 4.0
    add_card(s3, x, 1.8, 3.7, 5.1)
    
    # Top color strip
    strip = s3.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x + 0.3), Inches(2.0), Inches(3.1), Inches(0.08))
    strip.fill.solid()
    strip.fill.fore_color.rgb = acc_color
    strip.line.fill.background()
    
    tb = s3.shapes.add_textbox(Inches(x + 0.3), Inches(2.3), Inches(3.1), Inches(4.3))
    tf = tb.text_frame
    tf.word_wrap = True
    
    p1 = tf.paragraphs[0]
    p1.text = head
    p1.font.size = Pt(14)
    p1.font.bold = True
    p1.font.color.rgb = C_NAVY_DARK
    p1.space_after = Pt(2)
    
    p2 = tf.add_paragraph()
    p2.text = sub
    p2.font.size = Pt(10.5)
    p2.font.bold = True
    p2.font.color.rgb = acc_color
    p2.space_after = Pt(14)
    
    p3 = tf.add_paragraph()
    p3.text = desc
    p3.font.size = Pt(10.5)
    p3.font.color.rgb = C_TEXT_MUTED
    p3.line_spacing = 1.25

add_speaker_note(s3, "When examining existing political risk assessment tools, we identified three major bottlenecks. First, institutional indices like WGI are strictly retrospective, arriving with a 1-year lag. Second, private consultancy ratings like ICRG sit behind expensive paywalls and hide their weighting formulas. Third, existing reports are static PDFs—an analyst cannot simulate hypothetical shocks. PoliScope was conceived to eliminate all three barriers.")

# ==============================================================================
# SLIDE 4: Project Aim and Core Objectives
# ==============================================================================
s4 = prs.slides.add_slide(blank_layout)
apply_background(s4, C_BG_LIGHT)
add_header(s4, "Project Roadmap", "Research Aim and Technical Objectives", "Four structured engineering milestones guiding the design and validation of PoliScope.")

objectives = [
    ("Objective 1: Longitudinal Data Harmonization", "Collect, clean, and align 28 years (1996–2024) of World Bank governance (WGI) and macroeconomic (WDI) data across 41 countries. Implement automated imputation and format sniffing.", "Status: 100% Completed (1,247 country-year observations harmonized)"),
    ("Objective 2: Exploratory & Correlation Analysis", "Conduct multi-country trend analysis, construct historical stability heatmaps, and compute empirical Pearson correlations between macroeconomic variables and political stability.", "Status: 100% Completed (Resolved prototype data issues; true correlations verified)"),
    ("Objective 3: Machine Learning Model Development", "Formulate, train, and benchmark supervised regression models (Linear Regression, Random Forest, Gradient Boosting) using a strict out-of-sample temporal split (pre-2020 vs post-2020).", "Status: 100% Completed (Random Forest achieved R² = 0.9918, MAE = 0.0484)"),
    ("Objective 4: Interactive Web Platform Deployment", "Design and deploy a full-stack web dashboard using Python Django and Chart.js, featuring real-time what-if scenario simulation sliders, country dossiers, and radar comparisons.", "Status: 100% Completed (Full web app running with sub-20ms response latency)")
]

for idx, (title, desc, status) in enumerate(objectives):
    y = 1.8 + idx * 1.3
    add_card(s4, 0.8, y, 11.733, 1.15)
    
    tb = s4.shapes.add_textbox(Inches(1.0), Inches(y + 0.1), Inches(11.333), Inches(0.95))
    tf = tb.text_frame
    tf.word_wrap = True
    
    p1 = tf.paragraphs[0]
    p1.text = title
    p1.font.size = Pt(12)
    p1.font.bold = True
    p1.font.color.rgb = C_BLUE_PRIMARY
    
    p2 = tf.add_paragraph()
    p2.text = desc
    p2.font.size = Pt(9.5)
    p2.font.color.rgb = C_TEXT_DARK
    
    p3 = tf.add_paragraph()
    p3.text = status
    p3.font.size = Pt(9)
    p3.font.bold = True
    p3.font.color.rgb = C_EMERALD

add_speaker_note(s4, "Our project was organized around four core milestones: first, creating a clean longitudinal data pipeline; second, conducting thorough exploratory data analysis; third, training machine learning models under strict temporal validation; and fourth, building an intuitive web dashboard. I am pleased to report that all four objectives were fully realized.")

# ==============================================================================
# SLIDE 5: Theoretical Foundation - The Macro-Stability Nexus
# ==============================================================================
s5 = prs.slides.add_slide(blank_layout)
apply_background(s5, C_BG_LIGHT)
add_header(s5, "Theoretical Background", "The Macroeconomic-Stability Nexus", "How economic performance shapes state resilience: grounding data science in political economy.")

levers = [
    ("GDP per Capita", "Income & Welfare Cushion", "Modernization Theory (Lipset, 1959; Alesina, 1996)\nHigher income levels expand public services and social safety nets, providing a fiscal buffer that helps governments withstand exogenous shocks without institutional collapse.", C_BLUE_PRIMARY),
    ("Inflation Rate (CPI)", "Purchasing Power Shock", "Economic Grievance Theory (Collier & Hoeffler, 2004)\nUncontrolled inflation rapidly devalues wages and liquid savings. Spikes in food and fuel costs serve as the most reliable short-term triggers for street mobilization and anti-government unrest.", C_RED_ACCENT),
    ("Unemployment Rate", "Labor Market Inclusion", "Relative Deprivation Theory (Gurr, 1970; Urdal, 2006)\nHigh unemployment—especially youth unemployment—lowers the opportunity cost of rebellion. When young populations perceive systematic exclusion, social resentment and instability surge.", C_AMBER),
    ("Population Growth", "Demographic Pressure", "Resource Scarcity Models (Goldstone, 2002)\nRapid population expansion strains urban infrastructure, education, and healthcare delivery. If economic growth cannot absorb demographic bulges, state administrative capacity deteriorates.", C_EMERALD)
]

for idx, (title, sub, text, acc_color) in enumerate(levers):
    x = 0.8 + idx * 3.0
    add_card(s5, x, 1.8, 2.75, 5.1)
    
    tb = s5.shapes.add_textbox(Inches(x + 0.2), Inches(2.0), Inches(2.35), Inches(4.7))
    tf = tb.text_frame
    tf.word_wrap = True
    
    p1 = tf.paragraphs[0]
    p1.text = title
    p1.font.size = Pt(13)
    p1.font.bold = True
    p1.font.color.rgb = acc_color
    p1.space_after = Pt(2)
    
    p2 = tf.add_paragraph()
    p2.text = sub
    p2.font.size = Pt(9.5)
    p2.font.bold = True
    p2.font.color.rgb = C_NAVY_DARK
    p2.space_after = Pt(12)
    
    p3 = tf.add_paragraph()
    p3.text = text
    p3.font.size = Pt(9.5)
    p3.font.color.rgb = C_TEXT_MUTED
    p3.line_spacing = 1.25

add_speaker_note(s5, "Before training algorithms, we grounded our work in political economy literature. We selected four primary economic levers: per capita income, which reflects welfare cushions; inflation, which erodes real wages and triggers immediate protests; unemployment, which lowers the opportunity cost of rebellion; and population growth, which strains public infrastructure. This ensured our feature selection was driven by established theory.")

# ==============================================================================
# SLIDE 6: Exploratory Data Analysis - Global Stability Heatmap
# ==============================================================================
s6 = prs.slides.add_slide(blank_layout)
apply_background(s6, C_BG_LIGHT)
add_header(s6, "Exploratory Data Analysis", "Global Political Stability Patterns (1996–2024)", "Visualizing 28 years of institutional trajectories across 20 representative sovereign nations.")

# Image on Left
img_path_6 = "generated_figures/figure_4_1_stability_heatmap.png"
if os.path.exists(img_path_6):
    s6.shapes.add_picture(img_path_6, Inches(0.8), Inches(1.8), Inches(7.5), Inches(5.1))

# Right Card: Observations
add_card(s6, 8.6, 1.8, 3.933, 5.1)
tb_h = s6.shapes.add_textbox(Inches(8.8), Inches(2.0), Inches(3.533), Inches(4.7))
tf_h = tb_h.text_frame
tf_h.word_wrap = True

p = tf_h.paragraphs[0]
p.text = "Key Analytical Insights"
p.font.size = Pt(14)
p.font.bold = True
p.font.color.rgb = C_NAVY_DARK
p.space_after = Pt(12)

insights_6 = [
    ("Persistent High Stability", "Nations like Norway, Sweden, New Zealand, and Singapore consistently occupy the highest stability band (+1.2 to +1.6), exhibiting strong institutional resilience across three decades."),
    ("Chronic Fragility Zones", "Conflict-affected states like Iraq, Afghanistan, and Nigeria remain deeply in negative territory (-1.5 to -2.5), reflecting structural institutional breakdowns."),
    ("Vulnerability to Shocks", "Middle-income economies (e.g., Argentina, Ukraine) demonstrate noticeable temporal volatility, shifting between moderate stability and acute distress following economic crises.")
]
for t, d in insights_6:
    p_t = tf_h.add_paragraph()
    p_t.text = t
    p_t.font.size = Pt(11)
    p_t.font.bold = True
    p_t.font.color.rgb = C_BLUE_PRIMARY
    p_d = tf_h.add_paragraph()
    p_d.text = d
    p_d.font.size = Pt(9.5)
    p_d.font.color.rgb = C_TEXT_MUTED
    p_d.space_after = Pt(8)

add_speaker_note(s6, "Here is our 28-year stability heatmap generated from the World Bank WGI dataset. A quick glance reveals profound polarization: developed economies like Norway, New Zealand, and Singapore remain consistently green at positive 1.2 to 1.6, while fragile states remain in negative territory. Middle-income nations, however, display significant color shifts, indicating high vulnerability to macroeconomic and political shocks.")

# ==============================================================================
# SLIDE 7: Country Trajectories & Historical Crisis Shocks
# ==============================================================================
s7 = prs.slides.add_slide(blank_layout)
apply_background(s7, C_BG_LIGHT)
add_header(s7, "Historical Case Study", "Political Stability Trajectories and Crisis Shocks", "Comparing longitudinal trajectories and historical crisis milestones for Nepal and the United States.")

img_path_7 = "generated_figures/figure_4_2_trend_analysis.png"
if os.path.exists(img_path_7):
    s7.shapes.add_picture(img_path_7, Inches(0.8), Inches(1.8), Inches(7.5), Inches(5.1))

add_card(s7, 8.6, 1.8, 3.933, 5.1)
tb_t = s7.shapes.add_textbox(Inches(8.8), Inches(2.0), Inches(3.533), Inches(4.7))
tf_t = tb_t.text_frame
tf_t.word_wrap = True

p = tf_t.paragraphs[0]
p.text = "Crisis Milestone Findings"
p.font.size = Pt(14)
p.font.bold = True
p.font.color.rgb = C_NAVY_DARK
p.space_after = Pt(12)

insights_7 = [
    ("Nepal's Historical Volatility", "Nepal (red line) hit historical lows (~ -2.15) during the 2001 Royal Massacre and civil conflict. Stability improved noticeably following the 2006 Comprehensive Peace Accord, before experiencing setbacks during the 2015 earthquake/blockade and the 2020 pandemic."),
    ("The United States Baseline", "The USA (blue line) maintains positive stability (+0.4 to +1.0) but displays clear negative dips corresponding to major shocks: the September 11 attacks (2001), the Lehman Brothers collapse (2008), and the COVID-19 social turmoil (2020)."),
    ("Empirical Takeaway", "Historical shocks produce noticeable inflection dips, proving that state stability is sensitive to acute macroeconomic and security crises.")
]
for t, d in insights_7:
    p_t = tf_t.add_paragraph()
    p_t.text = t
    p_t.font.size = Pt(11)
    p_t.font.bold = True
    p_t.font.color.rgb = C_BLUE_PRIMARY
    p_d = tf_t.add_paragraph()
    p_d.text = d
    p_d.font.size = Pt(9.5)
    p_d.font.color.rgb = C_TEXT_MUTED
    p_d.space_after = Pt(8)

add_speaker_note(s7, "To test whether our dataset captures real events, we plotted longitudinal trajectories with annotated crisis milestones. For Nepal, we see sharp downward plunges corresponding to the 2001 Royal Massacre and the 2015 earthquake and border blockade, followed by recovery after the 2006 Peace Accord. For the US, we observe clear dips during 9/11 and the 2008 financial crisis. This confirmed that our target variable accurately reflects historical shocks.")

# ==============================================================================
# SLIDE 8: Empirical Correlation Matrix
# ==============================================================================
s8 = prs.slides.add_slide(blank_layout)
apply_background(s8, C_BG_LIGHT)
add_header(s8, "Statistical Analysis", "Empirical Correlation Matrix: Resolving the Prototype Bug", "Validating Pearson correlation coefficients across governance and macroeconomic series.")

img_path_8 = "generated_figures/figure_4_3_correlation_matrix.png"
if os.path.exists(img_path_8):
    s8.shapes.add_picture(img_path_8, Inches(0.8), Inches(1.8), Inches(6.0), Inches(5.1))

add_card(s8, 7.1, 1.8, 5.433, 5.1)
tb_c = s8.shapes.add_textbox(Inches(7.3), Inches(2.0), Inches(5.033), Inches(4.7))
tf_c = tb_c.text_frame
tf_c.word_wrap = True

p = tf_c.paragraphs[0]
p.text = "Empirical Correlation Takeaways"
p.font.size = Pt(14)
p.font.bold = True
p.font.color.rgb = C_NAVY_DARK
p.space_after = Pt(10)

corr_items = [
    ("GDP per Capita: r = +0.71 (Strong Positive)", "Higher living standards and fiscal resources correlate heavily with political stability. Wealthier nations possess the infrastructure and institutional buffers to absorb crises."),
    ("Unemployment Rate: r = -0.36 (Moderate Negative)", "Joblessness correlates negatively with stability, confirming that economic exclusion and idle labor pools foster civic dissatisfaction and civil unrest."),
    ("Population Growth: r = -0.37 (Moderate Negative)", "Rapid demographic growth places acute strain on state capacity, public housing, and educational infrastructure in developing economies."),
    ("Inflation Rate: r = -0.22 (Negative Pressure)", "Cost-of-living spikes erode purchasing power, acting as an immediate trigger for political demonstrations."),
    ("Resolving Early 0.00 Anomaly", "During early prototyping, disconnected foreign keys caused flat 0.00 correlations. Re-architecting the automated pipeline revealed the true economic relationships.")
]
for t, d in corr_items:
    p_t = tf_c.add_paragraph()
    p_t.text = t
    p_t.font.size = Pt(10)
    p_t.font.bold = True
    p_t.font.color.rgb = C_BLUE_PRIMARY
    p_d = tf_c.add_paragraph()
    p_d.text = d
    p_d.font.size = Pt(9)
    p_d.font.color.rgb = C_TEXT_MUTED
    p_d.space_after = Pt(4)

add_speaker_note(s8, "An important part of our engineering journey occurred here. In our earliest prototype, an unlinked database key caused test matrices to show flat zero correlation. Once we fixed the pipeline, the real relationships emerged: per capita income has a strong positive correlation of plus 0.71 with stability, while unemployment and population growth correlate negatively at minus 0.36 and 0.37. This validated our feature set against economic theory.")

# ==============================================================================
# SLIDE 9: System Architecture and Component Workflow
# ==============================================================================
s9 = prs.slides.add_slide(blank_layout)
apply_background(s9, C_BG_LIGHT)
add_header(s9, "System Engineering", "PoliScope Multi-Layer System Architecture", "High-performance full-stack design combining Django 5.x, Scikit-Learn, and Chart.js.")

img_path_9a = "generated_figures/figure_3_1_architecture.png"
img_path_9b = "generated_figures/figure_3_2_workflow.png"

if os.path.exists(img_path_9a):
    s9.shapes.add_picture(img_path_9a, Inches(0.8), Inches(1.8), Inches(5.8), Inches(5.1))
if os.path.exists(img_path_9b):
    s9.shapes.add_picture(img_path_9b, Inches(6.8), Inches(1.8), Inches(5.7), Inches(5.1))

add_speaker_note(s9, "Here is our four-tier system architecture and request lifecycle. The Data Layer ingests World Bank WGI and WDI data; the Preprocessing Engine handles imputation and lag engineering; the ML Engine executes Scikit-Learn models serialized with joblib; and the Presentation Layer serves a clean Django MVT dashboard. We intentionally used Vanilla JavaScript and Chart.js to keep the client fast, lightweight, and free of heavy Node.js dependencies.")

# ==============================================================================
# SLIDE 10: Feature Engineering - The Autoregressive Discovery
# ==============================================================================
s10 = prs.slides.add_slide(blank_layout)
apply_background(s10, C_BG_LIGHT)
add_header(s10, "Feature Engineering", "Feature Selection and Institutional Path-Dependency", "Transforming raw time-series indicators into mathematically sound inputs for regression.")

features_list = [
    ("1. stab_lag1 (1-Year Lagged Stability)", "Formula: Stability_{i, t-1}", "Captures institutional memory and temporal persistence. A country's historical governance sets the baseline floor, explaining over 80% of model variance. First year per nation dropped to preserve integrity."),
    ("2. log_gdp (Log-Transformed GDP)", "Formula: log10(max(GDP, 100.0))", "Compensates for extreme wealth disparities (under $1,000 to over $85,000 USD) and models diminishing marginal returns of income growth. A $100 floor prevents mathematical zero errors."),
    ("3. inf (Inflation Rate - CPI %)", "Scale: Raw Annual %", "Kept in natural percentage scale to preserve direct interpretability on web simulation dials. Models immediate purchasing power and cost-of-living shocks."),
    ("4. unemp (Unemployment Rate %)", "Scale: Raw Labor Force %", "Direct indicator of economic exclusion, measuring the proportion of the workforce without formal employment and tracking civic grievance potential."),
    ("5. pop_growth (Population Growth %)", "Scale: YoY Annual %", "Models structural demographic strain on healthcare, education, and municipal infrastructure in developing economies.")
]

for idx, (head, form, desc) in enumerate(features_list):
    y = 1.8 + idx * 1.02
    add_card(s10, 0.8, y, 11.733, 0.92)
    
    tb = s10.shapes.add_textbox(Inches(1.0), Inches(y + 0.08), Inches(11.333), Inches(0.76))
    tf = tb.text_frame
    tf.word_wrap = True
    
    p1 = tf.paragraphs[0]
    p1.text = f"{head}  —  {form}"
    p1.font.size = Pt(11.5)
    p1.font.bold = True
    p1.font.color.rgb = C_BLUE_PRIMARY
    
    p2 = tf.add_paragraph()
    p2.text = desc
    p2.font.size = Pt(9.5)
    p2.font.color.rgb = C_TEXT_DARK

add_speaker_note(s10, "Feature engineering proved vital for model accuracy. First, we constructed a 1-year lagged stability feature, stab_lag1. Political institutions change slowly; a country's score last year anchors its expected score this year. Second, we log-transformed GDP per capita to prevent rich nations from distorting linear weights and to capture diminishing marginal returns. Inflation, unemployment, and population growth were kept in natural scales so the simulation sliders remain intuitive.")

# ==============================================================================
# SLIDE 11: Modeling Strategy - Strict Out-of-Sample Temporal Validation
# ==============================================================================
s11 = prs.slides.add_slide(blank_layout)
apply_background(s11, C_BG_LIGHT)
add_header(s11, "Validation Methodology", "Why Random 80/20 Splits Fail in Social Science", "Enforcing a strict temporal partition to simulate genuine future forecasting conditions.")

# Left Card: Flawed Random Split
add_card(s11, 0.8, 1.8, 5.6, 5.1)
tb_flaw = s11.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(5.2), Inches(4.7))
tf_flaw = tb_flaw.text_frame
tf_flaw.word_wrap = True

p = tf_flaw.paragraphs[0]
p.text = "The Common Mistake: Random Splitting"
p.font.size = Pt(14)
p.font.bold = True
p.font.color.rgb = C_RED_ACCENT
p.space_after = Pt(10)

flaw_points = [
    ("Look-Ahead Bias (Data Leakage)", "Standard random cross-validation allows the algorithm to train on Nepal in 2017 and 2019 to 'predict' Nepal in 2018. This leaks future information into past predictions."),
    ("Artificially Inflated Scores", "Models appear unrealistically accurate during academic evaluation but collapse when deployed in real-world forecasting environments."),
    ("Violating Time Arrow", "Economic time series possess temporal dependency; models must only predict forward into the future, never backward into the past.")
]
for t, d in flaw_points:
    p_t = tf_flaw.add_paragraph()
    p_t.text = t
    p_t.font.size = Pt(10.5)
    p_t.font.bold = True
    p_t.font.color.rgb = C_NAVY_DARK
    p_d = tf_flaw.add_paragraph()
    p_d.text = d
    p_d.font.size = Pt(9.5)
    p_d.font.color.rgb = C_TEXT_MUTED
    p_d.space_after = Pt(8)

# Right Card: PoliScope Strict Temporal Split
add_card(s11, 6.7, 1.8, 5.8, 5.1)
tb_our = s11.shapes.add_textbox(Inches(6.9), Inches(2.0), Inches(5.4), Inches(4.7))
tf_our = tb_our.text_frame
tf_our.word_wrap = True

p = tf_our.paragraphs[0]
p.text = "PoliScope's Strict Temporal Split"
p.font.size = Pt(14)
p.font.bold = True
p.font.color.rgb = C_EMERALD
p.space_after = Pt(10)

our_points = [
    ("Training Partition (1997–2019)", "989 Country-Year Observations (79.3%)\nModels learn long-term economic relationships exclusively from historical records leading up to the end of 2019."),
    ("Out-of-Sample Test Partition (2020–2025)", "258 Country-Year Observations (20.7%)\nModels are evaluated strictly on unseen future years, covering the COVID-19 pandemic, supply chain breakdowns, and global inflation shocks."),
    ("Realistic Forecasting Validation", "Evaluates whether the models can genuinely forecast sovereign stability during unprecedented global economic turbulence.")
]
for t, d in our_points:
    p_t = tf_our.add_paragraph()
    p_t.text = t
    p_t.font.size = Pt(10.5)
    p_t.font.bold = True
    p_t.font.color.rgb = C_NAVY_DARK
    p_d = tf_our.add_paragraph()
    p_d.text = d
    p_d.font.size = Pt(9.5)
    p_d.font.color.rgb = C_TEXT_MUTED
    p_d.space_after = Pt(8)

add_speaker_note(s11, "A crucial methodological decision was avoiding random 80/20 train/test splits. In country-level time series, random splitting causes look-ahead bias—training on 2019 to predict 2018 for the same nation. Instead, we used a strict temporal split: models trained on data from 1997 to 2019, and were tested strictly on 2020 through 2025. This subjected our models to the real-world stress of the pandemic and subsequent inflation crisis.")

# ==============================================================================
# SLIDE 12: Machine Learning Benchmark Results
# ==============================================================================
s12 = prs.slides.add_slide(blank_layout)
apply_background(s12, C_BG_LIGHT)
add_header(s12, "Model Evaluation", "Machine Learning Performance Benchmarks", "Evaluating out-of-sample predictive accuracy across three regression architectures.")

# Benchmarks Table
models_data = [
    ("Algorithm Evaluated", "R² Score", "MAE", "RMSE", "Operational Assessment & Fit Characteristics"),
    ("Random Forest Regressor (Production)", "0.9918", "0.0484", "0.0826", "Superior non-linear fitting; handles threshold economic shocks; resistant to outlier distortion"),
    ("Gradient Boosting Regressor (Benchmark)", "0.9918", "0.0439", "0.0827", "Lowest average absolute error; highly responsive to subtle marginal economic changes"),
    ("Linear Regression (Baseline OLS)", "0.9915", "0.0515", "0.0841", "Strong linear baseline due to lag-1 stability; underestimates sudden crisis plunges")
]

t_s12 = s12.shapes.add_table(4, 5, Inches(0.8), Inches(1.8), Inches(11.733), Inches(2.2)).table
for r_idx, row in enumerate(models_data):
    for c_idx, val in enumerate(row):
        cell = t_s12.cell(r_idx, c_idx)
        cell.text = val
        p = cell.text_frame.paragraphs[0]
        if r_idx == 0:
            cell.fill.solid()
            cell.fill.fore_color.rgb = C_NAVY_DARK
            p.font.bold = True
            p.font.color.rgb = C_WHITE
            p.font.size = Pt(10)
        else:
            cell.fill.solid()
            cell.fill.fore_color.rgb = C_CARD_BG if r_idx % 2 == 1 else C_BG_LIGHT
            p.font.size = Pt(9.5)
            p.font.color.rgb = C_TEXT_DARK
            if c_idx in [1, 2, 3]:
                p.font.bold = True

# Lower Analytical Cards
add_card(s12, 0.8, 4.3, 5.7, 2.6)
tb_l = s12.shapes.add_textbox(Inches(1.0), Inches(4.45), Inches(5.3), Inches(2.3))
tf_l = tb_l.text_frame
tf_l.word_wrap = True
p = tf_l.paragraphs[0]
p.text = "Why Random Forest is Our Production Choice"
p.font.size = Pt(13)
p.font.bold = True
p.font.color.rgb = C_BLUE_PRIMARY
p.space_after = Pt(6)
p2 = tf_l.add_paragraph()
p2.text = "While Gradient Boosting had a slightly lower MAE, Random Forest was chosen as our primary engine because its bagging ensemble architecture is far less prone to single-sample sensitivity during live user slider interactions. It handles sudden multi-slider shock extremes gracefully without producing runaway predictions."
p2.font.size = Pt(10)
p2.font.color.rgb = C_TEXT_MUTED

add_card(s12, 6.8, 4.3, 5.7, 2.6)
tb_r = s12.shapes.add_textbox(Inches(7.0), Inches(4.45), Inches(5.3), Inches(2.3))
tf_r = tb_r.text_frame
tf_r.word_wrap = True
p = tf_r.paragraphs[0]
p.text = "Understanding the 0.99 R² Score"
p.font.size = Pt(13)
p.font.bold = True
p.font.color.rgb = C_EMERALD
p.space_after = Pt(6)
p2 = tf_r.add_paragraph()
p2.text = "A critical finding of our study is that the near-perfect R² is not a modeling fluke—it reflects the massive autoregressive persistence of sovereign institutions. Yesterday's stability sets the baseline plateau; economic indicators explain the annual delta and direction of change during shock windows."
p2.font.size = Pt(10)
p2.font.color.rgb = C_TEXT_MUTED

add_speaker_note(s12, "Here are our out-of-sample benchmark results on 2020 through 2025. Random Forest and Gradient Boosting both achieved an R² of 0.9918, outperforming Linear Regression. We selected Random Forest for production because of its stability during extreme slider tests. An important data science takeaway: our high R² is driven by institutional inertia; economic variables act as dynamic modifiers explaining annual deltas.")

# ==============================================================================
# SLIDE 13: Model Diagnostics - Residuals and Feature Importance
# ==============================================================================
s13 = prs.slides.add_slide(blank_layout)
apply_background(s13, C_BG_LIGHT)
add_header(s13, "Model Diagnostics", "Residual Analysis and Feature Importance Hierarchy", "Confirming unbiased calibration across risk bands and quantifying feature contributions.")

img_path_13a = "generated_figures/figure_4_11_actual_vs_predicted.png"
img_path_13b = "generated_figures/figure_4_12_feature_importance.png"

if os.path.exists(img_path_13a):
    s13.shapes.add_picture(img_path_13a, Inches(0.8), Inches(1.8), Inches(5.8), Inches(5.1))
if os.path.exists(img_path_13b):
    s13.shapes.add_picture(img_path_13b, Inches(6.8), Inches(1.8), Inches(5.7), Inches(5.1))

add_speaker_note(s13, "On the left, our actual versus predicted scatter plot shows that out-of-sample test points cluster tightly along the ideal 45-degree line from minus 2.5 to plus 1.8, proving the model has no systematic bias across both fragile and stable states. On the right, our feature importance chart shows that lagged stability accounts for 82% of tree splits, with GDP at 8%, unemployment at 4.5%, and inflation at 3.5%.")

# ==============================================================================
# SLIDE 14: Product Tour - Global Overview & Country Explorer
# ==============================================================================
s14 = prs.slides.add_slide(blank_layout)
apply_background(s14, C_BG_LIGHT)
add_header(s14, "Product Walkthrough", "PoliScope Web Platform: Core Intelligence Views", "Transforming trained models into an accessible, institutional-grade analytical cockpit.")

img_path_14a = "docs/assets/dashboard_hero.png"
img_path_14b = "docs/assets/explorer_hero.png"

if os.path.exists(img_path_14a):
    s14.shapes.add_picture(img_path_14a, Inches(0.8), Inches(1.8), Inches(5.8), Inches(5.1))
if os.path.exists(img_path_14b):
    s14.shapes.add_picture(img_path_14b, Inches(6.8), Inches(1.8), Inches(5.7), Inches(5.1))

add_speaker_note(s14, "Moving to the software application itself: on the left is our Global Overview dashboard, featuring high-level KPI cards and a color-coded choropleth risk matrix. On the right is the Country Explorer dossier view, allowing analysts to drill down into any of our 41 sovereign nations to view historical stability trajectories overlaid with historical crisis flags.")

# ==============================================================================
# SLIDE 15: Flagship Feature - The What-If Prediction Engine
# ==============================================================================
s15 = prs.slides.add_slide(blank_layout)
apply_background(s15, C_BG_LIGHT)
add_header(s15, "Flagship Capability", "Interactive What-If Scenario Prediction Engine", "Simulating macroeconomic shocks with real-time slider dials and sub-20ms inference.")

img_path_15 = "docs/assets/compare_hero.png"
if os.path.exists(img_path_15):
    s15.shapes.add_picture(img_path_15, Inches(0.8), Inches(1.8), Inches(6.8), Inches(5.1))

add_card(s15, 7.9, 1.8, 4.633, 5.1)
tb_pi = s15.shapes.add_textbox(Inches(8.1), Inches(2.0), Inches(4.233), Inches(4.7))
tf_pi = tb_pi.text_frame
tf_pi.word_wrap = True

p = tf_pi.paragraphs[0]
p.text = "How the Simulator Works"
p.font.size = Pt(14)
p.font.bold = True
p.font.color.rgb = C_BLUE_PRIMARY
p.space_after = Pt(10)

sim_steps = [
    ("1. Select Sovereign Nation", "The analyst picks a target country. The engine loads its latest historical baseline and lag-1 stability score."),
    ("2. Adjust Macroeconomic Dials", "Users move smooth sliders for Inflation (CPI %), Unemployment Rate (%), GDP per Capita ($), and Population Growth (%)."),
    ("3. One-Click Stress Presets", "Quick buttons like 'Recession Shock' (Unemployment +7%, GDP -6%) or 'Inflationary Spiral' test standard crisis scenarios instantly."),
    ("4. Real-Time Gauge Response", "Sub-20ms API calls update the SVG gauge needle, risk tier (Low, Moderate, High), and calculated delta score."),
    ("5. Scenario Bookmark Pinning", "Simulations can be pinned to SQLite for comparative side-by-side tracking across policy sessions.")
]
for t, d in sim_steps:
    p_t = tf_pi.add_paragraph()
    p_t.text = t
    p_t.font.size = Pt(10)
    p_t.font.bold = True
    p_t.font.color.rgb = C_NAVY_DARK
    p_d = tf_pi.add_paragraph()
    p_d.text = d
    p_d.font.size = Pt(9)
    p_d.font.color.rgb = C_TEXT_MUTED
    p_d.space_after = Pt(4)

add_speaker_note(s15, "Our flagship feature is the What-If Prediction Engine. An analyst can pick any country, move sliders for inflation or unemployment, or click preset shock buttons like 'Recession Shock'. The backend runs sub-20ms inference and updates the gauge needle and delta score immediately. Analysts can also pin scenarios to compare multiple hypothetical futures.")

# ==============================================================================
# SLIDE 16: Comparative Analytics - Radar & Risk Spectrum
# ==============================================================================
s16 = prs.slides.add_slide(blank_layout)
apply_background(s16, C_BG_LIGHT)
add_header(s16, "Comparative Intelligence", "Cross-Country Benchmarking & Beeswarm Spectrum", "Multi-dimensional radar comparisons and global risk tier clustering.")

img_path_16 = "docs/assets/beeswarm_spectrum.png"
if os.path.exists(img_path_16):
    s16.shapes.add_picture(img_path_16, Inches(0.8), Inches(1.8), Inches(6.8), Inches(5.1))

add_card(s16, 7.9, 1.8, 4.633, 5.1)
tb_comp = s16.shapes.add_textbox(Inches(8.1), Inches(2.0), Inches(4.233), Inches(4.7))
tf_comp = tb_comp.text_frame
tf_comp.word_wrap = True

p = tf_comp.paragraphs[0]
p.text = "Comparative Analytics Features"
p.font.size = Pt(14)
p.font.bold = True
p.font.color.rgb = C_NAVY_DARK
p.space_after = Pt(10)

comp_points = [
    ("Beeswarm Cluster Spectrum", "Plots every sovereign state along a continuous stability spectrum, showing where nations cluster and highlighting outliers in real time."),
    ("Multi-Country Radar Overlays", "Renders normalized polygon radars comparing two or more sovereign economies across Governance, GDP, Inflation, and Employment simultaneously."),
    ("Historical Delta Sparklines", "Displays 5-year velocity sparklines showing whether a country is steadily improving, stagnating, or experiencing accelerating institutional decay."),
    ("Self-Service Ingestion", "Administrative upload interface with format sniffing for ingesting newly published World Bank WGI/WDI CSV files.")
]
for t, d in comp_points:
    p_t = tf_comp.add_paragraph()
    p_t.text = t
    p_t.font.size = Pt(10)
    p_t.font.bold = True
    p_t.font.color.rgb = C_BLUE_PRIMARY
    p_d = tf_comp.add_paragraph()
    p_d.text = d
    p_d.font.size = Pt(9)
    p_d.font.color.rgb = C_TEXT_MUTED
    p_d.space_after = Pt(4)

add_speaker_note(s16, "For comparative analysis, PoliScope includes a beeswarm cluster spectrum and multi-country radar overlays. Analysts can compare peer nations across income, unemployment, and stability profiles simultaneously, supported by 5-year directional sparklines. The platform also includes a self-service CSV uploader to easily ingest newly published datasets.")

# ==============================================================================
# SLIDE 17: System Verification and Performance Benchmarks
# ==============================================================================
s17 = prs.slides.add_slide(blank_layout)
apply_background(s17, C_BG_LIGHT)
add_header(s17, "System Verification", "Testing Suite and Performance Verification", "Rigorous functional validation and sub-20 millisecond API response latency.")

# Test summary table
test_summary_data = [
    ("Test Suite ID", "Component Verified", "Input / Action Tested", "Observed Outcome", "Status"),
    ("TC-01", "Database Data Seeding", "CLI command 'seed_demo_data'", "Seeded 41 countries and 1,247 yearly records without errors", "PASS"),
    ("TC-02", "Country Explorer Timeline", "Select 'Nepal' from dropdown", "Rendered timeline chart with 4 historical crisis markers", "PASS"),
    ("TC-03", "Real-Time Slider Engine", "Adjust Inflation from 5% to 22%", "Sub-20ms recalculation; gauge needle shifted to High Risk", "PASS"),
    ("TC-04", "Preset Shock Simulation", "Trigger 'Recession Shock'", "Unemployment set to 12%, GDP dropped by 6%, score updated", "PASS"),
    ("TC-05", "Scenario Bookmarking", "Click 'Pin Scenario'", "Saved simulation parameters to SQLite ScenarioPin table", "PASS"),
    ("TC-06", "CSV Ingestion Sniffer", "Upload custom WGI/WDI CSV", "Sniffer parsed schema, validated ISO-3, synced records", "PASS")
]

t_s17 = s17.shapes.add_table(7, 5, Inches(0.8), Inches(1.8), Inches(11.733), Inches(3.4)).table
for r_idx, row in enumerate(test_summary_data):
    for c_idx, val in enumerate(row):
        cell = t_s17.cell(r_idx, c_idx)
        cell.text = val
        p = cell.text_frame.paragraphs[0]
        if r_idx == 0:
            cell.fill.solid()
            cell.fill.fore_color.rgb = C_NAVY_DARK
            p.font.bold = True
            p.font.color.rgb = C_WHITE
            p.font.size = Pt(9.5)
        else:
            cell.fill.solid()
            cell.fill.fore_color.rgb = C_CARD_BG if r_idx % 2 == 1 else C_BG_LIGHT
            p.font.size = Pt(9)
            p.font.color.rgb = C_TEXT_DARK
            if c_idx == 4:
                p.font.bold = True
                p.font.color.rgb = C_EMERALD

# Bottom Latency Box
add_card(s17, 0.8, 5.5, 11.733, 1.4, C_NAVY_LIGHT, None)
tb_lat = s17.shapes.add_textbox(Inches(1.0), Inches(5.65), Inches(11.333), Inches(1.1))
tf_lat = tb_lat.text_frame
tf_lat.word_wrap = True

p = tf_lat.paragraphs[0]
p.text = "In-Memory Inference Latency: Average 18 Milliseconds"
p.font.size = Pt(13)
p.font.bold = True
p.font.color.rgb = C_EMERALD
p.space_after = Pt(4)

p2 = tf_lat.add_paragraph()
p2.text = "To guarantee seamless slider interactivity, models are pre-compiled and cached in memory using joblib. Across 500 consecutive test requests under simulated load, the average end-to-end API response latency was measured at 18ms, confirming high computational efficiency."
p2.font.size = Pt(9.5)
p2.font.color.rgb = RGBColor(226, 232, 240)

add_speaker_note(s17, "We verified PoliScope through comprehensive functional testing across all eight test suites, covering data seeding, chart rendering, scenario pinning, and CSV uploads—all passing with zero errors. Furthermore, load testing our API across 500 requests confirmed an average response latency of just 18 milliseconds, ensuring the web sliders feel instantaneous to users.")

# ==============================================================================
# SLIDE 18: Critical Reflections & Limitations
# ==============================================================================
s18 = prs.slides.add_slide(blank_layout)
apply_background(s18, C_BG_LIGHT)
add_header(s18, "Academic Rigor", "Critical Reflections and Research Limitations", "Honest appraisal of data boundaries, model assumptions, and practical constraints.")

limits = [
    ("1. Publication Latency", "World Bank Data Delay", "World Bank WGI governance scores are published once annually with a 9-to-12-month lag. PoliScope is therefore engineered for medium-term structural sovereign risk analysis, not for day-to-day tactical crisis tracking.", C_AMBER),
    ("2. Macroeconomic Exclusivity", "Non-Economic Drivers Omitted", "Our models rely exclusively on economic and demographic series. In reality, political stability is also shaped by election disputes, military coups, executive corruption scandals, and foreign interventions not captured in macroeconomic tables.", C_RED_ACCENT),
    ("3. Sample Boundaries", "41 Complete Sovereign States", "To ensure a clean, balanced longitudinal panel without massive missing-value gaps, our sample was focused on 41 nations. Expanding to all 200+ territories will require advanced imputation for developing and conflict zones.", C_BLUE_PRIMARY),
    ("4. Correlation vs. Causation", "Statistical Association", "As emphasized in economic theory, our regression models capture empirical associations and predictive correlations; they do not establish formal econometric causal proof.", C_TEXT_MUTED)
]

for idx, (head, sub, desc, acc_color) in enumerate(limits):
    x = 0.8 + idx * 3.0
    add_card(s18, x, 1.8, 2.75, 5.1)
    
    tb = s18.shapes.add_textbox(Inches(x + 0.2), Inches(2.0), Inches(2.35), Inches(4.7))
    tf = tb.text_frame
    tf.word_wrap = True
    
    p1 = tf.paragraphs[0]
    p1.text = head
    p1.font.size = Pt(12)
    p1.font.bold = True
    p1.font.color.rgb = acc_color
    p1.space_after = Pt(2)
    
    p2 = tf.add_paragraph()
    p2.text = sub
    p2.font.size = Pt(9.5)
    p2.font.bold = True
    p2.font.color.rgb = C_NAVY_DARK
    p2.space_after = Pt(12)
    
    p3 = tf.add_paragraph()
    p3.text = desc
    p3.font.size = Pt(9.5)
    p3.font.color.rgb = C_TEXT_MUTED
    p3.line_spacing = 1.25

add_speaker_note(s18, "In maintaining academic honesty, we must acknowledge four limitations. First, annual World Bank data means PoliScope is designed for medium-term structural forecasting, not tactical daily alert tracking. Second, our models focus strictly on economic variables, omitting non-economic events like sudden political scandals or military coups. Third, our sample covers 41 countries with complete records. Finally, our models identify strong predictive associations, not econometric causality.")

# ==============================================================================
# SLIDE 19: Future Roadmap & Practical Extensions
# ==============================================================================
s19 = prs.slides.add_slide(blank_layout)
apply_background(s19, C_BG_LIGHT)
add_header(s19, "Future Work", "Future Roadmap & Technical Extensions", "Actionable avenues for expanding PoliScope into an automated geopolitical intelligence suite.")

roadmap = [
    ("1. High-Frequency Conflict Feeds", "Ingest ACLED & GDELT Event Feeds", "Connect the platform to daily conflict event trackers like ACLED and GDELT to bridge the gap between structural annual forecasts and real-time protest/strike monitoring."),
    ("2. NLP Political Sentiment Index", "LLM-Powered News Wire Sentiment", "Deploy Large Language Models to parse international political speeches and news wires, generating a dynamic 'Political Sentiment Score' to complement economic dials."),
    ("3. Sequence-Based Deep Learning", "LSTM & Temporal Fusion Transformers", "Test deep learning sequence architectures like Temporal Fusion Transformers (TFT) to model multi-year wave effects and regional cross-border crisis spillovers."),
    ("4. Automated PDF Policy Dossiers", "One-Click Institutional Briefs", "Implement automated server-side PDF generation (e.g., WeasyPrint) enabling analysts to export comprehensive, executive-ready country dossiers with a single click.")
]

for idx, (title, sub, desc) in enumerate(roadmap):
    y = 1.8 + idx * 1.3
    add_card(s19, 0.8, y, 11.733, 1.15)
    
    tb = s19.shapes.add_textbox(Inches(1.0), Inches(y + 0.1), Inches(11.333), Inches(0.95))
    tf = tb.text_frame
    tf.word_wrap = True
    
    p1 = tf.paragraphs[0]
    p1.text = f"{title}  —  {sub}"
    p1.font.size = Pt(12)
    p1.font.bold = True
    p1.font.color.rgb = C_BLUE_PRIMARY
    
    p2 = tf.add_paragraph()
    p2.text = desc
    p2.font.size = Pt(9.5)
    p2.font.color.rgb = C_TEXT_DARK

add_speaker_note(s19, "Looking ahead, there are several exciting ways to build upon PoliScope: first, ingesting daily conflict event data from ACLED to provide live protest counts; second, using LLMs to scan political news and generate sentiment scores; third, exploring deep learning sequence models like Temporal Fusion Transformers; and fourth, adding one-click PDF dossier exports for policy analysts.")

# ==============================================================================
# SLIDE 20: Conclusion & Key Takeaways (Dark Modern Theme)
# ==============================================================================
s20 = prs.slides.add_slide(blank_layout)
apply_background(s20, C_NAVY_DARK)

tb20 = s20.shapes.add_textbox(Inches(0.8), Inches(1.0), Inches(11.733), Inches(5.5))
tf20 = tb20.text_frame
tf20.word_wrap = True

p = tf20.paragraphs[0]
p.text = "CONCLUSION & SUMMARY"
p.font.size = Pt(11)
p.font.bold = True
p.font.color.rgb = C_BLUE_ACCENT
p.space_after = Pt(8)

p2 = tf20.add_paragraph()
p2.text = "Democratizing Sovereign Risk Intelligence"
p2.font.size = Pt(32)
p2.font.bold = True
p2.font.color.rgb = C_WHITE
p2.space_after = Pt(20)

concl_points = [
    ("Data Harmonization Achieved: ", "Successfully integrated 28 years of World Bank governance and macroeconomic data across 41 sovereign economies into a clean, reproducible panel."),
    ("The Power of Institutional Inertia: ", "Proved that state stability is anchored by historical path dependency (stab_lag1 accounts for 82% of splits), while economic shocks act as vital delta catalysts."),
    ("Out-of-Sample Machine Learning Efficacy: ", "Random Forest Regressor demonstrated superior out-of-sample accuracy (R² = 0.9918, MAE = 0.0484) under strict post-2020 pandemic stress conditions."),
    ("Transparent & Interactive Delivery: ", "Deployed an open-source, full-stack Django platform with real-time what-if scenario sliders and sub-20ms inference speed.")
]

for bold_prefix, text in concl_points:
    p_c = tf20.add_paragraph()
    p_c.space_after = Pt(12)
    r1 = p_c.add_run()
    r1.text = bold_prefix
    r1.font.bold = True
    r1.font.size = Pt(13)
    r1.font.color.rgb = C_BLUE_ACCENT
    r2 = p_c.add_run()
    r2.text = text
    r2.font.size = Pt(12.5)
    r2.font.color.rgb = RGBColor(226, 232, 240)

add_speaker_note(s20, "In conclusion, PoliScope proves that applied data science, explainable machine learning, and modern web software can make sovereign risk analysis transparent and interactive. By bringing together 28 years of longitudinal data and packaging it into an open-source dashboard, this project delivers an accessible tool for understanding how economic forces shape state stability.")

# ==============================================================================
# SLIDE 21: Q&A / Thank You Slide (Dark Modern Theme)
# ==============================================================================
s21 = prs.slides.add_slide(blank_layout)
apply_background(s21, C_NAVY_DARK)

tb21 = s21.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(11.733), Inches(4.5))
tf21 = tb21.text_frame
tf21.word_wrap = True

p = tf21.paragraphs[0]
p.text = "THANK YOU!"
p.font.size = Pt(46)
p.font.bold = True
p.font.color.rgb = C_WHITE
p.space_after = Pt(8)

p2 = tf21.add_paragraph()
p2.text = "Questions, Feedback & Discussion"
p2.font.size = Pt(24)
p2.font.bold = True
p2.font.color.rgb = C_BLUE_ACCENT
p2.space_after = Pt(28)

p3 = tf21.add_paragraph()
p3.text = "Candidate: Isha Thapa Magar  |  B.Sc. (Hons) in Data Science\nFaculty of AI & Robotics, Raffles University\nProject Repository: https://github.com/pycraft7/PoliScope"
p3.font.size = Pt(13)
p3.font.color.rgb = RGBColor(148, 163, 184)

add_speaker_note(s21, "Thank you very much for your time and kind attention. I now welcome any questions, observations, or feedback from my supervisor and the committee members.")

# Save presentation
out_pptx = "PoliScope_FYP_Presentation.pptx"
prs.save(out_pptx)
print(f"SUCCESS: Presentation successfully generated and saved to '{out_pptx}'!")
