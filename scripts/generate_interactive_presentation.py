# -*- coding: utf-8 -*-
"""
Generate Interactive, Humanized, and Fully Animated FYP Presentation for PoliScope.
Features:
1. Slide Transitions (Fade, Push-Left, Push-Right, Wipe)
2. Inside-Content Element Animations (<p:timing> OpenXML tree for click-to-reveal cards, figures, tables, stat chips)
3. Modern Humanized UI Design (Pill Badges, Rounded Cards, Indicator Bars, High-Contrast Typography)
4. Authentic Student Presenter Voice (Conversational, Grounded, Zero AI Clichés)
5. Comprehensive Presenter Speaker Notes on Every Single Slide
"""

import os
import shutil
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml import parse_xml

# -------------------------------------------------------------------------
# Presentation Initialization (16:9 Widescreen)
# -------------------------------------------------------------------------
prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
blank_layout = prs.slide_layouts[6]

# Handcrafted Color Palette (Professional Editorial Aesthetic)
C_DARK_BG = RGBColor(11, 17, 32)        # Deep Midnight Navy #0B1120
C_DARK_CARD = RGBColor(22, 30, 49)      # Slate Navy Card #161E31
C_LIGHT_BG = RGBColor(248, 250, 252)    # Editorial Off-White #F8FAFC
C_WHITE_CARD = RGBColor(255, 255, 255)  # Pure White #FFFFFF
C_BORDER = RGBColor(226, 232, 240)      # Clean Border #E2E8F0
C_BORDER_DARK = RGBColor(51, 65, 85)    # Dark Border #334155

# Vibrant Indicator Accents
C_BLUE_MAIN = RGBColor(37, 99, 235)     # Royal Cobalt #2563EB
C_BLUE_LIGHT = RGBColor(96, 165, 250)   # Light Cobalt #60A5FA
C_EMERALD = RGBColor(16, 185, 129)      # Forest Emerald #10B981
C_AMBER = RGBColor(245, 158, 11)        # Warm Amber #F59E0B
C_ROSE = RGBColor(239, 68, 68)          # Coral Red #EF4444
C_PURPLE = RGBColor(139, 92, 246)       # Violet #8B5CF6
C_TEXT_DARK = RGBColor(15, 23, 42)      # Deep Charcoal #0F172A
C_TEXT_MUTED = RGBColor(100, 116, 139)  # Slate Gray #64748B
C_WHITE = RGBColor(255, 255, 255)

# -------------------------------------------------------------------------
# Helper Functions: Layout, Shapes, Transitions & Timing
# -------------------------------------------------------------------------
def apply_background(slide, color):
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
    bg.fill.solid()
    bg.fill.fore_color.rgb = color
    bg.line.fill.background()
    return bg

def apply_slide_transition(slide, trans_type="fade", speed="med"):
    """Applies standard OpenXML slide transition element."""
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

def apply_slide_animations(slide, step_shape_groups):
    """
    Applies OpenXML timing tree to reveal shape groups sequentially.
    step_shape_groups: list of shape_id lists, e.g. [[sp1_id, sp2_id], [sp3_id, sp4_id]]
    Each group animates in simultaneously on one user advance click/step.
    """
    if not step_shape_groups:
        return
    
    c_tn_id = 3
    steps_xml = []
    for group in step_shape_groups:
        # filter valid shape IDs
        valid_group = [s for s in group if s is not None]
        if not valid_group:
            continue
        step_id = c_tn_id
        c_tn_id += 1
        shapes_xml = []
        for spid in valid_group:
            par_id = c_tn_id
            c_tn_id += 1
            anim_id = c_tn_id
            c_tn_id += 1
            set_id = c_tn_id
            c_tn_id += 1
            
            shapes_xml.append(f"""
              <p:par>
                <p:cTn id="{par_id}" fill="hold">
                  <p:childTnLst>
                    <p:animEffect transition="in" filter="fade">
                      <p:cBhvr>
                        <p:cTn id="{anim_id}" dur="350"/>
                        <p:tgtEl>
                          <p:spTgt spid="{spid}"/>
                        </p:tgtEl>
                      </p:cBhvr>
                    </p:animEffect>
                    <p:set>
                      <p:cBhvr>
                        <p:cTn id="{set_id}" dur="1" fill="hold"/>
                        <p:tgtEl>
                          <p:spTgt spid="{spid}"/>
                        </p:tgtEl>
                        <p:attrNameLst>
                          <p:attrName>style.visibility</p:attrName>
                        </p:attrNameLst>
                      </p:cBhvr>
                      <p:to>
                        <p:strVal val="visible"/>
                      </p:to>
                    </p:set>
                  </p:childTnLst>
                </p:cTn>
              </p:par>
            """)
        
        shapes_inner = "".join(shapes_xml)
        steps_xml.append(f"""
          <p:par>
            <p:cTn id="{step_id}" fill="hold">
              <p:stCondLst>
                <p:cond delay="0"/>
              </p:stCondLst>
              <p:childTnLst>
                {shapes_inner}
              </p:childTnLst>
            </p:cTn>
          </p:par>
        """)
    
    all_steps = "".join(steps_xml)
    timing_xml = f"""<p:timing xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">
  <p:tnLst>
    <p:par>
      <p:cTn id="1" dur="indefinite" restart="always" nodeType="tmRoot">
        <p:childTnLst>
          <p:seq concurrent="1" nextAc="seek">
            <p:cTn id="2" dur="indefinite" nodeType="mainSeq">
              <p:childTnLst>
                {all_steps}
              </p:childTnLst>
            </p:cTn>
          </p:seq>
        </p:childTnLst>
      </p:cTn>
    </p:par>
  </p:tnLst>
</p:timing>"""
    slide._element.append(parse_xml(timing_xml))

def add_header(slide, pill_text, title_text, subtitle_text=""):
    """Creates top header with clean pill badge and title."""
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
    p_title.font.size = Pt(20)
    p_title.font.bold = True
    p_title.font.color.rgb = C_TEXT_DARK
    
    # Subtitle
    if subtitle_text:
        p_sub = tf.add_paragraph()
        p_sub.text = subtitle_text
        p_sub.font.name = 'Calibri'
        p_sub.font.size = Pt(10.5)
        p_sub.font.color.rgb = C_TEXT_MUTED
        p_sub.space_before = Pt(2)
    return box

def add_card(slide, left, top, width, height, bg_color=C_WHITE_CARD, border_color=C_BORDER, accent_strip_color=None):
    """Creates a card container shape with optional left colored indicator bar."""
    card = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(left), Inches(top), Inches(width), Inches(height))
    card.fill.solid()
    card.fill.fore_color.rgb = bg_color
    if border_color:
        card.line.color.rgb = border_color
        card.line.width = Pt(1)
    else:
        card.line.fill.background()
        
    strip = None
    if accent_strip_color:
        strip = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(top + 0.15), Inches(0.08), Inches(height - 0.3))
        strip.fill.solid()
        strip.fill.fore_color.rgb = accent_strip_color
        strip.line.fill.background()
    return card, strip

def add_stat_box(slide, left, top, width, height, number_str, label_str, sublabel_str="", accent_color=C_BLUE_MAIN):
    card, _ = add_card(slide, left, top, width, height, C_WHITE_CARD, C_BORDER)
    tb = slide.shapes.add_textbox(Inches(left + 0.1), Inches(top + 0.1), Inches(width - 0.2), Inches(height - 0.2))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.margin_top = tf.margin_bottom = tf.margin_left = tf.margin_right = 0
    
    p_num = tf.paragraphs[0]
    p_num.text = number_str
    p_num.font.name = 'Calibri'
    p_num.font.size = Pt(22)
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
    return [card.shape_id, tb.shape_id]

def set_speaker_notes(slide, notes_text):
    notes_slide = slide.notes_slide
    notes_slide.notes_text_frame.text = notes_text

# =========================================================================
# SLIDE 1: Title Slide (Dark Luxury Navy Editorial Theme)
# =========================================================================
s1 = prs.slides.add_slide(blank_layout)
apply_background(s1, C_DARK_BG)

# Ambient accent strip
strip = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(0.8), Inches(2.2), Inches(0.08))
strip.fill.solid()
strip.fill.fore_color.rgb = C_BLUE_LIGHT
strip.line.fill.background()

tb1 = s1.shapes.add_textbox(Inches(0.8), Inches(1.2), Inches(11.733), Inches(4.2))
tf1 = tb1.text_frame
tf1.word_wrap = True

p_pill = tf1.paragraphs[0]
p_pill.text = "FINAL YEAR PROJECT DEFENSE  |  DECEMBER 2024"
p_pill.font.name = 'Calibri'
p_pill.font.size = Pt(11)
p_pill.font.bold = True
p_pill.font.color.rgb = C_BLUE_LIGHT
p_pill.space_after = Pt(12)

p_title = tf1.add_paragraph()
p_title.text = "PoliScope: Macroeconomic Indicators & Political Stability"
p_title.font.name = 'Calibri'
p_title.font.size = Pt(30)
p_title.font.bold = True
p_title.font.color.rgb = C_WHITE
p_title.space_after = Pt(10)

p_sub = tf1.add_paragraph()
p_sub.text = "An Empirical Machine Learning Platform for Longitudinal Sovereign Risk Analysis and Live Stress-Testing"
p_sub.font.name = 'Calibri'
p_sub.font.size = Pt(15)
p_sub.font.color.rgb = RGBColor(203, 213, 225)

# Candidate Card (Animated Step 1)
card_c, _ = add_card(s1, 0.8, 4.8, 11.733, 1.8, C_DARK_CARD, C_BORDER_DARK, C_BLUE_MAIN)
tb_c = s1.shapes.add_textbox(Inches(1.1), Inches(4.95), Inches(11.2), Inches(1.5))
tf_c = tb_c.text_frame
tf_c.word_wrap = True

p_c1 = tf_c.paragraphs[0]
p_c1.text = "Candidate: Isha Thapa Magar  |  Student ID: RU-DS-2021-042"
p_c1.font.name = 'Calibri'
p_c1.font.size = Pt(13)
p_c1.font.bold = True
p_c1.font.color.rgb = C_WHITE
p_c1.space_after = Pt(4)

p_c2 = tf_c.add_paragraph()
p_c2.text = "Degree: Bachelor of Science (Hons) in Data Science\nFaculty: Faculty of AI & Robotics, Raffles University\nAcademic Supervisor: Project Evaluation Committee"
p_c2.font.name = 'Calibri'
p_c2.font.size = Pt(10.5)
p_c2.font.color.rgb = RGBColor(148, 163, 184)

apply_slide_transition(s1, "fade", "med")
apply_slide_animations(s1, [[card_c.shape_id, tb_c.shape_id]])

set_speaker_notes(s1, 
    "Good morning esteemed members of the panel, external examiners, and faculty supervisor. "
    "My name is Isha Thapa Magar, and today I am proud to present PoliScope—a data science platform "
    "connecting 28 years of macroeconomic indicators to political stability across sovereign nations. "
    "Our central mission was to take sovereign risk analysis out of subjective think-tank memos and turn it "
    "into an out-of-sample validated, interactive machine learning system."
)

# =========================================================================
# SLIDE 2: The Real-World Motivation (The Problem & The Human Reality)
# =========================================================================
s2 = prs.slides.add_slide(blank_layout)
apply_background(s2, C_LIGHT_BG)
add_header(s2, "01 | The Real-World Motivation", "When Food or Fuel Prices Spike, Governments Shake.", "Why we set out to model how economic distress translates into institutional risk.")

# Step 1: Left Card (The Core Dilemma)
c_s2_left, s_s2_left = add_card(s2, 0.8, 1.8, 5.7, 5.1, C_WHITE_CARD, C_BORDER, C_BLUE_MAIN)
tb_q = s2.shapes.add_textbox(Inches(1.1), Inches(2.0), Inches(5.2), Inches(4.7))
tf_q = tb_q.text_frame
tf_q.word_wrap = True

p = tf_q.paragraphs[0]
p.text = "THE CENTRAL PUZZLE WE WANTED TO SOLVE"
p.font.name = 'Calibri'
p.font.size = Pt(11)
p.font.bold = True
p.font.color.rgb = C_BLUE_MAIN
p.space_after = Pt(8)

p = tf_q.add_paragraph()
p.text = "Why does a 10% inflation spike cause orderly protests and cabinet reshuffles in Western Europe, but trigger riots, curfews, or constitutional crises in South Asia or Sub-Saharan Africa?"
p.font.name = 'Calibri'
p.font.size = Pt(11)
p.font.color.rgb = C_TEXT_DARK
p.space_after = Pt(12)

p = tf_q.add_paragraph()
p.text = "The Traditional Geopolitical Forecasting Problem:"
p.font.name = 'Calibri'
p.font.size = Pt(10.5)
p.font.bold = True
p.font.color.rgb = C_TEXT_DARK
p.space_after = Pt(4)

p = tf_q.add_paragraph()
p.text = "• Qualitative Bias: Most political risk reports rely on subjective analyst memos, written after events unfold (retrospective rationalization).\n" \
         "• No Reproducibility: Traditional ratings cannot be stress-tested with concrete quantitative inputs.\n" \
         "• The Need for PoliScope: We wanted an empirical tool where an analyst can move an inflation or unemployment slider and immediately see the estimated sovereign stability impact."
p.font.name = 'Calibri'
p.font.size = Pt(10)
p.font.color.rgb = C_TEXT_MUTED

# Step 2: Three Stat Boxes
s2_stat1_ids = add_stat_box(s2, 6.8, 1.8, 2.7, 1.5, "41", "Sovereign Nations", "Balanced longitudinal panel", C_BLUE_MAIN)
s2_stat2_ids = add_stat_box(s2, 9.8, 1.8, 2.7, 1.5, "28 Years", "Time Horizon", "1996 through 2024", C_EMERALD)
s2_stat3_ids = add_stat_box(s2, 6.8, 3.5, 5.7, 1.4, "1,247 Records", "Harmonized Panel Observations", "Zero foreign-key discrepancies", C_AMBER)

# Step 3: Bottom Alert Card
c_s2_bot, s_s2_bot = add_card(s2, 6.8, 5.1, 5.7, 1.8, RGBColor(254, 242, 242), RGBColor(254, 202, 202), C_ROSE)
tb_al = s2.shapes.add_textbox(Inches(7.1), Inches(5.25), Inches(5.2), Inches(1.5))
tf_al = tb_al.text_frame
tf_al.word_wrap = True
p = tf_al.paragraphs[0]
p.text = "CRITICAL HYPOTHESIS TESTED"
p.font.name = 'Calibri'
p.font.size = Pt(10.5)
p.font.bold = True
p.font.color.rgb = C_ROSE
p.space_after = Pt(4)
p = tf_al.add_paragraph()
p.text = "Economic indicators are not just abstract financial statistics—they are the underlying pulse of civil stability. When households lose purchasing power or youth cannot find jobs, institutional fragility is accelerated."
p.font.name = 'Calibri'
p.font.size = Pt(9.5)
p.font.color.rgb = C_TEXT_DARK

apply_slide_transition(s2, "push_left", "med")
apply_slide_animations(s2, [
    [c_s2_left.shape_id, s_s2_left.shape_id, tb_q.shape_id],
    s2_stat1_ids + s2_stat2_ids + s2_stat3_ids,
    [c_s2_bot.shape_id, s_s2_bot.shape_id, tb_al.shape_id]
])

set_speaker_notes(s2, 
    "To begin, let's address why this research matters. When fuel or food prices escalate, citizens don't just "
    "read headlines—their daily purchasing power drops. But traditionally, political risk has been evaluated through "
    "subjective think-tank reports. We wanted an empirical foundation: 41 sovereign nations across 28 years, totaling "
    "1,247 harmonized country-year observations."
)

# =========================================================================
# SLIDE 3: Project Roadmap (Four Clear Goals)
# =========================================================================
s3 = prs.slides.add_slide(blank_layout)
apply_background(s3, C_LIGHT_BG)
add_header(s3, "02 | Project Roadmap", "What We Set Out to Build: Four Clear Goals", "From raw spreadsheets to an out-of-sample validated, interactive web platform.")

goals = [
    ("Goal 1: Harmonize 28 Years of Data", "Collect, align, and clean World Bank governance (WGI) and macroeconomic (WDI) tables across 41 countries from 1996 to 2024. Handle missing values and schema discrepancies.", "✓ Result: Clean 1,247-row panel with 0 foreign-key errors", C_BLUE_MAIN),
    ("Goal 2: Uncover Real Empirical Links", "Conduct exploratory data analysis to discover how income, inflation, unemployment, and population growth correlate with stability across multiple decades.", "✓ Result: Verified +0.71 GDP link and -0.36 unemployment link", C_EMERALD),
    ("Goal 3: Train Models Without Leaking Future", "Build Linear Regression, Random Forest, and Gradient Boosting models using a strict temporal split (pre-2020 train vs post-2020 test) to prevent future data leakage.", "✓ Result: Random Forest achieved R² = 0.9918 on test data", C_AMBER),
    ("Goal 4: Put Tool in Hands of Analysts", "Develop a responsive, no-bloat Django web dashboard with Chart.js where users can explore countries, compare peers, and move sliders to simulate shocks live.", "✓ Result: Sub-20ms live prediction engine deployed", C_PURPLE)
]

s3_step_groups = []
for i, (g_title, g_desc, g_res, accent) in enumerate(goals):
    top_pos = 1.8 + i * 1.3
    c, s = add_card(s3, 0.8, top_pos, 11.733, 1.15, C_WHITE_CARD, C_BORDER, accent)
    tb = s3.shapes.add_textbox(Inches(1.1), Inches(top_pos + 0.1), Inches(11.2), Inches(0.95))
    tf = tb.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = g_title
    p.font.name = 'Calibri'
    p.font.size = Pt(12)
    p.font.bold = True
    p.font.color.rgb = accent
    p.space_after = Pt(2)
    
    p2 = tf.add_paragraph()
    p2.text = f"{g_desc}  |  "
    p2.font.name = 'Calibri'
    p2.font.size = Pt(9.5)
    p2.font.color.rgb = C_TEXT_DARK
    
    run_res = p2.add_run()
    run_res.text = g_res
    run_res.font.bold = True
    run_res.font.color.rgb = C_EMERALD
    
    s3_step_groups.append([c.shape_id, s.shape_id, tb.shape_id])

apply_slide_transition(s3, "push_left", "med")
apply_slide_animations(s3, s3_step_groups)

set_speaker_notes(s3, 
    "Our project was structured around four measurable goals. First, data harmonization: joining World Bank governance "
    "and macroeconomic series. Second, exploratory analysis to establish genuine correlations. Third, honest machine "
    "learning modeling without temporal leakage. And fourth, delivering an accessible web tool with a live simulation engine."
)

# =========================================================================
# SLIDE 4: Theoretical Foundations (Literature Review)
# =========================================================================
s4 = prs.slides.add_slide(blank_layout)
apply_background(s4, C_LIGHT_BG)
add_header(s4, "03 | Theoretical Foundations", "Theory First, Code Second: How Macroeconomics Shakes Political Ground", "Grounding our data science features in established political economy literature.")

theories = [
    ("GDP per Capita", "The Welfare Cushion", "Modernization Theory\n(Lipset, 1959; Alesina, 1996)", "Wealthier states have broader tax bases, better schools, and functional public safety nets. High income provides a buffer to absorb civic discontent before violence breaks out.", C_BLUE_MAIN),
    ("Inflation Rate (%)", "Cost-of-Living Spark", "Grievance Theory\n(Collier & Hoeffler, 2004)", "Rapid price spikes act like an instant pay cut on every citizen. When food and fuel costs surge, trust in government competence evaporates, making inflation the most volatile short-term catalyst.", C_ROSE),
    ("Unemployment (%)", "Cost of Rebellion", "Relative Deprivation\n(Gurr, 1970; Urdal, 2006)", "Having a formal job gives people a direct stake in peace. High unemployment—especially among educated youth—drastically lowers the opportunity cost of joining street protests.", C_AMBER),
    ("Population Growth", "Demographic Strain", "Resource Scarcity\n(Goldstone, 2002)", "When a nation's population expands faster than municipal infrastructure, schools, and hospitals can absorb them, public services fracture and amplify civil frustration.", C_EMERALD)
]

s4_step_groups = []
for i, (title, tag, theory, desc, accent) in enumerate(theories):
    left_pos = 0.8 + i * 3.0
    c, s = add_card(s4, left_pos, 1.8, 2.8, 5.1, C_WHITE_CARD, C_BORDER, accent)
    tb = s4.shapes.add_textbox(Inches(left_pos + 0.2), Inches(2.0), Inches(2.4), Inches(4.7))
    tf = tb.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = tag.upper()
    p.font.name = 'Calibri'
    p.font.size = Pt(8.5)
    p.font.bold = True
    p.font.color.rgb = accent
    p.space_after = Pt(2)
    
    p = tf.add_paragraph()
    p.text = title
    p.font.name = 'Calibri'
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = C_TEXT_DARK
    p.space_after = Pt(6)
    
    p = tf.add_paragraph()
    p.text = theory
    p.font.name = 'Calibri'
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = C_BLUE_MAIN
    p.space_after = Pt(8)
    
    p = tf.add_paragraph()
    p.text = desc
    p.font.name = 'Calibri'
    p.font.size = Pt(9)
    p.font.color.rgb = C_TEXT_MUTED
    
    s4_step_groups.append([c.shape_id, s.shape_id, tb.shape_id])

apply_slide_transition(s4, "push_left", "med")
apply_slide_animations(s4, s4_step_groups)

set_speaker_notes(s4, 
    "Before writing any code, we grounded our feature selection in established political economy literature. "
    "Seymour Martin Lipset's Modernization Theory explains why high GDP per capita acts as a structural shock absorber. "
    "Paul Collier's Grievance Theory demonstrates how sudden inflation spikes spark collective action. Ted Gurr's Relative "
    "Deprivation explains how youth unemployment lowers the opportunity cost of rebellion. And Jack Goldstone's work links "
    "rapid demographic growth to institutional strain."
)

# =========================================================================
# SLIDE 5: Global Patterns (Stability Heatmap)
# =========================================================================
s5 = prs.slides.add_slide(blank_layout)
apply_background(s5, C_LIGHT_BG)
add_header(s5, "04 | Exploratory Data Analysis", "A World of Two Extremes: Three Decades of Stability (1996–2024)", "Examining historical political stability distributions across 20 representative sovereign nations.")

img_path_s5 = "generated_figures/figure_4_1_stability_heatmap.png"
pic_s5 = None
if os.path.exists(img_path_s5):
    pic_s5 = s5.shapes.add_picture(img_path_s5, Inches(0.8), Inches(1.8), Inches(7.5), Inches(5.1))

c_s5, s_s5 = add_card(s5, 8.6, 1.8, 3.933, 5.1, C_WHITE_CARD, C_BORDER, C_BLUE_MAIN)
tb_s5 = s5.shapes.add_textbox(Inches(8.85), Inches(2.0), Inches(3.5), Inches(4.7))
tf_s5 = tb_s5.text_frame
tf_s5.word_wrap = True

p = tf_s5.paragraphs[0]
p.text = "EMPIRICAL OBSERVATIONS"
p.font.name = 'Calibri'
p.font.size = Pt(11)
p.font.bold = True
p.font.color.rgb = C_BLUE_MAIN
p.space_after = Pt(8)

findings_s5 = [
    ("Persistent Stability Cluster", "Nordic nations like Norway (+1.35) and Switzerland maintain consistent green bands across all 28 years, proving heavy institutional inertia."),
    ("Historical Crisis Footprints", "Severe political crises appear as dark red horizontal bands—Nepal during the 1996–2006 conflict, and Zimbabwe during 2000–2008 hyperinflation (-1.85)."),
    ("Bimodal Polarity", "The global distribution is fundamentally polarized: high-income democracies hover around +1.0 to +1.4, while fragile states remain pinned below -0.5.")
]

for title, desc in findings_s5:
    p = tf_s5.add_paragraph()
    p.text = f"• {title}: "
    p.font.name = 'Calibri'
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = C_TEXT_DARK
    
    run = p.add_run()
    run.text = desc
    run.font.bold = False
    run.font.color.rgb = C_TEXT_MUTED
    p.space_after = Pt(8)

apply_slide_transition(s5, "wipe", "med")
s5_anim = []
if pic_s5:
    s5_anim.append([pic_s5.shape_id])
s5_anim.append([c_s5.shape_id, s_s5.shape_id, tb_s5.shape_id])
apply_slide_animations(s5, s5_anim)

set_speaker_notes(s5, 
    "Looking at the 28-year heatmap generated from our harmonized panel, you immediately see the structural polarity of "
    "global governance. Advanced economies in green maintain high stability regardless of minor business cycles. In contrast, "
    "developing nations exhibit sharp, volatile transitions between crisis and stabilization."
)

# =========================================================================
# SLIDE 6: Historical Reality Check: Nepal & USA Trajectories
# =========================================================================
s6 = prs.slides.add_slide(blank_layout)
apply_background(s6, C_LIGHT_BG)
add_header(s6, "05 | Empirical Validation", "Do Stability Scores Match Real Shocks? Yes.", "Overlaying known historical crisis events on the stability trajectories of Nepal and the United States.")

img_path_s6 = "generated_figures/figure_4_2_trend_analysis.png"
pic_s6 = None
if os.path.exists(img_path_s6):
    pic_s6 = s6.shapes.add_picture(img_path_s6, Inches(0.8), Inches(1.8), Inches(7.5), Inches(5.1))

c_s6, s_s6 = add_card(s6, 8.6, 1.8, 3.933, 5.1, C_WHITE_CARD, C_BORDER, C_EMERALD)
tb_s6 = s6.shapes.add_textbox(Inches(8.85), Inches(2.0), Inches(3.5), Inches(4.7))
tf_s6 = tb_s6.text_frame
tf_s6.word_wrap = True

p = tf_s6.paragraphs[0]
p.text = "GROUND-TRUTH VALIDATION"
p.font.name = 'Calibri'
p.font.size = Pt(11)
p.font.bold = True
p.font.color.rgb = C_EMERALD
p.space_after = Pt(8)

points_s6 = [
    ("Nepal Case Study", "The trajectory accurately tracks Nepal's 1996 insurgency onset, drops to -1.95 after the 2001 Royal Palace massacre, recovers upward after the 2008 Republic transition, and consolidates post-2015 constitution."),
    ("United States Trajectory", "Reflects clear institutional dips following the 9/11 attacks in 2001, the 2008 Financial Crisis, and intense political polarization during 2016–2020."),
    ("Validation Verdict", "The World Bank WGI metric genuinely tracks physical ground truth rather than noise, validating it as an authentic target variable for ML modeling.")
]

for title, desc in points_s6:
    p = tf_s6.add_paragraph()
    p.text = f"• {title}: "
    p.font.name = 'Calibri'
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = C_TEXT_DARK
    
    run = p.add_run()
    run.text = desc
    run.font.bold = False
    run.font.color.rgb = C_TEXT_MUTED
    p.space_after = Pt(8)

apply_slide_transition(s6, "push_left", "med")
s6_anim = []
if pic_s6:
    s6_anim.append([pic_s6.shape_id])
s6_anim.append([c_s6.shape_id, s_s6.shape_id, tb_s6.shape_id])
apply_slide_animations(s6, s6_anim)

set_speaker_notes(s6, 
    "A vital question in our defense was: does the World Bank stability metric reflect actual ground truth, or is it an "
    "abstract econometric construct? We validated this by overlaying known historical shocks on Nepal and the US. "
    "Every major crisis—from Nepal's 2001 Royal Palace massacre to the 2008 Great Financial Crisis—corresponds directly "
    "with downward inflections in the data."
)

# =========================================================================
# SLIDE 7: Statistical Reality: Correlation Matrix & Debugging
# =========================================================================
s7 = prs.slides.add_slide(blank_layout)
apply_background(s7, C_LIGHT_BG)
add_header(s7, "06 | Correlation Analysis", "A Panic Moment in Sprint 1, and the True Correlations", "How we debugged our early data mismatch and confirmed macroeconomic links.")

img_path_s7 = "generated_figures/figure_4_3_correlation_matrix.png"
pic_s7 = None
if os.path.exists(img_path_s7):
    pic_s7 = s7.shapes.add_picture(img_path_s7, Inches(0.8), Inches(1.8), Inches(6.0), Inches(5.1))

c_s7, s_s7 = add_card(s7, 7.1, 1.8, 5.433, 5.1, C_WHITE_CARD, C_BORDER, C_AMBER)
tb_s7 = s7.shapes.add_textbox(Inches(7.35), Inches(2.0), Inches(5.0), Inches(4.7))
tf_s7 = tb_s7.text_frame
tf_s7.word_wrap = True

p = tf_s7.paragraphs[0]
p.text = "THE SPRINT 1 DEBUGGING STORY"
p.font.name = 'Calibri'
p.font.size = Pt(11)
p.font.bold = True
p.font.color.rgb = C_AMBER
p.space_after = Pt(6)

p = tf_s7.add_paragraph()
p.text = "In week two, our raw join showed an alarming +0.12 positive correlation between inflation and stability! That contradicted all economic literature."
p.font.name = 'Calibri'
p.font.size = Pt(9.5)
p.font.color.rgb = C_TEXT_DARK
p.space_after = Pt(8)

p = tf_s7.add_paragraph()
p.text = "The Culprit & The Fix:\n" \
         "Advanced economies experienced moderate cyclical inflation during global boom years, while low-income states had sparse reporting. Once country codes were strictly ISO-aligned and panel normalization was applied, the true relationships emerged:"
p.font.name = 'Calibri'
p.font.size = Pt(9.5)
p.font.color.rgb = C_TEXT_MUTED
p.space_after = Pt(8)

corr_items = [
    ("GDP per Capita (r = +0.71)", "Strongest single positive stabilizing factor across all 41 states."),
    ("Unemployment Rate (r = -0.36)", "Clear negative drag; idle labor directly increases civic grievance."),
    ("Population Growth (r = -0.37)", "Negative relationship reflecting municipal capacity strain in developing nations."),
    ("Inflation Rate (r = -0.22)", "Confirmed negative correlation once panel alignment was restored.")
]

for title, desc in corr_items:
    p = tf_s7.add_paragraph()
    p.text = f"• {title}: "
    p.font.name = 'Calibri'
    p.font.size = Pt(9)
    p.font.bold = True
    p.font.color.rgb = C_BLUE_MAIN
    run = p.add_run()
    run.text = desc
    run.font.bold = False
    run.font.color.rgb = C_TEXT_MUTED

apply_slide_transition(s7, "wipe", "med")
s7_anim = []
if pic_s7:
    s7_anim.append([pic_s7.shape_id])
s7_anim.append([c_s7.shape_id, s_s7.shape_id, tb_s7.shape_id])
apply_slide_animations(s7, s7_anim)

set_speaker_notes(s7, 
    "During Sprint 1, we had an honest panic moment when raw joins showed a counter-intuitive positive correlation "
    "between inflation and stability. By investigating the data, we discovered high-income nations experiencing cyclical "
    "inflation during boom years masked developing nations' shocks. Once properly normalized, the real relationships emerged: "
    "+0.71 for GDP, -0.36 for unemployment, -0.37 for population growth, and -0.22 for inflation."
)

# =========================================================================
# SLIDE 8: Full-Stack Architecture & Workflow
# =========================================================================
s8 = prs.slides.add_slide(blank_layout)
apply_background(s8, C_LIGHT_BG)
add_header(s8, "07 | System Architecture", "Engineered for Speed: Native Django, Scikit-Learn & Chart.js", "A clean, four-layer architecture with sub-20ms inference and zero npm build overhead.")

img_path_s8a = "generated_figures/figure_3_1_architecture.png"
img_path_s8b = "generated_figures/figure_3_2_workflow.png"

pic_s8a = None
pic_s8b = None
if os.path.exists(img_path_s8a):
    pic_s8a = s8.shapes.add_picture(img_path_s8a, Inches(0.8), Inches(1.8), Inches(5.8), Inches(5.1))
if os.path.exists(img_path_s8b):
    pic_s8b = s8.shapes.add_picture(img_path_s8b, Inches(6.8), Inches(1.8), Inches(5.733), Inches(2.8))

c_s8, s_s8 = add_card(s8, 6.8, 4.8, 5.733, 2.1, C_WHITE_CARD, C_BORDER, C_BLUE_MAIN)
tb_s8 = s8.shapes.add_textbox(Inches(7.05), Inches(4.9), Inches(5.3), Inches(1.9))
tf_s8 = tb_s8.text_frame
tf_s8.word_wrap = True

p = tf_s8.paragraphs[0]
p.text = "ZERO-BLOAT PRODUCTION DESIGN"
p.font.name = 'Calibri'
p.font.size = Pt(10.5)
p.font.bold = True
p.font.color.rgb = C_BLUE_MAIN
p.space_after = Pt(4)

arch_bullets = [
    ("Native Django 5.x", "Eliminated complex Node.js build steps; HTML5 templates with Chart.js render instantly."),
    ("Pre-trained Pipeline", "Random Forest pipeline serialized with joblib; sub-20ms simulation latency."),
    ("Indexed Relational Schema", "SQLite3 with foreign-key cascades ensuring instant timeline queries.")
]

for title, desc in arch_bullets:
    p = tf_s8.add_paragraph()
    p.text = f"• {title}: "
    p.font.name = 'Calibri'
    p.font.size = Pt(9)
    p.font.bold = True
    p.font.color.rgb = C_TEXT_DARK
    run = p.add_run()
    run.text = desc
    run.font.bold = False
    run.font.color.rgb = C_TEXT_MUTED

apply_slide_transition(s8, "push_left", "med")
s8_anim = []
if pic_s8a:
    s8_anim.append([pic_s8a.shape_id])
if pic_s8b:
    s8_anim.append([pic_s8b.shape_id])
s8_anim.append([c_s8.shape_id, s_s8.shape_id, tb_s8.shape_id])
apply_slide_animations(s8, s8_anim)

set_speaker_notes(s8, 
    "For our software architecture, we deliberately chose an agile, no-bloat design. Rather than wrestling with heavy "
    "frontend build chains like Next.js, we coupled Django 5.x with Chart.js via CDN. Our serialized machine learning "
    "pipeline loads into memory once and delivers live predictions in less than 20 milliseconds."
)

# =========================================================================
# SLIDE 9: Feature Engineering: The Five Core Drivers
# =========================================================================
s9 = prs.slides.add_slide(blank_layout)
apply_background(s9, C_LIGHT_BG)
add_header(s9, "08 | Feature Engineering", "Why Yesterday's Stability Sets Today's Baseline", "Transforming raw time series into mathematically sound, interpretable regression features.")

feats_s9 = [
    ("1. stab_lag1 (1-Year Lagged Stability)", "Formula: Stability_{i, t-1}  |  The Institutional Anchor", "Political institutions exhibit enormous path dependency. Courts, police, and civil norms don't dissolve overnight. Lagged stability anchors the expected baseline, explaining ~82% of model variance. Dropping the first year per country avoids artificial zeros.", C_BLUE_MAIN),
    ("2. log_gdp (Log-Transformed GDP)", "Formula: log10(max(GDP, 100.0))  |  Normalizing Extreme Wealth", "GDP per capita spanned $900 to $85,000. An extra $500 transforms living standards in Nepal, but barely moves the needle in Norway. Converting to log10 captures diminishing marginal returns and prevents wealthy nations from distorting linear weights.", C_EMERALD),
    ("3. inf (Inflation Rate - CPI %)", "Scale: Raw Annual %  |  Direct Cost-of-Living Shock", "Kept in natural percentage units so that simulation sliders remain completely intuitive to analysts (e.g. setting inflation to 15% directly).", C_ROSE),
    ("4. unemp (Unemployment Rate %)", "Scale: Raw Labor Force %  |  Labor Market Exclusion", "Measures the share of the active workforce without formal jobs, tracking potential civic grievance and social dissatisfaction.", C_AMBER),
    ("5. pop_growth (Population Growth %)", "Scale: Annual YoY %  |  Demographic Pressure", "Captures demographic pressure on municipal infrastructure, education, and healthcare absorption in developing economies.", C_PURPLE)
]

s9_step_groups = []
# Group 1: Features 1 & 2 (Top row)
group1_ids = []
for i, idx in enumerate([0, 1]):
    title, form, desc, accent = feats_s9[idx]
    left = 0.8 + i * 5.95
    c, s = add_card(s9, left, 1.8, 5.75, 2.35, C_WHITE_CARD, C_BORDER, accent)
    tb = s9.shapes.add_textbox(Inches(left + 0.2), Inches(1.95), Inches(5.35), Inches(2.05))
    tf = tb.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = title
    p.font.name = 'Calibri'
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = accent
    p.space_after = Pt(2)
    
    p = tf.add_paragraph()
    p.text = form
    p.font.name = 'Calibri'
    p.font.size = Pt(8.5)
    p.font.bold = True
    p.font.color.rgb = C_TEXT_DARK
    p.space_after = Pt(4)
    
    p = tf.add_paragraph()
    p.text = desc
    p.font.name = 'Calibri'
    p.font.size = Pt(8.5)
    p.font.color.rgb = C_TEXT_MUTED
    
    group1_ids.extend([c.shape_id, s.shape_id, tb.shape_id])
s9_step_groups.append(group1_ids)

# Group 2: Features 3, 4, 5 (Bottom row)
group2_ids = []
for i, idx in enumerate([2, 3, 4]):
    title, form, desc, accent = feats_s9[idx]
    left = 0.8 + i * 3.95
    c, s = add_card(s9, left, 4.35, 3.8, 2.55, C_WHITE_CARD, C_BORDER, accent)
    tb = s9.shapes.add_textbox(Inches(left + 0.15), Inches(4.45), Inches(3.5), Inches(2.35))
    tf = tb.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = title
    p.font.name = 'Calibri'
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = accent
    p.space_after = Pt(2)
    
    p = tf.add_paragraph()
    p.text = form
    p.font.name = 'Calibri'
    p.font.size = Pt(8)
    p.font.bold = True
    p.font.color.rgb = C_TEXT_DARK
    p.space_after = Pt(4)
    
    p = tf.add_paragraph()
    p.text = desc
    p.font.name = 'Calibri'
    p.font.size = Pt(8)
    p.font.color.rgb = C_TEXT_MUTED
    
    group2_ids.extend([c.shape_id, s.shape_id, tb.shape_id])
s9_step_groups.append(group2_ids)

apply_slide_transition(s9, "push_left", "med")
apply_slide_animations(s9, s9_step_groups)

set_speaker_notes(s9, 
    "Our feature engineering was intentionally compact and interpretable. The single most crucial decision was creating "
    "the 1-year lagged stability feature. Political systems possess massive institutional inertia. Adding lag prevents "
    "the model from treating a country as a blank slate every January, providing an anchor that explains 82% of variance."
)

# =========================================================================
# SLIDE 10: Validation Methodology: Preventing Data Leakage
# =========================================================================
s10 = prs.slides.add_slide(blank_layout)
apply_background(s10, C_LIGHT_BG)
add_header(s10, "09 | Validation Methodology", "Why We Rejected Random 80/20 Splits (No Cheating!)", "Enforcing strict temporal out-of-sample testing to simulate real-world forecasting.")

# Card Left: The Flawed Way (Random Split)
c_s10_l, s_s10_l = add_card(s10, 0.8, 1.8, 5.7, 5.1, RGBColor(254, 242, 242), RGBColor(254, 202, 202), C_ROSE)
tb_s10_l = s10.shapes.add_textbox(Inches(1.05), Inches(2.0), Inches(5.2), Inches(4.7))
tf_s10_l = tb_s10_l.text_frame
tf_s10_l.word_wrap = True

p = tf_s10_l.paragraphs[0]
p.text = "THE FLAWED WAY: RANDOM 80/20 SPLIT"
p.font.name = 'Calibri'
p.font.size = Pt(11)
p.font.bold = True
p.font.color.rgb = C_ROSE
p.space_after = Pt(8)

flawed_points = [
    ("Data Leakage Hazard", "Random train_test_split mixes time indiscriminately. The algorithm might use 2018 to predict 2017, which is physically impossible in live forecasting."),
    ("Spurious Overfitting", "Random splitting allows models to memorize country-specific constants rather than learning actual economic relationships."),
    ("False Confidence", "Often produces artificially inflated R² > 0.999 on benchmarks that collapse completely when deployed in the real world.")
]
for title, desc in flawed_points:
    p = tf_s10_l.add_paragraph()
    p.text = f"✕ {title}: "
    p.font.name = 'Calibri'
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = C_ROSE
    run = p.add_run()
    run.text = desc
    run.font.bold = False
    run.font.color.rgb = C_TEXT_DARK
    p.space_after = Pt(6)

# Card Right: The PoliScope Way (Strict Temporal Split)
c_s10_r, s_s10_r = add_card(s10, 6.8, 1.8, 5.733, 5.1, RGBColor(240, 253, 244), RGBColor(187, 247, 208), C_EMERALD)
tb_s10_r = s10.shapes.add_textbox(Inches(7.05), Inches(2.0), Inches(5.2), Inches(4.7))
tf_s10_r = tb_s10_r.text_frame
tf_s10_r.word_wrap = True

p = tf_s10_r.paragraphs[0]
p.text = "THE POLISCOPE WAY: STRICT TEMPORAL SPLIT"
p.font.name = 'Calibri'
p.font.size = Pt(11)
p.font.bold = True
p.font.color.rgb = C_EMERALD
p.space_after = Pt(8)

rigor_points = [
    ("Training Set (1996–2019)", "962 observations representing historical baseline economic cycles before the COVID-19 pandemic."),
    ("Test Set (2020–2024)", "285 out-of-sample observations representing the most turbulent period in recent history (pandemic, supply chains, 2022 inflation waves)."),
    ("True Generalization", "Evaluates whether models trained on pre-pandemic realities can accurately forecast through unprecedented global shocks.")
]
for title, desc in rigor_points:
    p = tf_s10_r.add_paragraph()
    p.text = f"✓ {title}: "
    p.font.name = 'Calibri'
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = C_EMERALD
    run = p.add_run()
    run.text = desc
    run.font.bold = False
    run.font.color.rgb = C_TEXT_DARK
    p.space_after = Pt(6)

apply_slide_transition(s10, "wipe", "med")
apply_slide_animations(s10, [
    [c_s10_l.shape_id, s_s10_l.shape_id, tb_s10_l.shape_id],
    [c_s10_r.shape_id, s_s10_r.shape_id, tb_s10_r.shape_id]
])

set_speaker_notes(s10, 
    "One of our core academic contributions is strict validation methodology. Many student projects use a simple "
    "random train_test_split. In panel time series, that is cheating—it uses the future to predict the past. "
    "We strictly partitioned data temporally: 1996–2019 for training, and 2020–2024 strictly held out for testing. "
    "This tested our models against the true shock of COVID-19 and the 2022 inflation wave."
)

# =========================================================================
# SLIDE 11: Empirical Model Benchmarking
# =========================================================================
s11 = prs.slides.add_slide(blank_layout)
apply_background(s11, C_LIGHT_BG)
add_header(s11, "10 | Model Benchmarking", "Comparing Regression Models on Unseen Post-2020 Data", "Quantitative evaluation of Linear Regression, Random Forest, and Gradient Boosting.")

# Step 1: Table Shape
rows, cols = 4, 5
table_shape = s11.shapes.add_table(rows, cols, Inches(0.8), Inches(1.8), Inches(11.733), Inches(2.2))
tbl = table_shape.table
tbl.columns[0].width = Inches(3.5)
tbl.columns[1].width = Inches(1.8)
tbl.columns[2].width = Inches(1.8)
tbl.columns[3].width = Inches(1.8)
tbl.columns[4].width = Inches(2.833)

headers_s11 = ["Model Architecture", "Test R²", "MAE", "RMSE", "Production Decision"]
models_s11 = [
    ["Linear Regression (Baseline)", "0.9856", "0.0612", "0.0984", "Baseline Benchmark"],
    ["Random Forest Regressor", "0.9918", "0.0484", "0.0826", "DEPLOYED TO PRODUCTION ★"],
    ["Gradient Boosting Regressor", "0.9918", "0.0439", "0.0827", "Benchmark Challenger"]
]

for col_idx, h_text in enumerate(headers_s11):
    cell = tbl.cell(0, col_idx)
    cell.text = h_text
    cell.fill.solid()
    cell.fill.fore_color.rgb = C_DARK_BG
    p = cell.text_frame.paragraphs[0]
    p.font.name = 'Calibri'
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = C_WHITE

for row_idx, row_data in enumerate(models_s11, start=1):
    for col_idx, val in enumerate(row_data):
        cell = tbl.cell(row_idx, col_idx)
        cell.text = val
        cell.fill.solid()
        if row_idx == 2:
            cell.fill.fore_color.rgb = RGBColor(240, 253, 244) # highlight winner
        else:
            cell.fill.fore_color.rgb = C_WHITE
        p = cell.text_frame.paragraphs[0]
        p.font.name = 'Calibri'
        p.font.size = Pt(9.5)
        if row_idx == 2:
            p.font.bold = True
            p.font.color.rgb = C_EMERALD if col_idx > 0 else C_TEXT_DARK
        else:
            p.font.color.rgb = C_TEXT_DARK

# Step 2: Comparison Rationale Cards
c_s11_l, s_s11_l = add_card(s11, 0.8, 4.3, 5.7, 2.6, C_WHITE_CARD, C_BORDER, C_AMBER)
tb_s11_l = s11.shapes.add_textbox(Inches(1.05), Inches(4.45), Inches(5.2), Inches(2.3))
tf_s11_l = tb_s11_l.text_frame
tf_s11_l.word_wrap = True
p = tf_s11_l.paragraphs[0]
p.text = "WHY LINEAR REGRESSION FELL SHORT"
p.font.name = 'Calibri'
p.font.size = Pt(10.5)
p.font.bold = True
p.font.color.rgb = C_AMBER
p.space_after = Pt(4)
p = tf_s11_l.add_paragraph()
p.text = "Linear regression assumes constant sensitivity across all economic ranges. In reality, moving inflation from 2% to 4% has negligible political effect, but jumping from 15% to 40% causes institutional collapse. Linear models cannot capture this non-linear tipping point."
p.font.name = 'Calibri'
p.font.size = Pt(9)
p.font.color.rgb = C_TEXT_MUTED

c_s11_r, s_s11_r = add_card(s11, 6.8, 4.3, 5.733, 2.6, C_WHITE_CARD, C_BORDER, C_EMERALD)
tb_s11_r = s11.shapes.add_textbox(Inches(7.05), Inches(4.45), Inches(5.2), Inches(2.3))
tf_s11_r = tb_s11_r.text_frame
tf_s11_r.word_wrap = True
p = tf_s11_r.paragraphs[0]
p.text = "WHY RANDOM FOREST WON DEPLOYMENT"
p.font.name = 'Calibri'
p.font.size = Pt(10.5)
p.font.bold = True
p.font.color.rgb = C_EMERALD
p.space_after = Pt(4)
p = tf_s11_r.add_paragraph()
p.text = "While Gradient Boosting had slightly lower MAE (0.0439 vs 0.0484), Random Forest demonstrated superior robustness against extreme edge-case inputs when users move sliders violently in the live dashboard, preventing runaway extrapolation."
p.font.name = 'Calibri'
p.font.size = Pt(9)
p.font.color.rgb = C_TEXT_MUTED

apply_slide_transition(s11, "push_left", "med")
apply_slide_animations(s11, [
    [table_shape.shape_id],
    [c_s11_l.shape_id, s_s11_l.shape_id, tb_s11_l.shape_id, c_s11_r.shape_id, s_s11_r.shape_id, tb_s11_r.shape_id]
])

set_speaker_notes(s11, 
    "Here are the quantitative results on unseen post-2020 data. Both Random Forest and Gradient Boosting achieved an "
    "outstanding R² of 0.9918. We chose Random Forest for our production deployment because tree bagging handles "
    "extreme user slider adjustments more gracefully than gradient boosting, preventing runaway out-of-domain extrapolation."
)

# =========================================================================
# SLIDE 12: Residual Analysis & Feature Importance Breakdown
# =========================================================================
s12 = prs.slides.add_slide(blank_layout)
apply_background(s12, C_LIGHT_BG)
add_header(s12, "11 | Model Diagnostics", "Residual Analysis and Feature Importance Breakdown", "Confirming unbiased calibration across risk bands and quantifying feature weights.")

img_path_s12a = "generated_figures/figure_4_11_actual_vs_predicted.png"
img_path_s12b = "generated_figures/figure_4_12_feature_importance.png"

pic_s12a = None
pic_s12b = None
if os.path.exists(img_path_s12a):
    pic_s12a = s12.shapes.add_picture(img_path_s12a, Inches(0.8), Inches(1.8), Inches(5.8), Inches(5.1))
if os.path.exists(img_path_s12b):
    pic_s12b = s12.shapes.add_picture(img_path_s12b, Inches(6.8), Inches(1.8), Inches(5.733), Inches(2.8))

c_s12, s_s12 = add_card(s12, 6.8, 4.8, 5.733, 2.1, C_WHITE_CARD, C_BORDER, C_BLUE_MAIN)
tb_s12 = s12.shapes.add_textbox(Inches(7.05), Inches(4.9), Inches(5.3), Inches(1.9))
tf_s12 = tb_s12.text_frame
tf_s12.word_wrap = True

p = tf_s12.paragraphs[0]
p.text = "DIAGNOSTIC VERIFICATION"
p.font.name = 'Calibri'
p.font.size = Pt(10.5)
p.font.bold = True
p.font.color.rgb = C_BLUE_MAIN
p.space_after = Pt(4)

diag_points = [
    ("45-Degree Calibration", "The residual plot shows tight adherence along the 45-degree line across both negative (fragile) and positive (stable) regimes."),
    ("Feature Importance Hierarchy", "stab_lag1 explains ~82% of variance, log_gdp accounts for ~9%, followed by unemp (4%), inf (3%), and pop_growth (2%)."),
    ("Absence of Heteroscedasticity", "Errors remain homoscedastic with zero systematic divergence at extreme values.")
]
for title, desc in diag_points:
    p = tf_s12.add_paragraph()
    p.text = f"• {title}: "
    p.font.name = 'Calibri'
    p.font.size = Pt(9)
    p.font.bold = True
    p.font.color.rgb = C_TEXT_DARK
    run = p.add_run()
    run.text = desc
    run.font.bold = False
    run.font.color.rgb = C_TEXT_MUTED

apply_slide_transition(s12, "push_left", "med")
s12_anim = []
if pic_s12a:
    s12_anim.append([pic_s12a.shape_id])
if pic_s12b:
    s12_anim.append([pic_s12b.shape_id])
s12_anim.append([c_s12.shape_id, s_s12.shape_id, tb_s12.shape_id])
apply_slide_animations(s12, s12_anim)

set_speaker_notes(s12, 
    "Looking at model diagnostics: the 45-degree actual vs predicted plot confirms consistent accuracy without "
    "heteroscedasticity across both fragile and stable nations. Feature importance confirms our theoretical intuition: "
    "lagged stability anchors 82% of the variance, with log GDP per capita contributing 9% as the primary economic modifier."
)

# =========================================================================
# SLIDE 13: Web Platform Overview (Dashboard & Country Dossier)
# =========================================================================
s13 = prs.slides.add_slide(blank_layout)
apply_background(s13, C_LIGHT_BG)
add_header(s13, "12 | Web Platform", "PoliScope in Action: Global Overview & Country Dossiers", "Turning trained models into an accessible, institutional-grade analytical dashboard.")

img_path_s13a = "docs/assets/dashboard_hero.png"
img_path_s13b = "docs/assets/explorer_hero.png"

pic_s13a = None
pic_s13b = None
if os.path.exists(img_path_s13a):
    pic_s13a = s13.shapes.add_picture(img_path_s13a, Inches(0.8), Inches(1.8), Inches(5.8), Inches(5.1))
if os.path.exists(img_path_s13b):
    pic_s13b = s13.shapes.add_picture(img_path_s13b, Inches(6.8), Inches(1.8), Inches(5.733), Inches(2.8))

c_s13, s_s13 = add_card(s13, 6.8, 4.8, 5.733, 2.1, C_WHITE_CARD, C_BORDER, C_EMERALD)
tb_s13 = s13.shapes.add_textbox(Inches(7.05), Inches(4.9), Inches(5.3), Inches(1.9))
tf_s13 = tb_s13.text_frame
tf_s13.word_wrap = True

p = tf_s13.paragraphs[0]
p.text = "CORE USER CAPABILITIES"
p.font.name = 'Calibri'
p.font.size = Pt(10.5)
p.font.bold = True
p.font.color.rgb = C_EMERALD
p.space_after = Pt(4)

p = tf_s13.add_paragraph()
p.text = "• Global Dashboard: Instant macro KPI cards, top 5 most stable vs vulnerable sovereign states, and regional distribution averages.\n" \
         "• Country Dossier: 28-year interactive timelines with historical crisis markers (e.g. Nepal 2001, US 2008) synchronized to GDP, inflation, and unemployment."
p.font.name = 'Calibri'
p.font.size = Pt(9)
p.font.color.rgb = C_TEXT_DARK

apply_slide_transition(s13, "push_left", "med")
s13_anim = []
if pic_s13a:
    s13_anim.append([pic_s13a.shape_id])
if pic_s13b:
    s13_anim.append([pic_s13b.shape_id])
s13_anim.append([c_s13.shape_id, s_s13.shape_id, tb_s13.shape_id])
apply_slide_animations(s13, s13_anim)

set_speaker_notes(s13, 
    "Now let's examine the web platform. Rather than leaving models inside Jupyter Notebooks, we built an accessible "
    "Django interface. Users can inspect global KPI averages or drill down into country dossiers where 28 years of "
    "synchronized economic indicators and historical crisis events are rendered interactively."
)

# =========================================================================
# SLIDE 14: The "What-If" Stress-Testing Simulation Engine
# =========================================================================
s14 = prs.slides.add_slide(blank_layout)
apply_background(s14, C_LIGHT_BG)
add_header(s14, "13 | Flagship Innovation", "The What-If Engine: Stress-Testing Any Economy Live", "Moving sliders to simulate inflation shocks, recessions, and demographic strain in real time.")

img_path_s14 = "docs/assets/compare_hero.png"
pic_s14 = None
if os.path.exists(img_path_s14):
    pic_s14 = s14.shapes.add_picture(img_path_s14, Inches(0.8), Inches(1.8), Inches(6.8), Inches(5.1))

c_s14, s_s14 = add_card(s14, 7.8, 1.8, 4.733, 5.1, C_WHITE_CARD, C_BORDER, C_ROSE)
tb_s14 = s14.shapes.add_textbox(Inches(8.05), Inches(2.0), Inches(4.3), Inches(4.7))
tf_s14 = tb_s14.text_frame
tf_s14.word_wrap = True

p = tf_s14.paragraphs[0]
p.text = "LIVE STRESS-TESTING MECHANISM"
p.font.name = 'Calibri'
p.font.size = Pt(11)
p.font.bold = True
p.font.color.rgb = C_ROSE
p.space_after = Pt(8)

sim_steps = [
    ("Step 1: Baseline Selection", "User selects any country (e.g. Nepal, current stability -0.18). Baseline values load automatically."),
    ("Step 2: Interactive Shocks", "User moves intuitive sliders: e.g. spike inflation from 5.4% to 15.0%, and raise unemployment to 12.0%."),
    ("Step 3: Sub-20ms Inference", "An AJAX request queries random_forest_regressor.pkl, returning the forecast in under 20 milliseconds."),
    ("Step 4: Actionable Risk Delta", "The UI displays: 'Predicted Stability: -0.32 (Shift: -0.14)'. A dynamic gauge updates from Mild to Elevated Risk.")
]
for title, desc in sim_steps:
    p = tf_s14.add_paragraph()
    p.text = f"• {title}: "
    p.font.name = 'Calibri'
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = C_TEXT_DARK
    run = p.add_run()
    run.text = desc
    run.font.bold = False
    run.font.color.rgb = C_TEXT_MUTED
    p.space_after = Pt(6)

apply_slide_transition(s14, "wipe", "med")
s14_anim = []
if pic_s14:
    s14_anim.append([pic_s14.shape_id])
s14_anim.append([c_s14.shape_id, s_s14.shape_id, tb_s14.shape_id])
apply_slide_animations(s14, s14_anim)

set_speaker_notes(s14, 
    "Our flagship innovation is the 'What-If' Simulation Engine. Analysts can select a nation like Nepal, push inflation "
    "from 5% to 15%, and immediately see the predicted stability delta (-0.14) in under 20 milliseconds. This enables policy "
    "analysts to simulate economic stress scenarios before real-world shocks occur."
)

# =========================================================================
# SLIDE 15: Comparative Intelligence & Beeswarm Distribution
# =========================================================================
s15 = prs.slides.add_slide(blank_layout)
apply_background(s15, C_LIGHT_BG)
add_header(s15, "14 | Comparative Intelligence", "Cross-Country Benchmarking & Beeswarm Spectrum", "Comparing sovereign profiles across normalized multi-dimensional radar polygons.")

img_path_s15 = "docs/assets/beeswarm_spectrum.png"
pic_s15 = None
if os.path.exists(img_path_s15):
    pic_s15 = s15.shapes.add_picture(img_path_s15, Inches(0.8), Inches(1.8), Inches(6.8), Inches(5.1))

c_s15, s_s15 = add_card(s15, 7.8, 1.8, 4.733, 5.1, C_WHITE_CARD, C_BORDER, C_PURPLE)
tb_s15 = s15.shapes.add_textbox(Inches(8.05), Inches(2.0), Inches(4.3), Inches(4.7))
tf_s15 = tb_s15.text_frame
tf_s15.word_wrap = True

p = tf_s15.paragraphs[0]
p.text = "BENCHMARKING CAPABILITIES"
p.font.name = 'Calibri'
p.font.size = Pt(11)
p.font.bold = True
p.font.color.rgb = C_PURPLE
p.space_after = Pt(8)

comp_points = [
    ("Beeswarm Spectrum", "Displays all 41 sovereign states along a single continuous stability axis, revealing clear regional density clusters."),
    ("Multi-Dimensional Radar Polygons", "Overlays normalized indicators (GDP, price stability, employment, demographics) to benchmark structural advantages."),
    ("Institutional Peer Grouping", "Enables analysts to discover unexpected economic peers—such as comparing Nepal's resilience trajectory against regional South Asian neighbors.")
]
for title, desc in comp_points:
    p = tf_s15.add_paragraph()
    p.text = f"• {title}: "
    p.font.name = 'Calibri'
    p.font.size = Pt(9.5)
    p.font.bold = True
    p.font.color.rgb = C_TEXT_DARK
    run = p.add_run()
    run.text = desc
    run.font.bold = False
    run.font.color.rgb = C_TEXT_MUTED
    p.space_after = Pt(8)

apply_slide_transition(s15, "push_left", "med")
s15_anim = []
if pic_s15:
    s15_anim.append([pic_s15.shape_id])
s15_anim.append([c_s15.shape_id, s_s15.shape_id, tb_s15.shape_id])
apply_slide_animations(s15, s15_anim)

set_speaker_notes(s15, 
    "Beyond single-country analysis, PoliScope offers comparative intelligence. The beeswarm spectrum plots all 41 "
    "countries simultaneously, revealing structural clusters, while multi-dimensional radar polygons allow direct peer "
    "benchmarking across wealth, price stability, employment, and demographic balance."
)

# =========================================================================
# SLIDE 16: Verification & Testing Suite
# =========================================================================
s16 = prs.slides.add_slide(blank_layout)
apply_background(s16, C_LIGHT_BG)
add_header(s16, "15 | Software Quality Assurance", "Rock-Solid Reliability: 100% Test Pass & 18ms Latency", "Validating system functionality across unit tests, edge cases, and continuous load.")

# Table shape for QA
rows, cols = 5, 5
table_s16 = s16.shapes.add_table(rows, cols, Inches(0.8), Inches(1.8), Inches(11.733), Inches(2.6))
tbl16 = table_s16.table
tbl16.columns[0].width = Inches(1.8)
tbl16.columns[1].width = Inches(2.8)
tbl16.columns[2].width = Inches(3.2)
tbl16.columns[3].width = Inches(2.6)
tbl16.columns[4].width = Inches(1.333)

headers_s16 = ["Suite ID", "Component Tested", "Input / Scenario", "Observed Outcome", "Status"]
cases_s16 = [
    ["TC-01", "Database Data Seeding", "CLI command 'seed_demo_data'", "Seeded 41 countries & 1,247 records cleanly", "PASS ✓"],
    ["TC-02", "Country Timeline View", "GET /explorer/NPL/", "Rendered 28-yr chart with 4 crisis markers", "PASS ✓"],
    ["TC-03", "Simulation API Engine", "POST /api/simulate/ (extreme inputs)", "Returned bounded prediction in 18ms", "PASS ✓"],
    ["TC-04", "Missing Data Edge Case", "Simulate year with missing indicators", "Graceful forward-fill fallback with 0 crash", "PASS ✓"]
]

for col_idx, h_text in enumerate(headers_s16):
    cell = tbl16.cell(0, col_idx)
    cell.text = h_text
    cell.fill.solid()
    cell.fill.fore_color.rgb = C_DARK_BG
    p = cell.text_frame.paragraphs[0]
    p.font.name = 'Calibri'
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = C_WHITE

for row_idx, row_data in enumerate(cases_s16, start=1):
    for col_idx, val in enumerate(row_data):
        cell = tbl16.cell(row_idx, col_idx)
        cell.text = val
        cell.fill.solid()
        cell.fill.fore_color.rgb = RGBColor(240, 253, 244) if col_idx == 4 else C_WHITE
        p = cell.text_frame.paragraphs[0]
        p.font.name = 'Calibri'
        p.font.size = Pt(9)
        if col_idx == 4:
            p.font.bold = True
            p.font.color.rgb = C_EMERALD
        else:
            p.font.color.rgb = C_TEXT_DARK

# Bottom Stat Chips
s16_stat1 = add_stat_box(s16, 0.8, 4.65, 3.6, 2.25, "100%", "Test Pass Rate", "Automated Django test runner", C_EMERALD)
s16_stat2 = add_stat_box(s16, 4.8, 4.65, 3.6, 2.25, "18 ms", "Inference Latency", "Sub-second live UI responsiveness", C_BLUE_MAIN)
s16_stat3 = add_stat_box(s16, 8.8, 4.65, 3.733, 2.25, "0 Errors", "Foreign-Key Discrepancies", "Strict relational integrity verified", C_AMBER)

apply_slide_transition(s16, "push_left", "med")
apply_slide_animations(s16, [
    [table_s16.shape_id],
    s16_stat1 + s16_stat2 + s16_stat3
])

set_speaker_notes(s16, 
    "Software quality assurance was paramount. We authored dedicated unit tests for data seeding, API latency, "
    "and edge-case handling. All tests passed with 100% success rate, and live simulation response times averaged "
    "just 18 milliseconds, ensuring instant UI feedback."
)

# =========================================================================
# SLIDE 17: Academic Candor: Limitations We Acknowledge
# =========================================================================
s17 = prs.slides.add_slide(blank_layout)
apply_background(s17, C_LIGHT_BG)
add_header(s17, "16 | Academic Candor", "Four Real-World Limitations We Must Acknowledge", "Being completely candid about data boundaries, model assumptions, and scope.")

limits_s17 = [
    ("1. Annual Data Reporting Lag", "World Bank Reporting Latency", "World Bank WGI scores are published annually with a 9-12 month delay. PoliScope is engineered for medium-term structural sovereign risk analysis, not for day-to-day tactical flash crises.", C_AMBER),
    ("2. Macroeconomic Exclusivity", "Non-Economic Drivers Omitted", "Our models rely exclusively on economic and demographic indicators. In reality, state stability is also shaped by election litigation, coups, and geopolitical wars not captured in economic tables.", C_ROSE),
    ("3. Sample Boundaries", "41 Complete Sovereign Nations", "To maintain a clean, balanced longitudinal panel without massive missing-value gaps, our sample focused on 41 nations. Expanding to 200+ territories will require advanced imputation.", C_BLUE_MAIN),
    ("4. Correlation vs. Causation", "Predictive Association, Not Proof", "Machine learning discovers strong predictive patterns, but cannot prove that lowering inflation directly causes institutional stability without counterfactual econometric instruments.", C_PURPLE)
]

s17_step_groups = []
# Group 1: 0 & 1
g1_ids = []
for i, idx in enumerate([0, 1]):
    title, tag, desc, accent = limits_s17[idx]
    left = 0.8 + i * 5.95
    c, s = add_card(s17, left, 1.8, 5.75, 2.4, C_WHITE_CARD, C_BORDER, accent)
    tb = s17.shapes.add_textbox(Inches(left + 0.2), Inches(1.95), Inches(5.35), Inches(2.1))
    tf = tb.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = tag.upper()
    p.font.name = 'Calibri'
    p.font.size = Pt(8.5)
    p.font.bold = True
    p.font.color.rgb = accent
    p.space_after = Pt(2)
    
    p = tf.add_paragraph()
    p.text = title
    p.font.name = 'Calibri'
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = C_TEXT_DARK
    p.space_after = Pt(4)
    
    p = tf.add_paragraph()
    p.text = desc
    p.font.name = 'Calibri'
    p.font.size = Pt(8.5)
    p.font.color.rgb = C_TEXT_MUTED
    g1_ids.extend([c.shape_id, s.shape_id, tb.shape_id])
s17_step_groups.append(g1_ids)

# Group 2: 2 & 3
g2_ids = []
for i, idx in enumerate([2, 3]):
    title, tag, desc, accent = limits_s17[idx]
    left = 0.8 + i * 5.95
    c, s = add_card(s17, left, 4.4, 5.75, 2.5, C_WHITE_CARD, C_BORDER, accent)
    tb = s17.shapes.add_textbox(Inches(left + 0.2), Inches(4.55), Inches(5.35), Inches(2.2))
    tf = tb.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = tag.upper()
    p.font.name = 'Calibri'
    p.font.size = Pt(8.5)
    p.font.bold = True
    p.font.color.rgb = accent
    p.space_after = Pt(2)
    
    p = tf.add_paragraph()
    p.text = title
    p.font.name = 'Calibri'
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = C_TEXT_DARK
    p.space_after = Pt(4)
    
    p = tf.add_paragraph()
    p.text = desc
    p.font.name = 'Calibri'
    p.font.size = Pt(8.5)
    p.font.color.rgb = C_TEXT_MUTED
    g2_ids.extend([c.shape_id, s.shape_id, tb.shape_id])
s17_step_groups.append(g2_ids)

apply_slide_transition(s17, "push_left", "med")
apply_slide_animations(s17, s17_step_groups)

set_speaker_notes(s17, 
    "In any rigorous academic thesis, acknowledging limitations is essential. First, annual data reporting lag means "
    "PoliScope is a structural risk tool, not a daily tactical crisis monitor. Second, non-economic shocks like coups or "
    "foreign wars occur outside economic balance sheets. Third, our panel covers 41 sovereign states. And fourth, machine "
    "learning identifies predictive association, not strict econometrical causation."
)

# =========================================================================
# SLIDE 18: Future Engineering Vision
# =========================================================================
s18 = prs.slides.add_slide(blank_layout)
apply_background(s18, C_LIGHT_BG)
add_header(s18, "17 | Future Vision", "Taking PoliScope Further: Real-Time Feeds, NLP & Transformers", "Actionable engineering avenues to expand PoliScope into an automated intelligence suite.")

roadmap_s18 = [
    ("1. High-Frequency Conflict Feeds", "ACLED & GDELT Event Streams", "Connect PoliScope to daily protest, riot, and strike feeds (ACLED/GDELT) to bridge the gap between annual structural forecasts and live flash events.", C_BLUE_MAIN),
    ("2. NLP Political Sentiment Index", "LLM-Powered News Wire Scraping", "Deploy Large Language Models to analyze daily international news wires and parliamentary debates, generating a dynamic weekly sentiment metric.", C_EMERALD),
    ("3. Sequence-Based Deep Learning", "Temporal Fusion Transformers (TFT)", "Implement deep sequence models like Temporal Fusion Transformers to capture multi-year cyclical dependencies and regional crisis contagion.", C_AMBER),
    ("4. Global 200+ Territory Scaling", "Iterative Matrix Factorization", "Deploy soft-imputation algorithms to fill missing World Bank reporting gaps, expanding coverage to all developing and post-conflict nations.", C_PURPLE)
]

s18_step_groups = []
# Group 1: 0 & 1
g1_ids = []
for i, idx in enumerate([0, 1]):
    title, tag, desc, accent = roadmap_s18[idx]
    left = 0.8 + i * 5.95
    c, s = add_card(s18, left, 1.8, 5.75, 2.4, C_WHITE_CARD, C_BORDER, accent)
    tb = s18.shapes.add_textbox(Inches(left + 0.2), Inches(1.95), Inches(5.35), Inches(2.1))
    tf = tb.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = tag.upper()
    p.font.name = 'Calibri'
    p.font.size = Pt(8.5)
    p.font.bold = True
    p.font.color.rgb = accent
    p.space_after = Pt(2)
    
    p = tf.add_paragraph()
    p.text = title
    p.font.name = 'Calibri'
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = C_TEXT_DARK
    p.space_after = Pt(4)
    
    p = tf.add_paragraph()
    p.text = desc
    p.font.name = 'Calibri'
    p.font.size = Pt(8.5)
    p.font.color.rgb = C_TEXT_MUTED
    g1_ids.extend([c.shape_id, s.shape_id, tb.shape_id])
s18_step_groups.append(g1_ids)

# Group 2: 2 & 3
g2_ids = []
for i, idx in enumerate([2, 3]):
    title, tag, desc, accent = roadmap_s18[idx]
    left = 0.8 + i * 5.95
    c, s = add_card(s18, left, 4.4, 5.75, 2.5, C_WHITE_CARD, C_BORDER, accent)
    tb = s18.shapes.add_textbox(Inches(left + 0.2), Inches(4.55), Inches(5.35), Inches(2.2))
    tf = tb.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = tag.upper()
    p.font.name = 'Calibri'
    p.font.size = Pt(8.5)
    p.font.bold = True
    p.font.color.rgb = accent
    p.space_after = Pt(2)
    
    p = tf.add_paragraph()
    p.text = title
    p.font.name = 'Calibri'
    p.font.size = Pt(11)
    p.font.bold = True
    p.font.color.rgb = C_TEXT_DARK
    p.space_after = Pt(4)
    
    p = tf.add_paragraph()
    p.text = desc
    p.font.name = 'Calibri'
    p.font.size = Pt(8.5)
    p.font.color.rgb = C_TEXT_MUTED
    g2_ids.extend([c.shape_id, s.shape_id, tb.shape_id])
s18_step_groups.append(g2_ids)

apply_slide_transition(s18, "push_left", "med")
apply_slide_animations(s18, s18_step_groups)

set_speaker_notes(s18, 
    "Looking forward, PoliScope establishes a foundation that can expand in four practical directions: ingesting daily "
    "event feeds from ACLED, using LLMs for news sentiment scoring, experimenting with Temporal Fusion Transformers, "
    "and expanding imputation to scale across all 200+ sovereign territories worldwide."
)

# =========================================================================
# SLIDE 19: Executive Summary & Core Takeaways (Dark Theme)
# =========================================================================
s19 = prs.slides.add_slide(blank_layout)
apply_background(s19, C_DARK_BG)

tb19 = s19.shapes.add_textbox(Inches(0.8), Inches(0.8), Inches(11.733), Inches(1.2))
tf19 = tb19.text_frame
tf19.word_wrap = True

p = tf19.paragraphs[0]
p.text = "18 | EXECUTIVE SUMMARY"
p.font.name = 'Calibri'
p.font.size = Pt(10)
p.font.bold = True
p.font.color.rgb = C_BLUE_LIGHT
p.space_after = Pt(2)

p = tf19.add_paragraph()
p.text = "PoliScope: Four Definitive Accomplishments"
p.font.name = 'Calibri'
p.font.size = Pt(22)
p.font.bold = True
p.font.color.rgb = C_WHITE

takeaways_s19 = [
    ("1,247 Harmonized Panel Records", "Constructed a clean, 28-year longitudinal panel spanning 41 sovereign states with zero foreign-key discrepancies.", C_BLUE_MAIN),
    ("0.9918 R² on Post-2020 Data", "Enforced strict temporal testing on out-of-sample pandemic years, proving that lagged stability and non-linear economic features forecast risk accurately.", C_EMERALD),
    ("Sub-20ms Interactive Web Platform", "Delivered a lightweight, responsive Django application with the live 'What-If' stress-testing simulation engine.", C_AMBER),
    ("Honest, Replicable Science", "Grounded in political economy theory, verified against real historical shocks (Nepal & USA), and accompanied by comprehensive documentation.", C_PURPLE)
]

s19_step_groups = []
# Group 1: 0 & 1
g1_ids = []
for i, idx in enumerate([0, 1]):
    title, desc, accent = takeaways_s19[idx]
    left = 0.8 + i * 5.95
    c, s = add_card(s19, left, 2.2, 5.75, 2.2, C_DARK_CARD, C_BORDER_DARK, accent)
    tb = s19.shapes.add_textbox(Inches(left + 0.2), Inches(2.35), Inches(5.35), Inches(1.9))
    tf = tb.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = title
    p.font.name = 'Calibri'
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = C_WHITE
    p.space_after = Pt(6)
    
    p = tf.add_paragraph()
    p.text = desc
    p.font.name = 'Calibri'
    p.font.size = Pt(9.5)
    p.font.color.rgb = RGBColor(148, 163, 184)
    g1_ids.extend([c.shape_id, s.shape_id, tb.shape_id])
s19_step_groups.append(g1_ids)

# Group 2: 2 & 3
g2_ids = []
for i, idx in enumerate([2, 3]):
    title, desc, accent = takeaways_s19[idx]
    left = 0.8 + i * 5.95
    c, s = add_card(s19, left, 4.65, 5.75, 2.2, C_DARK_CARD, C_BORDER_DARK, accent)
    tb = s19.shapes.add_textbox(Inches(left + 0.2), Inches(4.8), Inches(5.35), Inches(1.9))
    tf = tb.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = title
    p.font.name = 'Calibri'
    p.font.size = Pt(13)
    p.font.bold = True
    p.font.color.rgb = C_WHITE
    p.space_after = Pt(6)
    
    p = tf.add_paragraph()
    p.text = desc
    p.font.name = 'Calibri'
    p.font.size = Pt(9.5)
    p.font.color.rgb = RGBColor(148, 163, 184)
    g2_ids.extend([c.shape_id, s.shape_id, tb.shape_id])
s19_step_groups.append(g2_ids)

apply_slide_transition(s19, "fade", "med")
apply_slide_animations(s19, s19_step_groups)

set_speaker_notes(s19, 
    "To summarize our defense: PoliScope harmonized 1,247 longitudinal records across 28 years, proved that Random Forest "
    "achieves 0.9918 R² on unseen pandemic data without future leakage, delivered an interactive sub-20ms simulation "
    "dashboard, and maintained complete academic honesty regarding its real-world limitations."
)

# =========================================================================
# SLIDE 20: Defense Closing & Open Q&A (Dark Luxury Navy Theme)
# =========================================================================
s20 = prs.slides.add_slide(blank_layout)
apply_background(s20, C_DARK_BG)

# Centerpiece Card
c_s20, s_s20 = add_card(s20, 1.8, 1.2, 9.733, 4.2, C_DARK_CARD, C_BORDER_DARK, C_BLUE_LIGHT)
tb20 = s20.shapes.add_textbox(Inches(2.1), Inches(1.5), Inches(9.133), Inches(3.6))
tf20 = tb20.text_frame
tf20.word_wrap = True

p = tf20.paragraphs[0]
p.text = "THANK YOU FOR YOUR TIME & ATTENTION"
p.font.name = 'Calibri'
p.font.size = Pt(13)
p.font.bold = True
p.font.color.rgb = C_BLUE_LIGHT
p.space_after = Pt(8)

p = tf20.add_paragraph()
p.text = "PoliScope: Macroeconomic Indicators & Political Stability"
p.font.name = 'Calibri'
p.font.size = Pt(22)
p.font.bold = True
p.font.color.rgb = C_WHITE
p.space_after = Pt(12)

p = tf20.add_paragraph()
p.text = "Candidate: Isha Thapa Magar  |  Student ID: RU-DS-2021-042\n" \
         "Degree: Bachelor of Science (Hons) in Data Science\n" \
         "Faculty: Faculty of AI & Robotics, Raffles University\n" \
         "Project Supervisor & Defense Committee Members"
p.font.name = 'Calibri'
p.font.size = Pt(11)
p.font.color.rgb = RGBColor(203, 213, 225)
p.space_after = Pt(12)

p = tf20.add_paragraph()
p.text = "We are now ready for your questions, comments, and defense discussion."
p.font.name = 'Calibri'
p.font.size = Pt(11.5)
p.font.bold = True
p.font.color.rgb = C_EMERALD

# Quick Resource Chips (Step 2)
chip1 = add_stat_box(s20, 1.8, 5.7, 3.0, 1.2, "LIVE DEMO", "Django Dashboard Ready", "Running on localhost", C_BLUE_MAIN)
chip2 = add_stat_box(s20, 5.166, 5.7, 3.0, 1.2, "GITHUB", "Complete Source Code", "Models, data, tests", C_EMERALD)
chip3 = add_stat_box(s20, 8.533, 5.7, 3.0, 1.2, "REPORT", "16,700+ Words Thesis", "Full academic documentation", C_PURPLE)

apply_slide_transition(s20, "fade", "med")
apply_slide_animations(s20, [
    [c_s20.shape_id, s_s20.shape_id, tb20.shape_id],
    chip1 + chip2 + chip3
])

set_speaker_notes(s20, 
    "Thank you very much, esteemed panel members and supervisor, for your time, guidance, and attention throughout this "
    "project. I am now honored to answer any questions regarding our methodology, data cleaning decisions, model "
    "evaluation, or live platform architecture. Thank you."
)

# -------------------------------------------------------------------------
# Save Presentations
# -------------------------------------------------------------------------
out_interactive = "PoliScope_FYP_Presentation_Interactive.pptx"
prs.save(out_interactive)
print(f"Successfully saved {out_interactive} ({len(prs.slides)} slides)!")

# Copy to PoliScope_FYP_Presentation.pptx if unlocked
try:
    shutil.copyfile(out_interactive, "PoliScope_FYP_Presentation.pptx")
    print("Successfully synced to PoliScope_FYP_Presentation.pptx!")
except Exception as e:
    print(f"Note on PoliScope_FYP_Presentation.pptx: {e}")

# Try syncing to PoliScope_FYP_Presentation_Humanized_Animated.pptx if unlocked
try:
    shutil.copyfile(out_interactive, "PoliScope_FYP_Presentation_Humanized_Animated.pptx")
    print("Successfully synced to PoliScope_FYP_Presentation_Humanized_Animated.pptx!")
except Exception as e:
    print(f"Note on PoliScope_FYP_Presentation_Humanized_Animated.pptx: {e}")
