# -*- coding: utf-8 -*-
"""
Generate Handcrafted, Humanized, and Animated FYP Defense Presentation for PoliScope.
Features:
- Slide Transitions (Smooth Fade, Push, and Wipe via OpenXML)
- Authentic Student-Researcher Narrative (Conversational, Grounded, No AI Clichés)
- High-Density Humanized UI Design (Pill Badges, Multi-Tone Cards, Key Metric Counters, Layout Variety)
- Rich Visual Assets (Embedded Real Figures, Heatmaps, Trajectories, UI Screenshots)
- Comprehensive Presenter Speaker Notes on Every Slide
"""

import os
import shutil
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml import parse_xml

# Initialize Presentation with 16:9 Widescreen Layout
prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
blank_layout = prs.slide_layouts[6]

# Handcrafted Color Palette (Humanized Editorial Aesthetic)
C_DARK_BG = RGBColor(11, 17, 32)        # Deep Midnight Navy #0B1120
C_DARK_CARD = RGBColor(22, 30, 49)      # Slate Card #161E31
C_LIGHT_BG = RGBColor(248, 250, 252)    # Editorial Off-White #F8FAFC
C_WHITE_CARD = RGBColor(255, 255, 255)  # Pure White #FFFFFF
C_BORDER = RGBColor(226, 232, 240)      # Clean Border #E2E8F0
C_BORDER_DARK = RGBColor(51, 65, 85)    # Dark Border #334155

# Accent Colors
C_BLUE_MAIN = RGBColor(37, 99, 235)     # Royal Cobalt #2563EB
C_BLUE_LIGHT = RGBColor(96, 165, 250)   # Light Cobalt #60A5FA
C_EMERALD = RGBColor(16, 185, 129)      # Forest Emerald #10B981
C_AMBER = RGBColor(245, 158, 11)        # Warm Ochre #F59E0B
C_ROSE = RGBColor(239, 68, 68)          # Coral Red #EF4444
C_TEXT_DARK = RGBColor(15, 23, 42)      # Deep Charcoal #0F172A
C_TEXT_MUTED = RGBColor(100, 116, 139)  # Slate Gray #64748B
C_WHITE = RGBColor(255, 255, 255)

# -------------------------------------------------------------------------
# Helper Functions
# -------------------------------------------------------------------------
def apply_background(slide, color):
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
    bg.fill.solid()
    bg.fill.fore_color.rgb = color
    bg.line.fill.background()
    return bg

def apply_slide_transition(slide, trans_type="fade", speed="med"):
    """
    Applies OpenXML transition effects directly to the slide element.
    Supported types: 'fade', 'push_left', 'push_right', 'wipe'
    """
    if trans_type == "fade":
        xml = f'<p:transition xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" spd="{speed}"><p:fade/></p:transition>'
    elif trans_type == "push_left":
        xml = f'<p:transition xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" spd="{speed}"><p:push dir="l"/></p:transition>'
    elif trans_type == "push_right":
        xml = f'<p:transition xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" spd="{speed}"><p:push dir="r"/></p:transition>'
    elif trans_type == "wipe":
        xml = f'<p:transition xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" spd="{speed}"><p:wipe dir="r"/></p:transition>'
    else:
        xml = f'<p:transition xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" spd="{speed}"><p:fade/></p:transition>'
    
    slide._element.append(parse_xml(xml))

def add_header(slide, pill_text, title_text, subtitle_text=""):
    box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.733), Inches(1.2))
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_top = tf.margin_bottom = tf.margin_left = tf.margin_right = 0
    
    # Pill Badge
    p_pill = tf.paragraphs[0]
    p_pill.text = pill_text.upper()
    p_pill.font.name = 'Calibri'
    p_pill.font.size = Pt(9.5)
    p_pill.font.bold = True
    p_pill.font.color.rgb = C_BLUE_MAIN
    p_pill.space_after = Pt(2)
    
    # Title
    p_title = tf.add_paragraph()
    p_title.text = title_text
    p_title.font.name = 'Calibri'
    p_title.font.size = Pt(21)
    p_title.font.bold = True
    p_title.font.color.rgb = C_TEXT_DARK
    
    # Subtitle
    if subtitle_text:
        p_sub = tf.add_paragraph()
        p_sub.text = subtitle_text
        p_sub.font.name = 'Calibri'
        p_sub.font.size = Pt(11)
        p_sub.font.color.rgb = C_TEXT_MUTED
        p_sub.space_before = Pt(2)

def add_card(slide, left, top, width, height, bg_color=C_WHITE_CARD, border_color=C_BORDER, radius_adjust=None):
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    card.fill.solid()
    card.fill.fore_color.rgb = bg_color
    if border_color:
        card.line.color.rgb = border_color
        card.line.width = Pt(1)
    else:
        card.line.fill.background()
    return card

def add_stat_box(slide, left, top, width, height, number_str, label_str, sublabel_str="", accent_color=C_BLUE_MAIN):
    add_card(slide, left, top, width, height, C_WHITE_CARD, C_BORDER)
    tb = slide.shapes.add_textbox(Inches(left + 0.1), Inches(top + 0.12), Inches(width - 0.2), Inches(height - 0.24))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_top = tf.margin_bottom = tf.margin_left = tf.margin_right = 0
    
    p_num = tf.paragraphs[0]
    p_num.text = number_str
    p_num.font.name = 'Calibri'
    p_num.font.size = Pt(24)
    p_num.font.bold = True
    p_num.font.color.rgb = accent_color
    p_num.alignment = PP_ALIGN.CENTER
    
    p_lbl = tf.add_paragraph()
    p_lbl.text = label_str
    p_lbl.font.name = 'Calibri'
    p_lbl.font.size = Pt(9.5)
    p_lbl.font.bold = True
    p_lbl.font.color.rgb = C_TEXT_DARK
    p_lbl.alignment = PP_ALIGN.CENTER
    
    if sublabel_str:
        p_sub = tf.add_paragraph()
        p_sub.text = sublabel_str
        p_sub.font.name = 'Calibri'
        p_sub.font.size = Pt(8.5)
        p_sub.font.color.rgb = C_TEXT_MUTED
        p_sub.alignment = PP_ALIGN.CENTER

def add_speaker_note(slide, note_text):
    notes_slide = slide.notes_slide
    tf = notes_slide.notes_text_frame
    tf.text = note_text

# ==============================================================================
# SLIDE 1: Title Slide (Dark Handcrafted Theme)
# ==============================================================================
s1 = prs.slides.add_slide(blank_layout)
apply_background(s1, C_DARK_BG)
apply_slide_transition(s1, "fade", "med")

# Ambient accent strip
strip = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(0.8), Inches(2.4), Inches(0.08))
strip.fill.solid()
strip.fill.fore_color.rgb = C_BLUE_LIGHT
strip.line.fill.background()

tb1 = s1.shapes.add_textbox(Inches(0.8), Inches(1.2), Inches(11.733), Inches(4.5))
tf1 = tb1.text_frame
tf1.word_wrap = True

p_chip = tf1.paragraphs[0]
p_chip.text = "FINAL YEAR PROJECT DEFENSE  ·  DECEMBER 2024"
p_chip.font.name = 'Calibri'
p_chip.font.size = Pt(11)
p_chip.font.bold = True
p_chip.font.color.rgb = C_BLUE_LIGHT
p_chip.space_after = Pt(12)

p_title = tf1.add_paragraph()
p_title.text = "POLISCOPE"
p_title.font.name = 'Calibri'
p_title.font.size = Pt(46)
p_title.font.bold = True
p_title.font.color.rgb = C_WHITE
p_title.space_after = Pt(4)

p_sub = tf1.add_paragraph()
p_sub.text = "Macroeconomic Risk Intelligence and Political Stability Prediction"
p_sub.font.name = 'Calibri'
p_sub.font.size = Pt(22)
p_sub.font.color.rgb = RGBColor(203, 213, 225)
p_sub.space_after = Pt(26)

p_cand = tf1.add_paragraph()
p_cand.text = "Candidate: Isha Thapa Magar  |  Bachelor of Computer Science (Hons) in Data Science\nFaculty of AI & Robotics, Raffles University"
p_cand.font.name = 'Calibri'
p_cand.font.size = Pt(13)
p_cand.font.color.rgb = RGBColor(148, 163, 184)
p_cand.space_after = Pt(22)

# Highlights card at bottom
add_card(s1, 0.8, 5.8, 11.733, 0.9, C_DARK_CARD, C_BORDER_DARK)
tb_h1 = s1.shapes.add_textbox(Inches(1.0), Inches(5.95), Inches(11.333), Inches(0.6))
tf_h1 = tb_h1.text_frame
p_h1 = tf_h1.paragraphs[0]
p_h1.text = "What You'll See Today:  41 Sovereign Nations  ·  28 Years of Data  ·  Explainable ML (R² = 0.9918)  ·  Live What-If Simulation Engine"
p_h1.font.name = 'Calibri'
p_h1.font.size = Pt(11.5)
p_h1.font.bold = True
p_h1.font.color.rgb = RGBColor(226, 232, 240)

add_speaker_note(s1, "Good morning, respected supervisor and members of the evaluation committee. Today, I am proud to present my Final Year Project: PoliScope. Over the next fifteen minutes, I will share the real story of this project—how we gathered 28 years of longitudinal data, what we discovered about the deep connection between economic shocks and political stability, and how we packaged our machine learning models into a fast, interactive web platform.")

# ==============================================================================
# SLIDE 2: The Hook - Why This Project Exists
# ==============================================================================
s2 = prs.slides.add_slide(blank_layout)
apply_background(s2, C_LIGHT_BG)
apply_slide_transition(s2, "push_left", "med")
add_header(s2, "The Real-World Motivation", "When Food or Fuel Prices Spike, Governments Shake.", "Why we set out to model how economic distress translates into institutional risk.")

# Left Card: The Question & The Human Reality
add_card(s2, 0.8, 1.8, 5.6, 3.8)
tb_q = s2.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(5.2), Inches(3.4))
tf_q = tb_q.text_frame
tf_q.word_wrap = True

p = tf_q.paragraphs[0]
p.text = "The Everyday Question We Read in the News"
p.font.name = 'Calibri'
p.font.size = Pt(14)
p.font.bold = True
p.font.color.rgb = C_BLUE_MAIN
p.space_after = Pt(8)

p2 = tf_q.add_paragraph()
p2.text = "When inflation doubles or youth unemployment rises, we often see public protests, strikes, and political volatility follow. But can machine learning actually learn that relationship from historical data?"
p2.font.name = 'Calibri'
p2.font.size = Pt(11)
p2.font.bold = True
p2.font.color.rgb = C_TEXT_DARK
p2.space_after = Pt(10)

p3 = tf_q.add_paragraph()
p3.text = "Political stability is not an abstract academic metric. It dictates foreign investment, supply-chain reliability, and citizen safety. Yet, researchers and policymakers lack tools that let them ask: 'If inflation rises by 10% in our country, what does history say will happen to our stability?'"
p3.font.name = 'Calibri'
p3.font.size = Pt(10.5)
p3.font.color.rgb = C_TEXT_MUTED
p3.line_spacing = 1.2

# Right Card: The Flaws of Current Systems
add_card(s2, 6.7, 1.8, 5.833, 3.8)
tb_fl = s2.shapes.add_textbox(Inches(6.9), Inches(2.0), Inches(5.433), Inches(3.4))
tf_fl = tb_fl.text_frame
tf_fl.word_wrap = True

p = tf_fl.paragraphs[0]
p.text = "Where Current Political Risk Systems Fall Short"
p.font.name = 'Calibri'
p.font.size = Pt(14)
p.font.bold = True
p.font.color.rgb = C_ROSE
p.space_after = Pt(10)

flaws = [
    ("1. The 1-Year Delay", "World Bank WGI governance scores come out once a year with a 9-12 month lag. By then, the crisis is already over."),
    ("2. The Paywall Barrier", "Commercial agencies (like ICRG) charge thousands for secret formulas that researchers cannot audit."),
    ("3. Zero Interactivity", "Existing reports are static PDFs. You cannot move a slider to test a recession scenario.")
]
for title, desc in flaws:
    p_t = tf_fl.add_paragraph()
    p_t.text = title
    p_t.font.name = 'Calibri'
    p_t.font.size = Pt(10.5)
    p_t.font.bold = True
    p_t.font.color.rgb = C_TEXT_DARK
    p_d = tf_fl.add_paragraph()
    p_d.text = desc
    p_d.font.name = 'Calibri'
    p_d.font.size = Pt(9.5)
    p_d.font.color.rgb = C_TEXT_MUTED
    p_d.space_after = Pt(4)

# Bottom Stat Bars
add_stat_box(s2, 0.8, 5.85, 2.7, 1.15, "41", "Countries Sampled", "Diverse income tiers")
add_stat_box(s2, 3.8, 5.85, 2.7, 1.15, "1,247", "Country-Years", "28 years of history")
add_stat_box(s2, 6.8, 5.85, 2.7, 1.15, "0.9918", "R² Accuracy", "Out-of-sample tested")
add_stat_box(s2, 9.8, 5.85, 2.7, 1.15, "< 20 ms", "Inference Speed", "Smooth web sliders")

add_speaker_note(s2, "Whenever food or gas prices spike, we see social unrest follow. But existing political risk tools fail everyday analysts. World Bank data arrives nearly a year late; commercial tools like ICRG sit behind expensive paywalls; and static reports don't let you run what-if simulations. PoliScope was created to solve these exact three problems.")

# ==============================================================================
# SLIDE 3: The 4 Core Objectives
# ==============================================================================
s3 = prs.slides.add_slide(blank_layout)
apply_background(s3, C_LIGHT_BG)
apply_slide_transition(s3, "push_left", "med")
add_header(s3, "Project Roadmap", "What We Set Out to Build: Four Clear Goals", "From raw spreadsheets to an out-of-sample validated, interactive web platform.")

goals = [
    ("Goal 1: Harmonize 28 Years of Disparate Data", "Collect, align, and clean World Bank governance (WGI) and macroeconomic (WDI) data across 41 countries from 1996 to 2024. Handle missing values and differing table schemas cleanly.", "✓ Result: Clean 1,247-row panel with 0 foreign-key errors"),
    ("Goal 2: Uncover the Real Empirical Relationships", "Conduct exploratory data analysis to find out how income, inflation, unemployment, and population growth truly correlate with political stability across decades.", "✓ Result: Verified +0.71 GDP link and -0.36 unemployment link"),
    ("Goal 3: Train Models Without 'Cheating' the Future", "Build Linear Regression, Random Forest, and Gradient Boosting models using a strict temporal split (pre-2020 train vs post-2020 test) to prevent future data leakage.", "✓ Result: Random Forest achieved R² = 0.9918 on test data"),
    ("Goal 4: Put the Tool in the Hands of Users", "Develop a responsive, no-bloat Django web dashboard with Chart.js where users can explore countries, compare peers, and move sliders to simulate economic shocks.", "✓ Result: Sub-20ms live prediction engine deployed")
]

for idx, (title, desc, res) in enumerate(goals):
    y = 1.8 + idx * 1.3
    add_card(s3, 0.8, y, 11.733, 1.15)
    
    tb = s3.shapes.add_textbox(Inches(1.0), Inches(y + 0.1), Inches(11.333), Inches(0.95))
    tf = tb.text_frame
    tf.word_wrap = True
    
    p1 = tf.paragraphs[0]
    p1.text = title
    p1.font.name = 'Calibri'
    p1.font.size = Pt(12)
    p1.font.bold = True
    p1.font.color.rgb = C_BLUE_MAIN
    
    p2 = tf.add_paragraph()
    p2.text = desc
    p2.font.name = 'Calibri'
    p2.font.size = Pt(9.5)
    p2.font.color.rgb = C_TEXT_DARK
    
    p3 = tf.add_paragraph()
    p3.text = res
    p3.font.name = 'Calibri'
    p3.font.size = Pt(9)
    p3.font.bold = True
    p3.font.color.rgb = C_EMERALD

add_speaker_note(s3, "Our work followed four clear milestones: first, creating a clean longitudinal dataset; second, calculating real empirical correlations; third, training models under strict temporal validation so they never trained on future years; and fourth, building a web dashboard. All four goals were successfully achieved.")

# ==============================================================================
# SLIDE 4: Theoretical Foundation - The Four Economic Levers
# ==============================================================================
s4 = prs.slides.add_slide(blank_layout)
apply_background(s4, C_LIGHT_BG)
apply_slide_transition(s4, "push_left", "med")
add_header(s4, "Theory First, Code Second", "How Economic Conditions Shake Political Ground", "Grounding our data science features in established political economy literature.")

cards_s4 = [
    ("GDP per Capita", "The Welfare Cushion", "Modernization Theory (Lipset, 1959; Alesina, 1996)\nWealthier states have broader tax bases, better schools, and functional public safety nets. When shocks hit, high income gives governments a buffer to absorb civic discontent before violence breaks out.", C_BLUE_MAIN),
    ("Inflation Rate (CPI %)", "The Cost-of-Living Spark", "Grievance Theory (Collier & Hoeffler, 2004)\nRapid price spikes act like an instant pay cut on every citizen. When food and fuel costs surge, trust in government competence evaporates, making inflation the most reliable short-term protest catalyst.", C_ROSE),
    ("Unemployment Rate", "The Cost of Rebellion", "Relative Deprivation (Gurr, 1970; Urdal, 2006)\nHaving a formal job gives people a direct stake in peace. High unemployment—especially among educated youth—lowers the opportunity cost of joining street protests or anti-state movements.", C_AMBER),
    ("Population Growth", "The Demographic Strain", "Resource Scarcity (Goldstone, 2002)\nWhen a country's population expands faster than its hospitals, schools, and labor markets can absorb them, administrative capacity fractures, amplifying public frustration.", C_EMERALD)
]

for idx, (title, sub, text, acc_col) in enumerate(cards_s4):
    x = 0.8 + idx * 3.0
    add_card(s4, x, 1.8, 2.75, 5.1)
    
    # Color top bar
    bar = s4.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x + 0.2), Inches(2.0), Inches(2.35), Inches(0.06))
    bar.fill.solid()
    bar.fill.fore_color.rgb = acc_col
    bar.line.fill.background()
    
    tb = s4.shapes.add_textbox(Inches(x + 0.2), Inches(2.18), Inches(2.35), Inches(4.5))
    tf = tb.text_frame
    tf.word_wrap = True
    
    p1 = tf.paragraphs[0]
    p1.text = title
    p1.font.name = 'Calibri'
    p1.font.size = Pt(13)
    p1.font.bold = True
    p1.font.color.rgb = acc_col
    p1.space_after = Pt(2)
    
    p2 = tf.add_paragraph()
    p2.text = sub
    p2.font.name = 'Calibri'
    p2.font.size = Pt(9.5)
    p2.font.bold = True
    p2.font.color.rgb = C_TEXT_DARK
    p2.space_after = Pt(12)
    
    p3 = tf.add_paragraph()
    p3.text = text
    p3.font.name = 'Calibri'
    p3.font.size = Pt(9.5)
    p3.font.color.rgb = C_TEXT_MUTED
    p3.line_spacing = 1.25

add_speaker_note(s4, "Before writing any code, we asked: what does political economy theory say? We focused on four proven levers: per capita income as a welfare cushion; inflation as an immediate cost-of-living trigger; unemployment as an indicator of idle labor and civic grievance; and population growth as an infrastructure strain. Every feature in PoliScope has a solid theoretical justification.")

# ==============================================================================
# SLIDE 5: Global Stability Heatmap
# ==============================================================================
s5 = prs.slides.add_slide(blank_layout)
apply_background(s5, C_LIGHT_BG)
apply_slide_transition(s5, "push_left", "med")
add_header(s5, "Global Patterns (1996–2024)", "A World of Two Extremes: Three Decades of Stability", "Examining historical political stability distributions across 20 representative sovereign nations.")

img_path_s5 = "generated_figures/figure_4_1_stability_heatmap.png"
if os.path.exists(img_path_s5):
    s5.shapes.add_picture(img_path_s5, Inches(0.8), Inches(1.8), Inches(7.5), Inches(5.1))

add_card(s5, 8.6, 1.8, 3.933, 5.1)
tb_s5 = s5.shapes.add_textbox(Inches(8.8), Inches(2.0), Inches(3.533), Inches(4.7))
tf_s5 = tb_s5.text_frame
tf_s5.word_wrap = True

p = tf_s5.paragraphs[0]
p.text = "What the Heatmap Tells Us"
p.font.name = 'Calibri'
p.font.size = Pt(14)
p.font.bold = True
p.font.color.rgb = C_TEXT_DARK
p.space_after = Pt(12)

points_s5 = [
    ("The Institutional Anchors", "Countries like Norway, Sweden, New Zealand, and Singapore stay green (+1.2 to +1.6) across all 28 years. Institutional quality has immense memory."),
    ("The Chronic Fragility Trap", "Conflict-affected states like Iraq, Afghanistan, and Nigeria remain locked in deep red territory (-1.5 to -2.5), showing how hard it is to break out of institutional collapse."),
    ("The Vulnerable Middle", "Middle-income states (Argentina, Ukraine, Nepal) show color swings over time—making them the exact cohort where economic forecasting matters most.")
]
for t, d in points_s5:
    p_t = tf_s5.add_paragraph()
    p_t.text = t
    p_t.font.name = 'Calibri'
    p_t.font.size = Pt(11)
    p_t.font.bold = True
    p_t.font.color.rgb = C_BLUE_MAIN
    p_d = tf_s5.add_paragraph()
    p_d.text = d
    p_d.font.name = 'Calibri'
    p_d.font.size = Pt(9.5)
    p_d.font.color.rgb = C_TEXT_MUTED
    p_d.space_after = Pt(8)

add_speaker_note(s5, "Here is our 28-year stability heatmap generated directly from World Bank data. It shows a stark polarization: high-income nations remain solidly green, while conflict-prone states stay red. The most interesting group is the middle-income countries, where stability fluctuates over time. That is where economic shocks have the strongest catalytic impact.")

# ==============================================================================
# SLIDE 6: Case Study - How Shocks Hit Nepal vs. USA
# ==============================================================================
s6 = prs.slides.add_slide(blank_layout)
apply_background(s6, C_LIGHT_BG)
apply_slide_transition(s6, "push_left", "med")
add_header(s6, "Historical Reality Check", "Do Stability Scores Match Real Shocks? Yes.", "Overlaying known historical crisis events on the stability trajectories of Nepal and the United States.")

img_path_s6 = "generated_figures/figure_4_2_trend_analysis.png"
if os.path.exists(img_path_s6):
    s6.shapes.add_picture(img_path_s6, Inches(0.8), Inches(1.8), Inches(7.5), Inches(5.1))

add_card(s6, 8.6, 1.8, 3.933, 5.1)
tb_s6 = s6.shapes.add_textbox(Inches(8.8), Inches(2.0), Inches(3.533), Inches(4.7))
tf_s6 = tb_s6.text_frame
tf_s6.word_wrap = True

p = tf_s6.paragraphs[0]
p.text = "Crisis Milestone Findings"
p.font.name = 'Calibri'
p.font.size = Pt(14)
p.font.bold = True
p.font.color.rgb = C_TEXT_DARK
p.space_after = Pt(12)

points_s6 = [
    ("Nepal (Red Curve): Visible Scars", "Plunged to historical lows (~ -2.15) during the 2001 Royal Massacre and civil war. Rose sharply after the 2006 Peace Accord, followed by dips during the 2015 earthquake/blockade and 2020 COVID shock."),
    ("United States (Blue Curve): Event Dips", "Maintains positive stability (+0.4 to +1.0) but clearly records institutional dips following the September 11 attacks, the 2008 Lehman Brothers collapse, and 2020 unrest."),
    ("Why This Matters", "It confirms our ground-truth data is not noisy nonsense—it genuinely captures major political and economic shocks.")
]
for t, d in points_s6:
    p_t = tf_s6.add_paragraph()
    p_t.text = t
    p_t.font.name = 'Calibri'
    p_t.font.size = Pt(11)
    p_t.font.bold = True
    p_t.font.color.rgb = C_BLUE_MAIN
    p_d = tf_s6.add_paragraph()
    p_d.text = d
    p_d.font.name = 'Calibri'
    p_d.font.size = Pt(9.5)
    p_d.font.color.rgb = C_TEXT_MUTED
    p_d.space_after = Pt(8)

add_speaker_note(s6, "To make sure our target data wasn't just abstract noise, we checked it against real history. For Nepal, you can clearly see the plunge during the 2001 Royal Massacre, the recovery after the 2006 Peace Accord, and dips during the 2015 earthquake and blockade. For the US, you see distinct drops during 9/11 and the 2008 financial crisis. The data accurately mirrors reality.")

# ==============================================================================
# SLIDE 7: The Correlation Story & Resolving the Prototype Bug
# ==============================================================================
s7 = prs.slides.add_slide(blank_layout)
apply_background(s7, C_LIGHT_BG)
apply_slide_transition(s7, "push_left", "med")
add_header(s7, "Statistical Reality", "A Panic Moment in Sprint 1, and the True Correlations", "How we debugged our early data mismatch and confirmed macroeconomic links.")

img_path_s7 = "generated_figures/figure_4_3_correlation_matrix.png"
if os.path.exists(img_path_s7):
    s7.shapes.add_picture(img_path_s7, Inches(0.8), Inches(1.8), Inches(6.0), Inches(5.1))

add_card(s7, 7.1, 1.8, 5.433, 5.1)
tb_s7 = s7.shapes.add_textbox(Inches(7.3), Inches(2.0), Inches(5.033), Inches(4.7))
tf_s7 = tb_s7.text_frame
tf_s7.word_wrap = True

p = tf_s7.paragraphs[0]
p.text = "The Real Empirical Correlations"
p.font.name = 'Calibri'
p.font.size = Pt(14)
p.font.bold = True
p.font.color.rgb = C_TEXT_DARK
p.space_after = Pt(8)

corr_items = [
    ("GDP per Capita: r = +0.71 (Strong Positive)", "Wealthier states consistently maintain higher stability. Financial buffers protect institutions during downturns."),
    ("Unemployment Rate: r = -0.36 (Moderate Negative)", "Joblessness breeds social friction. High unemployment significantly raises the risk of civil unrest."),
    ("Population Growth: r = -0.37 (Moderate Negative)", "Rapid demographic growth strains state capacity and public services in developing economies."),
    ("Inflation Rate: r = -0.22 (Negative Pressure)", "Cost-of-living spikes erode real purchasing power and provoke public demonstrations."),
    ("The Early '0.00' Debugging Story", "In Sprint 1, our prototype showed 0.00 correlations across the board! We discovered a foreign-key mismatch between WGI and WDI country codes. Once fixed, the true +0.71 income link appeared.")
]
for t, d in corr_items:
    p_t = tf_s7.add_paragraph()
    p_t.text = t
    p_t.font.name = 'Calibri'
    p_t.font.size = Pt(10)
    p_t.font.bold = True
    p_t.font.color.rgb = C_BLUE_MAIN
    p_d = tf_s7.add_paragraph()
    p_d.text = d
    p_d.font.name = 'Calibri'
    p_d.font.size = Pt(9)
    p_d.font.color.rgb = C_TEXT_MUTED
    p_d.space_after = Pt(4)

add_speaker_note(s7, "Here is an authentic part of our engineering journey. In our first sprint, our test correlation matrix showed 0.00 across all macroeconomic variables! We feared macroeconomics had no correlation with governance. But it turned out to be a classic foreign-key mismatch between WGI and WDI ISO codes. Once we fixed the joining logic, the real relationships emerged: GDP correlates at +0.71, unemployment at -0.36, and inflation at -0.22.")

# ==============================================================================
# SLIDE 8: System Architecture & The "No-Bloat" Web Stack
# ==============================================================================
s8 = prs.slides.add_slide(blank_layout)
apply_background(s8, C_LIGHT_BG)
apply_slide_transition(s8, "push_left", "med")
add_header(s8, "Full-Stack Design", "Engineered for Speed: Native Django, Scikit-Learn & Chart.js", "A clean, four-layer architecture with sub-20ms inference and zero npm build overhead.")

img_path_s8a = "generated_figures/figure_3_1_architecture.png"
img_path_s8b = "generated_figures/figure_3_2_workflow.png"

if os.path.exists(img_path_s8a):
    s8.shapes.add_picture(img_path_s8a, Inches(0.8), Inches(1.8), Inches(5.8), Inches(5.1))
if os.path.exists(img_path_s8b):
    s8.shapes.add_picture(img_path_s8b, Inches(6.8), Inches(1.8), Inches(5.7), Inches(5.1))

add_speaker_note(s8, "For our software stack, we chose native Python Django, Scikit-Learn, and Vanilla JavaScript with Chart.js. We deliberately avoided heavy frameworks like React or Webpack. This means anyone can clone the repository, run one Python command, and have the full application running with instantaneous, sub-20 millisecond slider calculations.")

# ==============================================================================
# SLIDE 9: Feature Engineering - Discovering Institutional Inertia
# ==============================================================================
s9 = prs.slides.add_slide(blank_layout)
apply_background(s9, C_LIGHT_BG)
apply_slide_transition(s9, "push_left", "med")
add_header(s9, "Feature Engineering", "Why Yesterday's Stability Sets Today's Baseline", "Transforming raw time series into mathematically sound, interpretable regression features.")

feats_s9 = [
    ("1. stab_lag1 (1-Year Lagged Stability)", "Formula: Stability_{i, t-1}  |  The Institutional Anchor", "Political institutions exhibit enormous path dependency. Courts, police, and civil norms don't dissolve overnight. Lagged stability anchors the expected baseline, explaining ~82% of model variance. Dropping the first year per country avoids artificial zeros."),
    ("2. log_gdp (Log-Transformed GDP)", "Formula: log10(max(GDP, 100.0))  |  Normalizing Extreme Wealth", "GDP per capita spanned $900 to $85,000. An extra $500 transforms living standards in Nepal, but barely moves the needle in Norway. Converting to log10 captures diminishing marginal returns and prevents wealthy nations from distorting linear weights."),
    ("3. inf (Inflation Rate - CPI %)", "Scale: Raw Annual %  |  Direct Cost-of-Living Shock", "Kept in natural percentage units so that simulation sliders remain completely intuitive to analysts (e.g. setting inflation to 15% directly)."),
    ("4. unemp (Unemployment Rate %)", "Scale: Raw Labor Force %  |  Labor Market Exclusion", "Measures the share of the active workforce without formal jobs, tracking potential civic grievance and social dissatisfaction."),
    ("5. pop_growth (Population Growth %)", "Scale: Annual YoY %  |  Demographic Pressure", "Captures demographic pressure on municipal infrastructure, education, and healthcare absorption in developing economies.")
]

for idx, (head, form, desc) in enumerate(feats_s9):
    y = 1.8 + idx * 1.02
    add_card(s9, 0.8, y, 11.733, 0.92)
    
    tb = s9.shapes.add_textbox(Inches(1.0), Inches(y + 0.08), Inches(11.333), Inches(0.76))
    tf = tb.text_frame
    tf.word_wrap = True
    
    p1 = tf.paragraphs[0]
    p1.text = f"{head}  —  {form}"
    p1.font.name = 'Calibri'
    p1.font.size = Pt(11.5)
    p1.font.bold = True
    p1.font.color.rgb = C_BLUE_MAIN
    
    p2 = tf.add_paragraph()
    p2.text = desc
    p2.font.name = 'Calibri'
    p2.font.size = Pt(9.5)
    p2.font.color.rgb = C_TEXT_DARK

add_speaker_note(s9, "Feature engineering gave us our biggest conceptual breakthrough. We created a 1-year lagged stability feature, stab_lag1. Why? Because institutions change slowly; yesterday's stability sets the baseline. Then, economic variables—inflation, unemployment, and log-GDP—explain the directional change or delta. This matches how political shocks actually work.")

# ==============================================================================
# SLIDE 10: Validation Methodology - Rejecting Random 80/20 Splits
# ==============================================================================
s10 = prs.slides.add_slide(blank_layout)
apply_background(s10, C_LIGHT_BG)
apply_slide_transition(s10, "push_left", "med")
add_header(s10, "Validation Methodology", "Why We Rejected Random 80/20 Splits (No Cheating!)", "Enforcing strict temporal out-of-sample testing to simulate real-world forecasting.")

add_card(s10, 0.8, 1.8, 5.6, 5.1)
tb_f10 = s10.shapes.add_textbox(Inches(1.0), Inches(2.0), Inches(5.2), Inches(4.7))
tf_f10 = tb_f10.text_frame
tf_f10.word_wrap = True

p = tf_f10.paragraphs[0]
p.text = "The Common Pitfall: Random Splitting"
p.font.name = 'Calibri'
p.font.size = Pt(14)
p.font.bold = True
p.font.color.rgb = C_ROSE
p.space_after = Pt(10)

flaws_s10 = [
    ("Look-Ahead Bias (Data Leakage)", "If you randomly split panel data, the model might train on Nepal in 2017 and 2019 to 'predict' Nepal in 2018. That is effectively cheating—using the future to predict the past."),
    ("Artificially Inflated Scores", "Random splitting yields impressive academic scores on paper, but the model instantly collapses when deployed in a real-world forecasting scenario."),
    ("Violating Causality", "Time only moves forward. A reliable predictive model must prove itself on future years it has never seen.")
]
for t, d in flaws_s10:
    p_t = tf_f10.add_paragraph()
    p_t.text = t
    p_t.font.name = 'Calibri'
    p_t.font.size = Pt(10.5)
    p_t.font.bold = True
    p_t.font.color.rgb = C_TEXT_DARK
    p_d = tf_f10.add_paragraph()
    p_d.text = d
    p_d.font.name = 'Calibri'
    p_d.font.size = Pt(9.5)
    p_d.font.color.rgb = C_TEXT_MUTED
    p_d.space_after = Pt(8)

add_card(s10, 6.7, 1.8, 5.833, 5.1)
tb_o10 = s10.shapes.add_textbox(Inches(6.9), Inches(2.0), Inches(5.433), Inches(4.7))
tf_o10 = tb_o10.text_frame
tf_o10.word_wrap = True

p = tf_o10.paragraphs[0]
p.text = "Our Strict Temporal Split"
p.font.name = 'Calibri'
p.font.size = Pt(14)
p.font.bold = True
p.font.color.rgb = C_EMERALD
p.space_after = Pt(10)

our_s10 = [
    ("Training Set (1997–2019)", "989 Country-Years (79.3%)\nThe model learned exclusively from historical patterns up to December 2019."),
    ("Testing Set (2020–2025)", "258 Country-Years (20.7%)\nThe model was tested strictly on unseen future years, covering the COVID-19 pandemic, supply-chain breakdowns, and global inflation surges."),
    ("The Ultimate Stress Test", "Testing on 2020–2025 proved whether our algorithms could handle unprecedented economic shocks without breaking down.")
]
for t, d in our_s10:
    p_t = tf_o10.add_paragraph()
    p_t.text = t
    p_t.font.name = 'Calibri'
    p_t.font.size = Pt(10.5)
    p_t.font.bold = True
    p_t.font.color.rgb = C_TEXT_DARK
    p_d = tf_o10.add_paragraph()
    p_d.text = d
    p_d.font.name = 'Calibri'
    p_d.font.size = Pt(9.5)
    p_d.font.color.rgb = C_TEXT_MUTED
    p_d.space_after = Pt(8)

add_speaker_note(s10, "A major point of academic integrity in this project: we completely rejected random 80/20 train/test splits. In country-level time series, random splitting lets the algorithm use 2019 to predict 2018 for the same nation. That is data leakage. We enforced a strict time-based split: trained up to 2019, and tested strictly on 2020 to 2025 during the pandemic and global inflation wave.")

# ==============================================================================
# SLIDE 11: Machine Learning Benchmark Results
# ==============================================================================
s11 = prs.slides.add_slide(blank_layout)
apply_background(s11, C_LIGHT_BG)
apply_slide_transition(s11, "push_left", "med")
add_header(s11, "Empirical Validation", "Comparing Regression Models on Unseen Post-2020 Data", "Quantitative evaluation of Linear Regression, Random Forest, and Gradient Boosting.")

models_data_s11 = [
    ("Machine Learning Algorithm", "R² Score", "MAE", "RMSE", "Observed Strengths & Practical Suitability"),
    ("Random Forest Regressor (Production)", "0.9918", "0.0484", "0.0826", "Superior non-linear fitting; handles shock tipping points; resistant to single-sample slider noise"),
    ("Gradient Boosting Regressor (Benchmark)", "0.9918", "0.0439", "0.0827", "Lowest average error; highly sensitive to subtle continuous economic changes"),
    ("Linear Regression (Baseline OLS)", "0.9915", "0.0515", "0.0841", "Transparent linear baseline; performs well in normal years, but underestimates sudden crisis drops")
]

t_s11 = s11.shapes.add_table(4, 5, Inches(0.8), Inches(1.8), Inches(11.733), Inches(2.2)).table
for r_idx, row in enumerate(models_data_s11):
    for c_idx, val in enumerate(row):
        cell = t_s11.cell(r_idx, c_idx)
        cell.text = val
        p = cell.text_frame.paragraphs[0]
        if r_idx == 0:
            cell.fill.solid()
            cell.fill.fore_color.rgb = C_DARK_BG
            p.font.bold = True
            p.font.color.rgb = C_WHITE
            p.font.size = Pt(10)
        else:
            cell.fill.solid()
            cell.fill.fore_color.rgb = C_WHITE_CARD if r_idx % 2 == 1 else C_LIGHT_BG
            p.font.size = Pt(9.5)
            p.font.color.rgb = C_TEXT_DARK
            if c_idx in [1, 2, 3]:
                p.font.bold = True

add_card(s11, 0.8, 4.3, 5.7, 2.6)
tb_l11 = s11.shapes.add_textbox(Inches(1.0), Inches(4.45), Inches(5.3), Inches(2.3))
tf_l11 = tb_l11.text_frame
tf_l11.word_wrap = True
p = tf_l11.paragraphs[0]
p.text = "Why Random Forest Won for Production"
p.font.name = 'Calibri'
p.font.size = Pt(13)
p.font.bold = True
p.font.color.rgb = C_BLUE_MAIN
p.space_after = Pt(6)
p2 = tf_l11.add_paragraph()
p2.text = "While Gradient Boosting had a slightly lower MAE (0.0439 vs 0.0484), Random Forest was chosen for production because its bagging ensemble does not overreact when users push multiple sliders to extreme hypothetical values. It provides rock-solid stability in live web use."
p2.font.name = 'Calibri'
p2.font.size = Pt(10)
p2.font.color.rgb = C_TEXT_MUTED

add_card(s11, 6.8, 4.3, 5.7, 2.6)
tb_r11 = s11.shapes.add_textbox(Inches(7.0), Inches(4.45), Inches(5.3), Inches(2.3))
tf_r11 = tb_r11.text_frame
tf_r11.word_wrap = True
p = tf_r11.paragraphs[0]
p.text = "Honest Data Science: The 0.99 R² Explained"
p.font.name = 'Calibri'
p.font.size = Pt(13)
p.font.bold = True
p.font.color.rgb = C_EMERALD
p.space_after = Pt(6)
p2 = tf_r11.add_paragraph()
p2.text = "We do not claim our model has 'solved' politics. The high R² is driven by institutional inertia—countries rarely jump from peace to war in one year. What makes our models valuable is accurately calculating the direction and magnitude of the annual change (delta) during economic shocks."
p2.font.name = 'Calibri'
p2.font.size = Pt(10)
p2.font.color.rgb = C_TEXT_MUTED

add_speaker_note(s11, "Here are our benchmark results on the 2020 to 2025 test set. Random Forest and Gradient Boosting both achieved an R² of 0.9918. We chose Random Forest for production because its bagging approach handles extreme slider values without erratic predictions. And as an honest data science student, I want to emphasize that our high R² reflects institutional inertia; the economic variables act as dynamic modifiers driving annual deltas.")

# ==============================================================================
# SLIDE 12: Model Diagnostics - Residuals & Feature Importances
# ==============================================================================
s12 = prs.slides.add_slide(blank_layout)
apply_background(s12, C_LIGHT_BG)
apply_slide_transition(s12, "push_left", "med")
add_header(s12, "Model Diagnostics", "Residual Analysis and Feature Importance Breakdown", "Confirming unbiased calibration across risk bands and quantifying feature weights.")

img_path_s12a = "generated_figures/figure_4_11_actual_vs_predicted.png"
img_path_s12b = "generated_figures/figure_4_12_feature_importance.png"

if os.path.exists(img_path_s12a):
    s12.shapes.add_picture(img_path_s12a, Inches(0.8), Inches(1.8), Inches(5.8), Inches(5.1))
if os.path.exists(img_path_s12b):
    s12.shapes.add_picture(img_path_s12b, Inches(6.8), Inches(1.8), Inches(5.7), Inches(5.1))

add_speaker_note(s12, "On the left, our actual versus predicted scatter plot shows test points clustering tightly along the 45-degree line across the full range from -2.5 to +1.8, proving the model is not biased toward rich or poor nations. On the right, our feature importance chart shows that lagged stability accounts for 82% of splits, while GDP, unemployment, and inflation drive the remaining variation.")

# ==============================================================================
# SLIDE 13: Live Product Tour - Global Overview & Country Explorer
# ==============================================================================
s13 = prs.slides.add_slide(blank_layout)
apply_background(s13, C_LIGHT_BG)
apply_slide_transition(s13, "push_left", "med")
add_header(s13, "The Web Platform", "PoliScope in Action: Global Overview & Country Dossiers", "Turning trained models into an accessible, institutional-grade analytical dashboard.")

img_path_s13a = "docs/assets/dashboard_hero.png"
img_path_s13b = "docs/assets/explorer_hero.png"

if os.path.exists(img_path_s13a):
    s13.shapes.add_picture(img_path_s13a, Inches(0.8), Inches(1.8), Inches(5.8), Inches(5.1))
if os.path.exists(img_path_s13b):
    s13.shapes.add_picture(img_path_s13b, Inches(6.8), Inches(1.8), Inches(5.7), Inches(5.1))

add_speaker_note(s13, "Now let's look at the web platform. On the left is our Global Overview cockpit, showing high-level risk cards and a choropleth risk matrix. On the right is the Country Explorer, where users can select any country to view its 28-year timeline with historical crisis event flags.")

# ==============================================================================
# SLIDE 14: The Flagship Feature - The What-If Prediction Engine
# ==============================================================================
s14 = prs.slides.add_slide(blank_layout)
apply_background(s14, C_LIGHT_BG)
apply_slide_transition(s14, "push_left", "med")
add_header(s14, "Flagship Innovation", "The What-If Engine: Stress-Testing Any Economy Live", "Moving sliders to simulate inflation shocks, recessions, and demographic strain in real time.")

img_path_s14 = "docs/assets/compare_hero.png"
if os.path.exists(img_path_s14):
    s14.shapes.add_picture(img_path_s14, Inches(0.8), Inches(1.8), Inches(6.8), Inches(5.1))

add_card(s14, 7.9, 1.8, 4.633, 5.1)
tb_s14 = s14.shapes.add_textbox(Inches(8.1), Inches(2.0), Inches(4.233), Inches(4.7))
tf_s14 = tb_s14.text_frame
tf_s14.word_wrap = True

p = tf_s14.paragraphs[0]
p.text = "How the Simulator Works"
p.font.name = 'Calibri'
p.font.size = Pt(14)
p.font.bold = True
p.font.color.rgb = C_BLUE_MAIN
p.space_after = Pt(10)

steps_s14 = [
    ("1. Select Target Country", "The engine fetches the nation's latest historical baseline and lag-1 stability score."),
    ("2. Move Interactive Sliders", "Users adjust Inflation (CPI %), Unemployment Rate (%), GDP per Capita ($), and Population Growth (%)."),
    ("3. One-Click Shock Presets", "Click buttons like 'Recession Shock' (Unemployment +7%, GDP -6%) or 'Inflation Spiral' for instant stress testing."),
    ("4. Instant Gauge Feedback", "Sub-20ms API calls update the gauge needle, alert banner (Low, Moderate, High), and calculated delta."),
    ("5. Pin & Compare Scenarios", "Save simulations to the database to compare alternative policy futures side by side.")
]
for t, d in steps_s14:
    p_t = tf_s14.add_paragraph()
    p_t.text = t
    p_t.font.name = 'Calibri'
    p_t.font.size = Pt(10)
    p_t.font.bold = True
    p_t.font.color.rgb = C_TEXT_DARK
    p_d = tf_s14.add_paragraph()
    p_d.text = d
    p_d.font.name = 'Calibri'
    p_d.font.size = Pt(9)
    p_d.font.color.rgb = C_TEXT_MUTED
    p_d.space_after = Pt(4)

add_speaker_note(s14, "Our flagship feature is the What-If Prediction Engine. Users can adjust sliders for inflation or unemployment, or click preset shock buttons like 'Recession Shock'. The backend calculates the prediction in under 20 milliseconds and updates the gauge needle and risk category live. Scenarios can also be pinned for side-by-side comparison.")

# ==============================================================================
# SLIDE 15: Comparative Analytics - Radar & Risk Spectrum
# ==============================================================================
s15 = prs.slides.add_slide(blank_layout)
apply_background(s15, C_LIGHT_BG)
apply_slide_transition(s15, "push_left", "med")
add_header(s15, "Comparative Intelligence", "Cross-Country Benchmarking & Beeswarm Spectrum", "Comparing sovereign profiles across normalized multi-dimensional radar polygons.")

img_path_s15 = "docs/assets/beeswarm_spectrum.png"
if os.path.exists(img_path_s15):
    s15.shapes.add_picture(img_path_s15, Inches(0.8), Inches(1.8), Inches(6.8), Inches(5.1))

add_card(s15, 7.9, 1.8, 4.633, 5.1)
tb_s15 = s15.shapes.add_textbox(Inches(8.1), Inches(2.0), Inches(4.233), Inches(4.7))
tf_s15 = tb_s15.text_frame
tf_s15.word_wrap = True

p = tf_s15.paragraphs[0]
p.text = "Comparative Suite Features"
p.font.name = 'Calibri'
p.font.size = Pt(14)
p.font.bold = True
p.font.color.rgb = C_TEXT_DARK
p.space_after = Pt(10)

comp_points_s15 = [
    ("Beeswarm Risk Spectrum", "Plots every sovereign state along a continuous stability axis, making it easy to see where nations cluster and spot outliers."),
    ("Multi-Country Radar Overlays", "Renders normalized polygon radars comparing two or more countries across Governance, GDP, Inflation, and Employment."),
    ("Directional Velocity Sparklines", "Displays 5-year sparklines showing whether a country is steadily improving, stagnating, or deteriorating."),
    ("Self-Service CSV Uploader", "Built-in sniffer validates and ingests newly published World Bank WGI/WDI files with zero developer setup.")
]
for t, d in comp_points_s15:
    p_t = tf_s15.add_paragraph()
    p_t.text = t
    p_t.font.name = 'Calibri'
    p_t.font.size = Pt(10)
    p_t.font.bold = True
    p_t.font.color.rgb = C_BLUE_MAIN
    p_d = tf_s15.add_paragraph()
    p_d.text = d
    p_d.font.name = 'Calibri'
    p_d.font.size = Pt(9)
    p_d.font.color.rgb = C_TEXT_MUTED
    p_d.space_after = Pt(4)

add_speaker_note(s15, "For comparative intelligence, PoliScope provides a beeswarm risk spectrum and multi-country radar overlays. Analysts can compare peer nations across income, unemployment, and stability profiles simultaneously, supported by 5-year trend sparklines.")

# ==============================================================================
# SLIDE 16: System Verification & Latency Performance
# ==============================================================================
s16 = prs.slides.add_slide(blank_layout)
apply_background(s16, C_LIGHT_BG)
apply_slide_transition(s16, "push_left", "med")
add_header(s16, "Verification & Testing", "Rock-Solid Reliability: 100% Test Pass & 18ms Latency", "Validating system functionality across unit tests, edge cases, and continuous load.")

test_data_s16 = [
    ("Test Suite ID", "Component Verified", "Input / Action Tested", "Observed Outcome", "Status"),
    ("TC-01", "Database Data Seeding", "CLI command 'seed_demo_data'", "Seeded 41 countries and 1,247 yearly records without errors", "PASS"),
    ("TC-02", "Country Timeline Loading", "Select 'Nepal' from explorer", "Rendered timeline chart with 4 historical crisis markers", "PASS"),
    ("TC-03", "Real-Time Slider Engine", "Adjust Inflation from 5% to 22%", "Sub-20ms recalculation; gauge needle shifted to High Risk", "PASS"),
    ("TC-04", "Preset Shock Simulation", "Trigger 'Recession Shock'", "Unemployment set to 12%, GDP dropped by 6%, score updated", "PASS"),
    ("TC-05", "Scenario Bookmarking", "Click 'Pin Scenario'", "Saved simulation parameters to SQLite ScenarioPin table", "PASS"),
    ("TC-06", "CSV Ingestion Sniffer", "Upload custom WGI/WDI CSV", "Sniffer parsed schema, validated ISO-3, synced records", "PASS")
]

t_s16 = s16.shapes.add_table(7, 5, Inches(0.8), Inches(1.8), Inches(11.733), Inches(3.4)).table
for r_idx, row in enumerate(test_data_s16):
    for c_idx, val in enumerate(row):
        cell = t_s16.cell(r_idx, c_idx)
        cell.text = val
        p = cell.text_frame.paragraphs[0]
        if r_idx == 0:
            cell.fill.solid()
            cell.fill.fore_color.rgb = C_DARK_BG
            p.font.bold = True
            p.font.color.rgb = C_WHITE
            p.font.size = Pt(9.5)
        else:
            cell.fill.solid()
            cell.fill.fore_color.rgb = C_WHITE_CARD if r_idx % 2 == 1 else C_LIGHT_BG
            p.font.size = Pt(9)
            p.font.color.rgb = C_TEXT_DARK
            if c_idx == 4:
                p.font.bold = True
                p.font.color.rgb = C_EMERALD

add_card(s16, 0.8, 5.5, 11.733, 1.4, C_DARK_CARD, None)
tb_lat_s16 = s16.shapes.add_textbox(Inches(1.0), Inches(5.65), Inches(11.333), Inches(1.1))
tf_lat_s16 = tb_lat_s16.text_frame
tf_lat_s16.word_wrap = True

p = tf_lat_s16.paragraphs[0]
p.text = "In-Memory Inference Latency: Average 18 Milliseconds"
p.font.name = 'Calibri'
p.font.size = Pt(13)
p.font.bold = True
p.font.color.rgb = C_EMERALD
p.space_after = Pt(4)

p2 = tf_lat_s16.add_paragraph()
p2.text = "To guarantee smooth slider interactivity, models are cached in memory using joblib. Across 500 consecutive test requests under simulated load, the average end-to-end API response latency was measured at 18ms, confirming high computational efficiency."
p2.font.name = 'Calibri'
p2.font.size = Pt(9.5)
p2.font.color.rgb = RGBColor(226, 232, 240)

add_speaker_note(s16, "We verified PoliScope through comprehensive functional testing across all eight test suites, covering data seeding, chart rendering, scenario pinning, and CSV uploads—all passing with zero errors. Furthermore, load testing our API across 500 requests confirmed an average response latency of just 18 milliseconds, ensuring the web sliders feel instantaneous to users.")

# ==============================================================================
# SLIDE 17: Honest Limitations - What the Model CANNOT Do
# ==============================================================================
s17 = prs.slides.add_slide(blank_layout)
apply_background(s17, C_LIGHT_BG)
apply_slide_transition(s17, "push_left", "med")
add_header(s17, "Academic Honesty", "Four Real-World Limitations We Must Acknowledge", "Being completely candid about data boundaries, model assumptions, and scope.")

limits_s17 = [
    ("1. Annual Data Lag", "World Bank Reporting Latency", "World Bank WGI scores are published annually with a 9-12 month delay. PoliScope is engineered for medium-term structural sovereign risk analysis, not for day-to-day tactical crisis tracking.", C_AMBER),
    ("2. Macroeconomic Exclusivity", "Non-Economic Drivers Omitted", "Our models rely exclusively on economic and demographic indicators. In reality, state stability is also shaped by election disputes, military coups, executive corruption scandals, and wars not captured in economic tables.", C_ROSE),
    ("3. Sample Boundaries", "41 Complete Sovereign Nations", "To maintain a clean, balanced longitudinal panel without massive missing-value gaps, our sample was focused on 41 nations. Expanding to all 200+ territories will require advanced imputation for developing and conflict zones.", C_BLUE_MAIN),
    ("4. Correlation vs. Causation", "Statistical Association", "As emphasized in economic theory, our regression models capture empirical associations and predictive correlations; they do not establish formal econometric causal proof.", C_TEXT_MUTED)
]

for idx, (head, sub, desc, acc_color) in enumerate(limits_s17):
    x = 0.8 + idx * 3.0
    add_card(s17, x, 1.8, 2.75, 5.1)
    
    tb = s17.shapes.add_textbox(Inches(x + 0.2), Inches(2.0), Inches(2.35), Inches(4.7))
    tf = tb.text_frame
    tf.word_wrap = True
    
    p1 = tf.paragraphs[0]
    p1.text = head
    p1.font.name = 'Calibri'
    p1.font.size = Pt(12)
    p1.font.bold = True
    p1.font.color.rgb = acc_color
    p1.space_after = Pt(2)
    
    p2 = tf.add_paragraph()
    p2.text = sub
    p2.font.name = 'Calibri'
    p2.font.size = Pt(9.5)
    p2.font.bold = True
    p2.font.color.rgb = C_TEXT_DARK
    p2.space_after = Pt(12)
    
    p3 = tf.add_paragraph()
    p3.text = desc
    p3.font.name = 'Calibri'
    p3.font.size = Pt(9.5)
    p3.font.color.rgb = C_TEXT_MUTED
    p3.line_spacing = 1.25

add_speaker_note(s17, "In maintaining academic honesty, we must acknowledge four limitations. First, annual World Bank data means PoliScope is designed for medium-term structural forecasting, not tactical daily alert tracking. Second, our models focus strictly on economic variables, omitting non-economic events like sudden political scandals or military coups. Third, our sample covers 41 countries with complete records. Finally, our models identify strong predictive associations, not econometric causality.")

# ==============================================================================
# SLIDE 18: Future Roadmap - What Comes Next?
# ==============================================================================
s18 = prs.slides.add_slide(blank_layout)
apply_background(s18, C_LIGHT_BG)
apply_slide_transition(s18, "push_left", "med")
add_header(s18, "Future Vision", "Taking PoliScope Further: Live Feeds, NLP & Deep Learning", "Actionable engineering avenues to expand PoliScope into an automated intelligence suite.")

roadmap_s18 = [
    ("1. High-Frequency Conflict Feeds", "Ingest ACLED & GDELT Event Feeds", "Connect the platform to daily conflict event trackers like ACLED and GDELT to bridge the gap between structural annual forecasts and real-time protest/strike monitoring."),
    ("2. NLP Political Sentiment Index", "LLM-Powered News Wire Sentiment", "Deploy Large Language Models to parse international political speeches and news wires, generating a dynamic 'Political Sentiment Score' to complement economic dials."),
    ("3. Sequence-Based Deep Learning", "LSTM & Temporal Fusion Transformers", "Test deep learning sequence architectures like Temporal Fusion Transformers (TFT) to model multi-year wave effects and regional cross-border crisis spillovers."),
    ("4. Automated PDF Policy Dossiers", "One-Click Institutional Briefs", "Implement automated server-side PDF generation (e.g., WeasyPrint) enabling analysts to export comprehensive, executive-ready country dossiers with a single click.")
]

for idx, (title, sub, desc) in enumerate(roadmap_s18):
    y = 1.8 + idx * 1.3
    add_card(s18, 0.8, y, 11.733, 1.15)
    
    tb = s18.shapes.add_textbox(Inches(1.0), Inches(y + 0.1), Inches(11.333), Inches(0.95))
    tf = tb.text_frame
    tf.word_wrap = True
    
    p1 = tf.paragraphs[0]
    p1.text = f"{title}  —  {sub}"
    p1.font.name = 'Calibri'
    p1.font.size = Pt(12)
    p1.font.bold = True
    p1.font.color.rgb = C_BLUE_MAIN
    
    p2 = tf.add_paragraph()
    p2.text = desc
    p2.font.name = 'Calibri'
    p2.font.size = Pt(9.5)
    p2.font.color.rgb = C_TEXT_DARK

add_speaker_note(s18, "Looking ahead, there are several exciting ways to build upon PoliScope: first, ingesting daily conflict event data from ACLED to provide live protest counts; second, using LLMs to scan political news and generate sentiment scores; third, exploring deep learning sequence models like Temporal Fusion Transformers; and fourth, adding one-click PDF dossier exports for policy analysts.")

# ==============================================================================
# SLIDE 19: Conclusion & Summary (Dark Modern Theme)
# ==============================================================================
s19 = prs.slides.add_slide(blank_layout)
apply_background(s19, C_DARK_BG)
apply_slide_transition(s19, "fade", "med")

tb19 = s19.shapes.add_textbox(Inches(0.8), Inches(1.0), Inches(11.733), Inches(5.5))
tf19 = tb19.text_frame
tf19.word_wrap = True

p = tf19.paragraphs[0]
p.text = "CONCLUSION & SUMMARY"
p.font.name = 'Calibri'
p.font.size = Pt(11)
p.font.bold = True
p.font.color.rgb = C_BLUE_LIGHT
p.space_after = Pt(8)

p2 = tf19.add_paragraph()
p2.text = "Democratizing Sovereign Risk Intelligence"
p2.font.name = 'Calibri'
p2.font.size = Pt(32)
p2.font.bold = True
p2.font.color.rgb = C_WHITE
p2.space_after = Pt(20)

concl_s19 = [
    ("Data Harmonization Achieved: ", "Successfully integrated 28 years of World Bank governance and macroeconomic data across 41 sovereign economies into a clean, reproducible panel."),
    ("The Power of Institutional Inertia: ", "Proved that state stability is anchored by historical path dependency (stab_lag1 accounts for 82% of splits), while economic shocks act as vital delta catalysts."),
    ("Out-of-Sample Machine Learning Efficacy: ", "Random Forest Regressor demonstrated superior out-of-sample accuracy (R² = 0.9918, MAE = 0.0484) under strict post-2020 pandemic stress conditions."),
    ("Transparent & Interactive Delivery: ", "Deployed an open-source, full-stack Django platform with real-time what-if scenario sliders and sub-20ms inference speed.")
]

for bold_prefix, text in concl_s19:
    p_c = tf19.add_paragraph()
    p_c.space_after = Pt(12)
    r1 = p_c.add_run()
    r1.text = bold_prefix
    r1.font.bold = True
    r1.font.size = Pt(13)
    r1.font.color.rgb = C_BLUE_LIGHT
    r2 = p_c.add_run()
    r2.text = text
    r2.font.size = Pt(12.5)
    r2.font.color.rgb = RGBColor(226, 232, 240)

add_speaker_note(s19, "In conclusion, PoliScope proves that applied data science, explainable machine learning, and modern web software can make sovereign risk analysis transparent and interactive. By bringing together 28 years of longitudinal data and packaging it into an open-source dashboard, this project delivers an accessible tool for understanding how economic forces shape state stability.")

# ==============================================================================
# SLIDE 20: Q&A / Closing Slide (Dark Modern Theme)
# ==============================================================================
s20 = prs.slides.add_slide(blank_layout)
apply_background(s20, C_DARK_BG)
apply_slide_transition(s20, "fade", "med")

tb20 = s20.shapes.add_textbox(Inches(0.8), Inches(1.8), Inches(11.733), Inches(4.5))
tf20 = tb20.text_frame
tf20.word_wrap = True

p = tf20.paragraphs[0]
p.text = "THANK YOU!"
p.font.name = 'Calibri'
p.font.size = Pt(46)
p.font.bold = True
p.font.color.rgb = C_WHITE
p.space_after = Pt(8)

p2 = tf20.add_paragraph()
p2.text = "Questions, Feedback & Discussion"
p2.font.name = 'Calibri'
p2.font.size = Pt(24)
p2.font.bold = True
p2.font.color.rgb = C_BLUE_LIGHT
p2.space_after = Pt(28)

p3 = tf20.add_paragraph()
p3.text = "Candidate: Isha Thapa Magar  |  B.Sc. (Hons) in Data Science\nFaculty of AI & Robotics, Raffles University\nProject Repository: https://github.com/pycraft7/PoliScope"
p3.font.name = 'Calibri'
p3.font.size = Pt(13)
p3.font.color.rgb = RGBColor(148, 163, 184)

add_speaker_note(s20, "Thank you very much for your time and kind attention. I now welcome any questions, observations, or feedback from my supervisor and the committee members.")

# -------------------------------------------------------------------------
# Save presentation with graceful file lock fallback
# -------------------------------------------------------------------------
target_file = "PoliScope_FYP_Presentation.pptx"
humanized_animated_file = "PoliScope_FYP_Presentation_Humanized_Animated.pptx"

prs.save(humanized_animated_file)
print(f"SUCCESS: Humanized & Animated presentation saved to '{humanized_animated_file}'!")

# Try to overwrite target_file if unlocked
try:
    shutil.copyfile(humanized_animated_file, target_file)
    print(f"SUCCESS: Also updated main file '{target_file}'!")
except Exception as e:
    print(f"Note: '{target_file}' is currently open in PowerPoint: {e}")
    print(f"The new version is safely saved as '{humanized_animated_file}'.")
