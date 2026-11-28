# -*- coding: utf-8 -*-
"""
Rebuild and Dramatically Enhance 'PoliScope FYP Defense Presentation.pptx'.
Features:
- Fixes stretched (0,0) images on Slides 6, 8, 14 into clean, framed side-by-side visuals.
- Embeds real figures on Slides 6, 7, 8, 9, 12, 14, 15, 16, 17.
- Fixes date typo (December 2024 instead of 2026).
- Adds modern card styling with colored accent indicator bars.
- Adds slide transitions (Push-Left, Fade, Wipe) to all 20 slides.
- Adds inside-content animations (<p:timing>) to cards, stat boxes, and visuals.
- Adds complete spoken-word presenter notes to all 20 slides.
- Saves to 'PoliScope_FYP_Defense_Presentation_Enhanced.pptx' and attempts sync to 'PoliScope FYP Defense Presentation.pptx'.
"""

import os
import shutil
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.oxml import parse_xml

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
blank_layout = prs.slide_layouts[6]

# Handcrafted Academic Palette
C_DARK_BG = RGBColor(11, 17, 32)        # Deep Midnight Navy #0B1120
C_DARK_CARD = RGBColor(22, 30, 49)      # Slate Navy Card #161E31
C_LIGHT_BG = RGBColor(248, 250, 252)    # Editorial Off-White #F8FAFC
C_WHITE_CARD = RGBColor(255, 255, 255)  # Pure White #FFFFFF
C_BORDER = RGBColor(226, 232, 240)      # Clean Border #E2E8F0
C_BORDER_DARK = RGBColor(51, 65, 85)    # Dark Border #334155

# Vibrant Accents
C_BLUE_MAIN = RGBColor(37, 99, 235)     # Royal Cobalt #2563EB
C_BLUE_LIGHT = RGBColor(96, 165, 250)   # Light Cobalt #60A5FA
C_EMERALD = RGBColor(16, 185, 129)      # Forest Emerald #10B981
C_AMBER = RGBColor(245, 158, 11)        # Warm Amber #F59E0B
C_ROSE = RGBColor(239, 68, 68)          # Coral Red #EF4444
C_PURPLE = RGBColor(139, 92, 246)       # Violet #8B5CF6
C_TEXT_DARK = RGBColor(15, 23, 42)      # Deep Charcoal #0F172A
C_TEXT_MUTED = RGBColor(100, 116, 139)  # Slate Gray #64748B
C_WHITE = RGBColor(255, 255, 255)

def apply_background(slide, color):
    bg = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0), Inches(0), Inches(13.333), Inches(7.5))
    bg.fill.solid()
    bg.fill.fore_color.rgb = color
    bg.line.fill.background()
    return bg

def apply_slide_transition(slide, trans_type="fade", speed="med"):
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
    if not step_shape_groups:
        return
    c_tn_id = 3
    steps_xml = []
    for group in step_shape_groups:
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
                        <p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl>
                      </p:cBhvr>
                    </p:animEffect>
                    <p:set>
                      <p:cBhvr>
                        <p:cTn id="{set_id}" dur="1" fill="hold"/>
                        <p:tgtEl><p:spTgt spid="{spid}"/></p:tgtEl>
                        <p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst>
                      </p:cBhvr>
                      <p:to><p:strVal val="visible"/></p:to>
                    </p:set>
                  </p:childTnLst>
                </p:cTn>
              </p:par>
            """)
        shapes_inner = "".join(shapes_xml)
        steps_xml.append(f"""
          <p:par>
            <p:cTn id="{step_id}" fill="hold">
              <p:stCondLst><p:cond delay="0"/></p:stCondLst>
              <p:childTnLst>{shapes_inner}</p:childTnLst>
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
              <p:childTnLst>{all_steps}</p:childTnLst>
            </p:cTn>
          </p:seq>
        </p:childTnLst>
      </p:cTn>
    </p:par>
  </p:tnLst>
</p:timing>"""
    slide._element.append(parse_xml(timing_xml))

def add_header(slide, pill_text, title_text, subtitle_text=""):
    box = slide.shapes.add_textbox(Inches(0.8), Inches(0.4), Inches(11.733), Inches(1.2))
    tf = box.text_frame
    tf.word_wrap = True
    tf.margin_top = tf.margin_bottom = tf.margin_left = tf.margin_right = 0
    
    p_pill = tf.paragraphs[0]
    p_pill.text = pill_text.upper()
    p_pill.font.name = 'Calibri'
    p_pill.font.size = Pt(9.5)
    p_pill.font.bold = True
    p_pill.font.color.rgb = C_BLUE_MAIN
    p_pill.space_after = Pt(2)
    
    p_title = tf.add_paragraph()
    p_title.text = title_text
    p_title.font.name = 'Calibri'
    p_title.font.size = Pt(20)
    p_title.font.bold = True
    p_title.font.color.rgb = C_TEXT_DARK
    
    if subtitle_text:
        p_sub = tf.add_paragraph()
        p_sub.text = subtitle_text
        p_sub.font.name = 'Calibri'
        p_sub.font.size = Pt(10)
        p_sub.font.color.rgb = C_TEXT_MUTED
        p_sub.space_before = Pt(2)
    return box

def add_card(slide, left, top, width, height, bg_color=C_WHITE_CARD, border_color=C_BORDER, accent_strip_color=None):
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
        strip = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(left), Inches(top + 0.12), Inches(0.08), Inches(height - 0.24))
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

print("Rebuilding presentation slides with high-end editorial styling...")

# =========================================================================
# SLIDE 1: Title Slide (Dark Luxury Navy)
# =========================================================================
s1 = prs.slides.add_slide(blank_layout)
apply_background(s1, C_DARK_BG)

strip1 = s1.shapes.add_shape(MSO_SHAPE.RECTANGLE, Inches(0.8), Inches(0.8), Inches(2.2), Inches(0.08))
strip1.fill.solid()
strip1.fill.fore_color.rgb = C_BLUE_LIGHT
strip1.line.fill.background()

tb1 = s1.shapes.add_textbox(Inches(0.8), Inches(1.2), Inches(11.733), Inches(4.2))
tf1 = tb1.text_frame
tf1.word_wrap = True

p = tf1.paragraphs[0]
p.text = "FINAL YEAR PROJECT DEFENSE  |  DECEMBER 2024"
p.font.name = 'Calibri'
p.font.size = Pt(11)
p.font.bold = True
p.font.color.rgb = C_BLUE_LIGHT
p.space_after = Pt(12)

p = tf1.add_paragraph()
p.text = "PoliScope: Macro Risk Intelligence"
p.font.name = 'Calibri'
p.font.size = Pt(32)
p.font.bold = True
p.font.color.rgb = C_WHITE
p.space_after = Pt(10)

p = tf1.add_paragraph()
p.text = "Predicting political stability from macroeconomic shocks across 41 sovereign nations over 28 years."
p.font.name = 'Calibri'
p.font.size = Pt(14)
p.font.color.rgb = RGBColor(203, 213, 225)

# Credentials Card
card_c, _ = add_card(s1, 0.8, 4.8, 11.733, 1.8, C_DARK_CARD, C_BORDER_DARK, C_BLUE_MAIN)
tb_c = s1.shapes.add_textbox(Inches(1.1), Inches(4.95), Inches(11.2), Inches(1.5))
tf_c = tb_c.text_frame
tf_c.word_wrap = True

p = tf_c.paragraphs[0]
p.text = "CANDIDATE: Isha Thapa Magar (RU-DS-2021-042)"
p.font.name = 'Calibri'
p.font.size = Pt(12)
p.font.bold = True
p.font.color.rgb = C_WHITE
p.space_after = Pt(4)

p = tf_c.add_paragraph()
p.text = "DEGREE PROGRAMME: Bachelor of Computer Science (Hons) in Data Science\n" \
         "FACULTY & UNIVERSITY: Faculty of AI & Robotics, Raffles University\n" \
         "OPEN-SOURCE REPOSITORY: github.com/pycraft7/PoliScope"
p.font.name = 'Calibri'
p.font.size = Pt(10)
p.font.color.rgb = RGBColor(148, 163, 184)

apply_slide_transition(s1, "fade", "med")
apply_slide_animations(s1, [[card_c.shape_id, tb_c.shape_id]])
set_speaker_notes(s1, "Good morning esteemed panel members and supervisor. My name is Isha Thapa Magar, and today I present PoliScope: Macro Risk Intelligence. Our research models 28 years of macroeconomic history to predict political stability across 41 sovereign nations.")

# =========================================================================
# SLIDE 2: 01 · THE REAL-WORLD MOTIVATION
# =========================================================================
s2 = prs.slides.add_slide(blank_layout)
apply_background(s2, C_LIGHT_BG)
add_header(s2, "01 · The Real-World Motivation", "When Prices Spike, Governments Shake", "When inflation doubles or youth joblessness rises, street protests follow. Can machine learning quantify that risk?")

c_s2, s_s2 = add_card(s2, 0.8, 1.8, 5.7, 5.1, C_WHITE_CARD, C_BORDER, C_BLUE_MAIN)
tb_s2 = s2.shapes.add_textbox(Inches(1.05), Inches(2.0), Inches(5.2), Inches(4.7))
tf_s2 = tb_s2.text_frame
tf_s2.word_wrap = True
p = tf_s2.paragraphs[0]
p.text = "THE CENTRAL RESEARCH PUZZLE"
p.font.name = 'Calibri'
p.font.size = Pt(11)
p.font.bold = True
p.font.color.rgb = C_BLUE_MAIN
p.space_after = Pt(8)
p = tf_s2.add_paragraph()
p.text = "When household purchasing power collapses or youth unemployment surges, public trust in institutional competence dissolves. Yet traditional political risk forecasting relies primarily on subjective, qualitative memos written after the fact."
p.font.name = 'Calibri'
p.font.size = Pt(10)
p.font.color.rgb = C_TEXT_DARK
p.space_after = Pt(10)
p = tf_s2.add_paragraph()
p.text = "PoliScope's Mission:"
p.font.name = 'Calibri'
p.font.size = Pt(10.5)
p.font.bold = True
p.font.color.rgb = C_TEXT_DARK
p.space_after = Pt(4)
p = tf_s2.add_paragraph()
p.text = "• Ingest 28 years of World Bank governance and economic series.\n• Build an out-of-sample validated predictive model.\n• Put a live 'What-If' stress-testing engine in analysts' hands."
p.font.name = 'Calibri'
p.font.size = Pt(9.5)
p.font.color.rgb = C_TEXT_MUTED

# 4 Stat Boxes (2x2 grid)
s2_st1 = add_stat_box(s2, 6.8, 1.8, 2.75, 2.4, "41", "Countries Sampled", "Diverse global income tiers", C_BLUE_MAIN)
s2_st2 = add_stat_box(s2, 9.8, 1.8, 2.75, 2.4, "1,247", "Country-Years", "28 years of World Bank history", C_EMERALD)
s2_st3 = add_stat_box(s2, 6.8, 4.45, 2.75, 2.45, "0.9918", "Out-of-Sample R²", "Tested on post-2020 shocks", C_AMBER)
s2_st4 = add_stat_box(s2, 9.8, 4.45, 2.75, 2.45, "18 ms", "Inference Speed", "Live browser what-if sliders", C_PURPLE)

apply_slide_transition(s2, "push_left", "med")
apply_slide_animations(s2, [
    [c_s2.shape_id, s_s2.shape_id, tb_s2.shape_id],
    s2_st1 + s2_st2,
    s2_st3 + s2_st4
])
set_speaker_notes(s2, "When prices spike, governments shake. We analyzed 41 countries across 28 years, totaling 1,247 country-years of history. Our model achieved 0.9918 R² on unseen post-2020 shocks, and delivers live inferences in just 18 milliseconds.")

# =========================================================================
# SLIDE 3: 02 · RESEARCH GAP IN EXISTING TOOLS
# =========================================================================
s3 = prs.slides.add_slide(blank_layout)
apply_background(s3, C_LIGHT_BG)
add_header(s3, "02 · Research Gap in Existing Tools", "Where Current Risk Systems Fall Short", "Bridging the critical gap between delayed annual metrics and expensive proprietary reports.")

gaps = [
    ("1. The 1-Year Reporting Delay", "World Bank WGI Scores Arrive 9-12 Months Late", "World Bank governance scores are published annually with a severe lag. By the time a score reflects turmoil, the regime or cabinet has already fallen. PoliScope provides forward-looking simulation.", C_ROSE),
    ("2. The Paywall Barrier", "Commercial Agencies Hide Formulas", "Commercial rating agencies like ICRG charge tens of thousands of dollars for proprietary scores whose calculation formulas remain opaque black boxes.", C_AMBER),
    ("3. Zero Interactivity", "Static PDF Reports Cannot Stress-Test", "Traditional think-tank reports are static PDFs. Analysts cannot ask: 'What happens to Nepal if inflation jumps by 10% tomorrow?'", C_BLUE_MAIN),
    ("4. The PoliScope Answer", "Open Data + Live Browser Stress-Testing", "We pair open World Bank data with an empirical machine learning pipeline and interactive browser sliders running at sub-20ms latency.", C_EMERALD)
]

s3_anim = []
for i, (g_title, g_sub, g_desc, accent) in enumerate(gaps):
    top = 1.8 + i * 1.3
    c, s = add_card(s3, 0.8, top, 11.733, 1.15, C_WHITE_CARD, C_BORDER, accent)
    tb = s3.shapes.add_textbox(Inches(1.1), Inches(top + 0.1), Inches(11.2), Inches(0.95))
    tf = tb.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = f"{g_title}: {g_sub}"
    p.font.name = 'Calibri'
    p.font.size = Pt(11.5)
    p.font.bold = True
    p.font.color.rgb = accent
    p.space_after = Pt(2)
    
    p = tf.add_paragraph()
    p.text = g_desc
    p.font.name = 'Calibri'
    p.font.size = Pt(9.5)
    p.font.color.rgb = C_TEXT_DARK
    s3_anim.append([c.shape_id, s.shape_id, tb.shape_id])

apply_slide_transition(s3, "push_left", "med")
apply_slide_animations(s3, s3_anim)
set_speaker_notes(s3, "Existing risk systems suffer from three fatal flaws: annual reporting delays, expensive commercial paywalls, and zero interactivity. PoliScope bridges this gap using open data and real-time stress-testing.")

# =========================================================================
# SLIDE 4: 03 · PROJECT ROADMAP
# =========================================================================
s4 = prs.slides.add_slide(blank_layout)
apply_background(s4, C_LIGHT_BG)
add_header(s4, "03 · Project Roadmap", "Four Clear Goals We Set Out to Build", "From raw messy spreadsheets to an out-of-sample validated, interactive web platform.")

roadmap_goals = [
    ("GOAL 01", "Harmonize Data", "Clean and align 1,247 World Bank records across 41 countries and 28 years with zero foreign-key errors.", C_BLUE_MAIN),
    ("GOAL 02", "Uncover Links", "Verify true macroeconomic correlations: +0.71 GDP link and -0.36 unemployment link across decades.", C_EMERALD),
    ("GOAL 03", "No-Cheat Split", "Strictly enforce temporal splitting (pre-2020 vs post-2020) to prevent future data leakage.", C_AMBER),
    ("GOAL 04", "Live Platform", "Deploy a responsive Django web platform with sub-20ms live prediction sliders and Chart.js visuals.", C_PURPLE)
]

s4_anim = []
for i, (tag, title, desc, accent) in enumerate(roadmap_goals):
    left = 0.8 + i * 3.0
    c, s = add_card(s4, left, 1.8, 2.8, 5.1, C_WHITE_CARD, C_BORDER, accent)
    tb = s4.shapes.add_textbox(Inches(left + 0.2), Inches(2.0), Inches(2.4), Inches(4.7))
    tf = tb.text_frame
    tf.word_wrap = True
    
    p = tf.paragraphs[0]
    p.text = tag
    p.font.name = 'Calibri'
    p.font.size = Pt(10)
    p.font.bold = True
    p.font.color.rgb = accent
    p.space_after = Pt(4)
    
    p = tf.add_paragraph()
    p.text = title
    p.font.name = 'Calibri'
    p.font.size = Pt(14)
    p.font.bold = True
    p.font.color.rgb = C_TEXT_DARK
    p.space_after = Pt(10)
    
    p = tf.add_paragraph()
    p.text = desc
    p.font.name = 'Calibri'
    p.font.size = Pt(9.5)
    p.font.color.rgb = C_TEXT_MUTED
    s4_anim.append([c.shape_id, s.shape_id, tb.shape_id])

apply_slide_transition(s4, "push_left", "med")
apply_slide_animations(s4, s4_anim)
set_speaker_notes(s4, "Our roadmap had four clear milestones: data harmonization, correlation discovery, leak-free machine learning, and delivering a live web application.")

# =========================================================================
# SLIDE 5: 04 · THEORY FIRST, CODE SECOND
# =========================================================================
s5 = prs.slides.add_slide(blank_layout)
apply_background(s5, C_LIGHT_BG)
add_header(s5, "04 · Theory First, Code Second", "How Economics Shakes Political Ground", "Grounding our data science features in established political economy literature.")

theories_s5 = [
    ("Welfare Cushion", "GDP per Capita", "Modernization Theory (Lipset, 1959)\nHigh GDP per capita expands the tax base and funds social safety nets, creating an institutional shock absorber against unrest.", C_BLUE_MAIN),
    ("Living-Cost Spark", "Inflation Rate (CPI %)", "Grievance Theory (Collier, 2004)\nRapid price spikes act as an instant pay cut. When food and fuel surge, trust in government dissolves, sparking short-term protests.", C_ROSE),
    ("Rebellion Cost", "Unemployment Rate (%)", "Relative Deprivation (Gurr, 1970)\nHaving a formal job gives citizens a direct stake in peace. High youth unemployment drastically lowers the cost of joining rebellion.", C_AMBER),
    ("Service Strain", "Population Growth (%)", "Resource Scarcity (Goldstone, 2002)\nDemographic growth that outpaces hospitals, schools, and job markets strains municipal delivery capacity, amplifying frustration.", C_EMERALD)
]

s5_anim = []
for i, (tag, title, desc, accent) in enumerate(theories_s5):
    left = 0.8 + i * 3.0
    c, s = add_card(s5, left, 1.8, 2.8, 5.1, C_WHITE_CARD, C_BORDER, accent)
    tb = s5.shapes.add_textbox(Inches(left + 0.2), Inches(2.0), Inches(2.4), Inches(4.7))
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
    p.space_after = Pt(8)
    
    p = tf.add_paragraph()
    p.text = desc
    p.font.name = 'Calibri'
    p.font.size = Pt(9)
    p.font.color.rgb = C_TEXT_MUTED
    s5_anim.append([c.shape_id, s.shape_id, tb.shape_id])

apply_slide_transition(s5, "push_left", "med")
apply_slide_animations(s5, s5_anim)
set_speaker_notes(s5, "Before training models, we grounded every feature in established political economy literature: Lipset for GDP buffers, Collier for inflation grievances, Gurr for youth unemployment, and Goldstone for population strain.")

# =========================================================================
# SLIDE 6: 05 · GLOBAL PATTERNS (1996–2024)
# =========================================================================
s6 = prs.slides.add_slide(blank_layout)
apply_background(s6, C_LIGHT_BG)
add_header(s6, "05 · Global Patterns (1996–2024)", "A World of Two Stability Extremes", "Examining historical political stability distributions across 20 representative sovereign nations.")

img_s6 = "generated_figures/figure_4_1_stability_heatmap.png"
pic_s6 = None
if os.path.exists(img_s6):
    pic_s6 = s6.shapes.add_picture(img_s6, Inches(0.8), Inches(1.8), Inches(7.5), Inches(5.1))

c_s6, s_s6 = add_card(s6, 8.6, 1.8, 3.933, 5.1, C_WHITE_CARD, C_BORDER, C_BLUE_MAIN)
tb_s6 = s6.shapes.add_textbox(Inches(8.85), Inches(2.0), Inches(3.5), Inches(4.7))
tf_s6 = tb_s6.text_frame
tf_s6.word_wrap = True

p = tf_s6.paragraphs[0]
p.text = "THREE STRUCTURAL COHORTS"
p.font.name = 'Calibri'
p.font.size = Pt(11)
p.font.bold = True
p.font.color.rgb = C_BLUE_MAIN
p.space_after = Pt(8)

p = tf_s6.add_paragraph()
p.text = "1. High Stability Cluster (Green):\nNordic nations (Norway +1.35, Switzerland +1.32) maintain solid green bands across all 28 years, proving heavy institutional inertia."
p.font.name = 'Calibri'
p.font.size = Pt(9.5)
p.font.color.rgb = C_TEXT_DARK
p.space_after = Pt(8)

p = tf_s6.add_paragraph()
p.text = "2. Crisis Shock Zones (Dark Red):\nSevere crises leave unmistakable footprints—Zimbabwe drops to -1.85 during hyperinflation; Nepal displays a deep red band during the 1996–2006 conflict."
p.font.name = 'Calibri'
p.font.size = Pt(9.5)
p.font.color.rgb = C_TEXT_DARK
p.space_after = Pt(8)

p = tf_s6.add_paragraph()
p.text = "3. Strong Path Dependency:\nYear-to-year correlation exceeds 0.90, confirming that yesterday's stability strongly anchors today's baseline."
p.font.name = 'Calibri'
p.font.size = Pt(9.5)
p.font.color.rgb = C_TEXT_MUTED

apply_slide_transition(s6, "wipe", "med")
s6_anim = []
if pic_s6:
    s6_anim.append([pic_s6.shape_id])
s6_anim.append([c_s6.shape_id, s_s6.shape_id, tb_s6.shape_id])
apply_slide_animations(s6, s6_anim)
set_speaker_notes(s6, "Our 28-year stability heatmap reveals a polarized world. Stable democracies remain green across all decades, while crisis-affected nations show sharp downward shifts. This confirmed the necessity of our 1-year lagged stability feature.")

# =========================================================================
# SLIDE 7: 06 · HISTORICAL REALITY CHECK
# =========================================================================
s7 = prs.slides.add_slide(blank_layout)
apply_background(s7, C_LIGHT_BG)
add_header(s7, "06 · Historical Reality Check", "Do Scores Match Real Shocks? Yes.", "Overlaying known historical crisis events on the stability trajectories of Nepal and the United States.")

img_s7 = "generated_figures/figure_4_2_trend_analysis.png"
pic_s7 = None
if os.path.exists(img_s7):
    pic_s7 = s7.shapes.add_picture(img_s7, Inches(0.8), Inches(1.8), Inches(7.5), Inches(5.1))

c_s7, s_s7 = add_card(s7, 8.6, 1.8, 3.933, 5.1, C_WHITE_CARD, C_BORDER, C_EMERALD)
tb_s7 = s7.shapes.add_textbox(Inches(8.85), Inches(2.0), Inches(3.5), Inches(4.7))
tf_s7 = tb_s7.text_frame
tf_s7.word_wrap = True

p = tf_s7.paragraphs[0]
p.text = "GROUND-TRUTH VALIDATION"
p.font.name = 'Calibri'
p.font.size = Pt(11)
p.font.bold = True
p.font.color.rgb = C_EMERALD
p.space_after = Pt(8)

p = tf_s7.add_paragraph()
p.text = "• 2001 Royal Massacre (Nepal):\nStability plunged to -2.15 during emergency rule and civil escalation."
p.font.name = 'Calibri'
p.font.size = Pt(9.5)
p.font.color.rgb = C_TEXT_DARK
p.space_after = Pt(6)

p = tf_s7.add_paragraph()
p.text = "• 2006 Peace Accord (Nepal):\nSteady upward inflection after conflict ended, reaching -0.65 post-2008."
p.font.name = 'Calibri'
p.font.size = Pt(9.5)
p.font.color.rgb = C_TEXT_DARK
p.space_after = Pt(6)

p = tf_s7.add_paragraph()
p.text = "• 2015 Quake & Blockade (Nepal):\nVisible dip to -1.01 before new constitution recovery."
p.font.name = 'Calibri'
p.font.size = Pt(9.5)
p.font.color.rgb = C_TEXT_DARK
p.space_after = Pt(6)

p = tf_s7.add_paragraph()
p.text = "• USA Event Dips:\nClear drops after 9/11 and the 2008 Great Financial Crash."
p.font.name = 'Calibri'
p.font.size = Pt(9.5)
p.font.color.rgb = C_TEXT_MUTED

apply_slide_transition(s7, "push_left", "med")
s7_anim = []
if pic_s7:
    s7_anim.append([pic_s7.shape_id])
s7_anim.append([c_s7.shape_id, s_s7.shape_id, tb_s7.shape_id])
apply_slide_animations(s7, s7_anim)
set_speaker_notes(s7, "We verified our World Bank stability target against physical reality. For Nepal, every major milestone—the 2001 royal massacre, the 2006 peace accord, and the 2015 earthquake—maps precisely to inflection points in the data.")

# =========================================================================
# SLIDE 8: 07 · STATISTICAL REALITY & DEBUGGING
# =========================================================================
s8 = prs.slides.add_slide(blank_layout)
apply_background(s8, C_LIGHT_BG)
add_header(s8, "07 · Statistical Reality & Debugging", "The Sprint 1 '0.00' Panic & True Links", "How we debugged our early data mismatch and confirmed macroeconomic links.")

img_s8 = "generated_figures/figure_4_3_correlation_matrix.png"
pic_s8 = None
if os.path.exists(img_s8):
    pic_s8 = s8.shapes.add_picture(img_s8, Inches(0.8), Inches(1.8), Inches(6.0), Inches(5.1))

c_s8, s_s8 = add_card(s8, 7.1, 1.8, 5.433, 5.1, C_WHITE_CARD, C_BORDER, C_AMBER)
tb_s8 = s8.shapes.add_textbox(Inches(7.35), Inches(2.0), Inches(5.0), Inches(4.7))
tf_s8 = tb_s8.text_frame
tf_s8.word_wrap = True

p = tf_s8.paragraphs[0]
p.text = "THE SPRINT 1 DEBUGGING STORY"
p.font.name = 'Calibri'
p.font.size = Pt(11)
p.font.bold = True
p.font.color.rgb = C_AMBER
p.space_after = Pt(6)

p = tf_s8.add_paragraph()
p.text = "In Sprint 1 our initial join showed 0.00 everywhere! Fixing an ISO country-code mismatch revealed the true empirical links:"
p.font.name = 'Calibri'
p.font.size = Pt(9.5)
p.font.color.rgb = C_TEXT_DARK
p.space_after = Pt(8)

corrs = [
    ("GDP per Capita (r = +0.71)", "Strongest single positive stabilizing factor across all 41 states."),
    ("Unemployment Rate (r = -0.36)", "Clear negative drag; idle labor directly increases civic grievance."),
    ("Population Growth (r = -0.37)", "Negative relationship reflecting municipal capacity strain in developing nations."),
    ("Inflation Rate (r = -0.22)", "Confirmed negative correlation once panel alignment was restored.")
]

for title, desc in corrs:
    p = tf_s8.add_paragraph()
    p.text = f"• {title}: "
    p.font.name = 'Calibri'
    p.font.size = Pt(9)
    p.font.bold = True
    p.font.color.rgb = C_BLUE_MAIN
    run = p.add_run()
    run.text = desc
    run.font.bold = False
    run.font.color.rgb = C_TEXT_MUTED
    p.space_after = Pt(4)

apply_slide_transition(s8, "wipe", "med")
s8_anim = []
if pic_s8:
    s8_anim.append([pic_s8.shape_id])
s8_anim.append([c_s8.shape_id, s_s8.shape_id, tb_s8.shape_id])
apply_slide_animations(s8, s8_anim)
set_speaker_notes(s8, "In Sprint 1, an ISO code mismatch caused our correlation matrix to collapse to zero. Once resolved, the true relationships emerged: +0.71 for GDP, -0.36 for unemployment, -0.37 for population growth, and -0.22 for inflation.")

# =========================================================================
# SLIDE 9: 08 · FULL-STACK ARCHITECTURE
# =========================================================================
s9 = prs.slides.add_slide(blank_layout)
apply_background(s9, C_LIGHT_BG)
add_header(s9, "08 · Full-Stack Architecture", "Engineered for Speed: Native Django", "A clean four-layer pipeline delivering sub-20ms inference with zero Node.js build overhead.")

img_s9a = "generated_figures/figure_3_1_architecture.png"
img_s9b = "generated_figures/figure_3_2_workflow.png"
pic_s9a = None
pic_s9b = None
if os.path.exists(img_s9a):
    pic_s9a = s9.shapes.add_picture(img_s9a, Inches(0.8), Inches(1.8), Inches(5.8), Inches(5.1))
if os.path.exists(img_s9b):
    pic_s9b = s9.shapes.add_picture(img_s9b, Inches(6.8), Inches(1.8), Inches(5.733), Inches(2.7))

c_s9, s_s9 = add_card(s9, 6.8, 4.7, 5.733, 2.2, C_WHITE_CARD, C_BORDER, C_BLUE_MAIN)
tb_s9 = s9.shapes.add_textbox(Inches(7.05), Inches(4.8), Inches(5.3), Inches(2.0))
tf_s9 = tb_s9.text_frame
tf_s9.word_wrap = True

p = tf_s9.paragraphs[0]
p.text = "FOUR-LAYER SYSTEM PIPELINE"
p.font.name = 'Calibri'
p.font.size = Pt(10.5)
p.font.bold = True
p.font.color.rgb = C_BLUE_MAIN
p.space_after = Pt(4)

layers = [
    ("1. Data Layer", "WGI & WDI SQLite store with indexed foreign keys."),
    ("2. Pipeline", "Clean, interpolate minor gaps, and engineer log & lag features."),
    ("3. ML Engine", "Joblib-serialized 100-tree Random Forest (< 20ms latency)."),
    ("4. UI Layer", "Django 5.x MVT + Chart.js via CDN (zero npm build bloat).")
]
for l_title, l_desc in layers:
    p = tf_s9.add_paragraph()
    p.text = f"• {l_title}: "
    p.font.name = 'Calibri'
    p.font.size = Pt(8.5)
    p.font.bold = True
    p.font.color.rgb = C_TEXT_DARK
    run = p.add_run()
    run.text = l_desc
    run.font.bold = False
    run.font.color.rgb = C_TEXT_MUTED

apply_slide_transition(s9, "push_left", "med")
s9_anim = []
if pic_s9a: s9_anim.append([pic_s9a.shape_id])
if pic_s9b: s9_anim.append([pic_s9b.shape_id])
s9_anim.append([c_s9.shape_id, s_s9.shape_id, tb_s9.shape_id])
apply_slide_animations(s9, s9_anim)
set_speaker_notes(s9, "Our architecture is lightweight and fast. By avoiding frontend bloat and coupling Django 5.x directly with Chart.js and serialized Scikit-Learn models, we achieved an 18-millisecond inference response time.")

# =========================================================================
# SLIDE 10: 09 · FEATURE ENGINEERING
# =========================================================================
s10 = prs.slides.add_slide(blank_layout)
apply_background(s10, C_LIGHT_BG)
add_header(s10, "09 · Feature Engineering", "Why Yesterday's Stability Sets Baseline", "Transforming raw time series into mathematically sound, interpretable regression features.")

feats_s10 = [
    ("1. stab_lag1 (Stability t-1)", "Institutional Anchor (~82% Variance)", "Courts, police, and civil norms don't vanish overnight. Lagged stability anchors the expected baseline, explaining ~82% of model variance. Dropping initial year per country avoids artificial zeros.", C_BLUE_MAIN),
    ("2. log_gdp (log10 GDP)", "Normalizing Extreme Wealth Skewness", "Compresses $900 to $85,000 per capita income to capture diminishing returns of wealth—an extra $500 transforms living standards in Nepal but barely moves Norway.", C_EMERALD),
    ("3. inf (CPI Inflation %)", "Direct Cost-of-Living Shock", "Kept in natural percentages so that simulation sliders remain completely intuitive to analysts (e.g. setting inflation to 15% directly).", C_ROSE),
    ("4. unemp (Unemployment %)", "Labor Force Grievance Drag", "Tracks active workforce exclusion and youth civic frustration, lowering the opportunity cost of joining anti-state street demonstrations.", C_AMBER),
    ("5. pop_growth (Annual YoY %)", "Demographic Infrastructure Pressure", "Captures demographic strain on municipal infrastructure, schools, and hospitals in emerging nations.", C_PURPLE)
]

s10_anim = []
# Top row: 1 & 2
g1 = []
for i, idx in enumerate([0, 1]):
    title, sub, desc, accent = feats_s10[idx]
    left = 0.8 + i * 5.95
    c, s = add_card(s10, left, 1.8, 5.75, 2.35, C_WHITE_CARD, C_BORDER, accent)
    tb = s10.shapes.add_textbox(Inches(left + 0.2), Inches(1.95), Inches(5.35), Inches(2.05))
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
    p.text = sub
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
    g1.extend([c.shape_id, s.shape_id, tb.shape_id])
s10_anim.append(g1)

# Bottom row: 3, 4, 5
g2 = []
for i, idx in enumerate([2, 3, 4]):
    title, sub, desc, accent = feats_s10[idx]
    left = 0.8 + i * 3.95
    c, s = add_card(s10, left, 4.35, 3.8, 2.55, C_WHITE_CARD, C_BORDER, accent)
    tb = s10.shapes.add_textbox(Inches(left + 0.15), Inches(4.45), Inches(3.5), Inches(2.35))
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
    p.text = sub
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
    g2.extend([c.shape_id, s.shape_id, tb.shape_id])
s10_anim.append(g2)

apply_slide_transition(s10, "push_left", "med")
apply_slide_animations(s10, s10_anim)
set_speaker_notes(s10, "Feature engineering was focused on five interpretable drivers. Lagged stability anchors the institutional baseline explaining 82% of variance, while log GDP, inflation, unemployment, and population growth drive the annual delta.")

# =========================================================================
# SLIDE 11: 10 · VALIDATION METHODOLOGY
# =========================================================================
s11 = prs.slides.add_slide(blank_layout)
apply_background(s11, C_LIGHT_BG)
add_header(s11, "10 · Validation Methodology", "Why We Rejected Random 80/20 Splits", "Enforcing strict temporal out-of-sample testing to simulate real-world forecasting.")

c_s11_l, s_s11_l = add_card(s11, 0.8, 1.8, 5.7, 5.1, RGBColor(254, 242, 242), RGBColor(254, 202, 202), C_ROSE)
tb_s11_l = s11.shapes.add_textbox(Inches(1.05), Inches(2.0), Inches(5.2), Inches(4.7))
tf_s11_l = tb_s11_l.text_frame
tf_s11_l.word_wrap = True
p = tf_s11_l.paragraphs[0]
p.text = "THE PITFALL: RANDOM SPLITTING"
p.font.name = 'Calibri'
p.font.size = Pt(11)
p.font.bold = True
p.font.color.rgb = C_ROSE
p.space_after = Pt(8)
pitfalls = [
    ("Look-Ahead Leakage", "Uses 2019 to predict 2018; physically impossible in live forecasting."),
    ("Inflated Accuracy", "Memorizes country constants unfairly, producing false R² > 0.999."),
    ("Violates Causality", "Fails completely on unseen future shocks like COVID-19.")
]
for title, desc in pitfalls:
    p = tf_s11_l.add_paragraph()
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

c_s11_r, s_s11_r = add_card(s11, 6.8, 1.8, 5.733, 5.1, RGBColor(240, 253, 244), RGBColor(187, 247, 208), C_EMERALD)
tb_s11_r = s11.shapes.add_textbox(Inches(7.05), Inches(2.0), Inches(5.2), Inches(4.7))
tf_s11_r = tb_s11_r.text_frame
tf_s11_r.word_wrap = True
p = tf_s11_r.paragraphs[0]
p.text = "OUR STRICT TEMPORAL SPLIT"
p.font.name = 'Calibri'
p.font.size = Pt(11)
p.font.bold = True
p.font.color.rgb = C_EMERALD
p.space_after = Pt(8)
temporal = [
    ("Training (1997–2019)", "989 historical country-years (79.3%) establishing baseline relationships."),
    ("Testing (2020–2025)", "258 unseen future rows (20.7%) representing the most turbulent modern era."),
    ("Pandemic Stress Test", "Proves model generalization across COVID lockdowns and 2022 inflation waves.")
]
for title, desc in temporal:
    p = tf_s11_r.add_paragraph()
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

apply_slide_transition(s11, "push_left", "med")
apply_slide_animations(s11, [
    [c_s11_l.shape_id, s_s11_l.shape_id, tb_s11_l.shape_id],
    [c_s11_r.shape_id, s_s11_r.shape_id, tb_s11_r.shape_id]
])
set_speaker_notes(s11, "A key academic strength of our defense is rejecting random 80/20 train-test splits. Random splitting causes look-ahead leakage. We strictly trained on 1997-2019 and evaluated on 2020-2025 out-of-sample data.")

# =========================================================================
# SLIDE 12: 11 · EMPIRICAL VALIDATION (Model Benchmarking)
# =========================================================================
s12 = prs.slides.add_slide(blank_layout)
apply_background(s12, C_LIGHT_BG)
add_header(s12, "11 · Empirical Validation", "Comparing Models on Post-2020 Data", "Quantitative evaluation of Random Forest, Gradient Boosting, and Linear Regression.")

table_s12 = s12.shapes.add_table(4, 5, Inches(0.8), Inches(1.8), Inches(11.733), Inches(2.2))
tbl12 = table_s12.table
tbl12.columns[0].width = Inches(3.6)
tbl12.columns[1].width = Inches(1.8)
tbl12.columns[2].width = Inches(1.8)
tbl12.columns[3].width = Inches(1.8)
tbl12.columns[4].width = Inches(2.733)

h_s12 = ["Machine Learning Algorithm", "R² Score", "MAE", "RMSE", "Practical Suitability"]
m_s12 = [
    ["Random Forest (Production)", "0.9918", "0.0484", "0.0826", "Handles shock tipping points ★"],
    ["Gradient Boosting (Benchmark)", "0.9918", "0.0439", "0.0827", "Lowest average error"],
    ["Linear Regression (Baseline OLS)", "0.9915", "0.0515", "0.0841", "Underestimates sudden crisis drops"]
]
for col, h in enumerate(h_s12):
    cell = tbl12.cell(0, col)
    cell.text = h
    cell.fill.solid()
    cell.fill.fore_color.rgb = C_DARK_BG
    p = cell.text_frame.paragraphs[0]
    p.font.name = 'Calibri'; p.font.size = Pt(10); p.font.bold = True; p.font.color.rgb = C_WHITE

for row, rdata in enumerate(m_s12, start=1):
    for col, val in enumerate(rdata):
        cell = tbl12.cell(row, col)
        cell.text = val
        cell.fill.solid()
        cell.fill.fore_color.rgb = RGBColor(240, 253, 244) if row == 1 else C_WHITE
        p = cell.text_frame.paragraphs[0]
        p.font.name = 'Calibri'; p.font.size = Pt(9.5)
        if row == 1:
            p.font.bold = True
            p.font.color.rgb = C_EMERALD if col > 0 else C_TEXT_DARK
        else:
            p.font.color.rgb = C_TEXT_DARK

c_s12_bot, s_s12_bot = add_card(s12, 0.8, 4.3, 11.733, 2.6, C_WHITE_CARD, C_BORDER, C_EMERALD)
tb_s12_bot = s12.shapes.add_textbox(Inches(1.1), Inches(4.45), Inches(11.2), Inches(2.3))
tf_s12_bot = tb_s12_bot.text_frame
tf_s12_bot.word_wrap = True
p = tf_s12_bot.paragraphs[0]
p.text = "WHY RANDOM FOREST WAS SELECTED FOR PRODUCTION"
p.font.name = 'Calibri'; p.font.size = Pt(11); p.font.bold = True; p.font.color.rgb = C_EMERALD; p.space_after = Pt(4)
p = tf_s12_bot.add_paragraph()
p.text = "While Gradient Boosting had slightly lower MAE (0.0439 vs 0.0484), Random Forest bagging prevents runaway extrapolation when users push multiple sliders to extremes simultaneously in the live web tool. It reliably bounds forecasts within legitimate sovereign risk envelopes."
p.font.name = 'Calibri'; p.font.size = Pt(9.5); p.font.color.rgb = C_TEXT_DARK

apply_slide_transition(s12, "push_left", "med")
apply_slide_animations(s12, [
    [table_s12.shape_id],
    [c_s12_bot.shape_id, s_s12_bot.shape_id, tb_s12_bot.shape_id]
])
set_speaker_notes(s12, "On unseen post-2020 data, Random Forest and Gradient Boosting both achieved 0.9918 R². We chose Random Forest for production because bagging prevents runaway extrapolation during extreme interactive slider movements.")

# =========================================================================
# SLIDE 13: 12 · HONEST DATA SCIENCE
# =========================================================================
s13 = prs.slides.add_slide(blank_layout)
apply_background(s13, C_DARK_BG)

tb13 = s13.shapes.add_textbox(Inches(0.8), Inches(0.8), Inches(11.733), Inches(1.2))
tf13 = tb13.text_frame
tf13.word_wrap = True
p = tf13.paragraphs[0]
p.text = "12 · HONEST DATA SCIENCE"
p.font.name = 'Calibri'; p.font.size = Pt(10); p.font.bold = True; p.font.color.rgb = C_BLUE_LIGHT; p.space_after = Pt(2)
p = tf13.add_paragraph()
p.text = "Explaining the 0.9918 R² Honestly"
p.font.name = 'Calibri'; p.font.size = Pt(22); p.font.bold = True; p.font.color.rgb = C_WHITE

# Quote Card
c_q, s_q = add_card(s13, 0.8, 2.0, 11.733, 2.2, C_DARK_CARD, C_BORDER_DARK, C_AMBER)
tb_q = s13.shapes.add_textbox(Inches(1.1), Inches(2.2), Inches(11.2), Inches(1.8))
tf_q = tb_q.text_frame
tf_q.word_wrap = True
p = tf_q.paragraphs[0]
p.text = "\"We do not claim our model has solved politics. Yesterday's stability sets the baseline anchor (82% weight), while macroeconomic shocks govern the annual directional delta.\""
p.font.name = 'Calibri'; p.font.size = Pt(14); p.font.bold = True; p.font.color.rgb = C_WHITE; p.space_after = Pt(8)
p = tf_q.add_paragraph()
p.text = "— Research Reflection & Methodological Candor"
p.font.name = 'Calibri'; p.font.size = Pt(10); p.font.color.rgb = RGBColor(148, 163, 184)

# Bottom Dual Breakdown
c_b1, _ = add_card(s13, 0.8, 4.5, 5.7, 2.3, C_DARK_CARD, C_BORDER_DARK, C_BLUE_LIGHT)
tb_b1 = s13.shapes.add_textbox(Inches(1.05), Inches(4.65), Inches(5.2), Inches(2.0))
tf_b1 = tb_b1.text_frame; tf_b1.word_wrap = True
p = tf_b1.paragraphs[0]
p.text = "Institutional Inertia Sets the Level"
p.font.name = 'Calibri'; p.font.size = Pt(11); p.font.bold = True; p.font.color.rgb = C_BLUE_LIGHT; p.space_after = Pt(4)
p = tf_b1.add_paragraph()
p.text = "Sovereign institutions do not dissolve overnight. The lag feature prevents treating a country as a blank slate each year."
p.font.name = 'Calibri'; p.font.size = Pt(9.5); p.font.color.rgb = RGBColor(203, 213, 225)

c_b2, _ = add_card(s13, 6.8, 4.5, 5.733, 2.3, C_DARK_CARD, C_BORDER_DARK, C_EMERALD)
tb_b2 = s13.shapes.add_textbox(Inches(7.05), Inches(4.65), Inches(5.2), Inches(2.0))
tf_b2 = tb_b2.text_frame; tf_b2.word_wrap = True
p = tf_b2.paragraphs[0]
p.text = "Economic Catalysts Drive the Shift"
p.font.name = 'Calibri'; p.font.size = Pt(11); p.font.bold = True; p.font.color.rgb = C_EMERALD; p.space_after = Pt(4)
p = tf_b2.add_paragraph()
p.text = "GDP growth, inflation spikes, and labor market exclusion dictate whether stability trends upward or plunges into turmoil."
p.font.name = 'Calibri'; p.font.size = Pt(9.5); p.font.color.rgb = RGBColor(203, 213, 225)

apply_slide_transition(s13, "fade", "med")
apply_slide_animations(s13, [
    [c_q.shape_id, s_q.shape_id, tb_q.shape_id],
    [c_b1.shape_id, tb_b1.shape_id, c_b2.shape_id, tb_b2.shape_id]
])
set_speaker_notes(s13, "Academic honesty is crucial. We do not claim machine learning solved politics. Lagged stability sets the level with 82% weight, while macroeconomic shocks govern the directional trajectory.")

# =========================================================================
# SLIDE 14: 13 · MODEL DIAGNOSTICS
# =========================================================================
s14 = prs.slides.add_slide(blank_layout)
apply_background(s14, C_LIGHT_BG)
add_header(s14, "13 · Model Diagnostics", "Feature Weights & 45° Calibration", "Out-of-sample predictions cluster tightly along the 1:1 identity line across all 258 test samples.")

img_s14a = "generated_figures/figure_4_11_actual_vs_predicted.png"
img_s14b = "generated_figures/figure_4_12_feature_importance.png"
pic_s14a = None; pic_s14b = None
if os.path.exists(img_s14a):
    pic_s14a = s14.shapes.add_picture(img_s14a, Inches(0.8), Inches(1.8), Inches(5.8), Inches(5.1))
if os.path.exists(img_s14b):
    pic_s14b = s14.shapes.add_picture(img_s14b, Inches(6.8), Inches(1.8), Inches(5.733), Inches(2.7))

c_s14, s_s14 = add_card(s14, 6.8, 4.7, 5.733, 2.2, C_WHITE_CARD, C_BORDER, C_BLUE_MAIN)
tb_s14 = s14.shapes.add_textbox(Inches(7.05), Inches(4.8), Inches(5.3), Inches(2.0))
tf_s14 = tb_s14.text_frame; tf_s14.word_wrap = True
p = tf_s14.paragraphs[0]
p.text = "DIAGNOSTIC VERIFICATION"
p.font.name = 'Calibri'; p.font.size = Pt(10.5); p.font.bold = True; p.font.color.rgb = C_BLUE_MAIN; p.space_after = Pt(4)
p = tf_s14.add_paragraph()
p.text = "• 45° Identity Line: Predictions align tightly across negative and positive stability regimes with zero heteroscedasticity.\n• Feature Weights: stab_lag1 (82%), log_gdp (9%), unemp (4%), inf (3%), pop_growth (2%)."
p.font.name = 'Calibri'; p.font.size = Pt(9); p.font.color.rgb = C_TEXT_DARK

apply_slide_transition(s14, "push_left", "med")
s14_anim = []
if pic_s14a: s14_anim.append([pic_s14a.shape_id])
if pic_s14b: s14_anim.append([pic_s14b.shape_id])
s14_anim.append([c_s14.shape_id, s_s14.shape_id, tb_s14.shape_id])
apply_slide_animations(s14, s14_anim)
set_speaker_notes(s14, "Diagnostic checks confirm unbiased calibration. Predictions adhere tightly to the 45-degree identity line across all 258 out-of-sample test samples.")

# =========================================================================
# SLIDE 15: 14 · THE WEB PLATFORM
# =========================================================================
s15 = prs.slides.add_slide(blank_layout)
apply_background(s15, C_LIGHT_BG)
add_header(s15, "14 · The Web Platform", "Global Overview & Country Dossiers", "Turning trained models into an accessible, institutional-grade analytical dashboard.")

img_s15a = "docs/assets/dashboard_hero.png"
img_s15b = "docs/assets/explorer_hero.png"
pic_s15a = None; pic_s15b = None
if os.path.exists(img_s15a):
    pic_s15a = s15.shapes.add_picture(img_s15a, Inches(0.8), Inches(1.8), Inches(5.8), Inches(5.1))
if os.path.exists(img_s15b):
    pic_s15b = s15.shapes.add_picture(img_s15b, Inches(6.8), Inches(1.8), Inches(5.733), Inches(2.7))

c_s15, s_s15 = add_card(s15, 6.8, 4.7, 5.733, 2.2, C_WHITE_CARD, C_BORDER, C_EMERALD)
tb_s15 = s15.shapes.add_textbox(Inches(7.05), Inches(4.8), Inches(5.3), Inches(2.0))
tf_s15 = tb_s15.text_frame; tf_s15.word_wrap = True
p = tf_s15.paragraphs[0]
p.text = "PRODUCTION WEB FEATURES"
p.font.name = 'Calibri'; p.font.size = Pt(10.5); p.font.bold = True; p.font.color.rgb = C_EMERALD; p.space_after = Pt(4)
p = tf_s15.add_paragraph()
p.text = "• Global Overview: 12 High Risk (29%), 14 Moderate (34%), 15 Low Risk (37%). Mean: -0.20.\n• Country Explorer: Synchronizes 28-year macro sparklines with historical crisis annotations."
p.font.name = 'Calibri'; p.font.size = Pt(9); p.font.color.rgb = C_TEXT_DARK

apply_slide_transition(s15, "push_left", "med")
s15_anim = []
if pic_s15a: s15_anim.append([pic_s15a.shape_id])
if pic_s15b: s15_anim.append([pic_s15b.shape_id])
s15_anim.append([c_s15.shape_id, s_s15.shape_id, tb_s15.shape_id])
apply_slide_animations(s15, s15_anim)
set_speaker_notes(s15, "PoliScope delivers an institutional-grade web dashboard. Analysts can monitor global risk distributions or inspect country dossiers where 28 years of economic indicators and crisis events are synchronized.")

# =========================================================================
# SLIDE 16: 15 · FLAGSHIP INNOVATION (Live What-If Simulation Engine)
# =========================================================================
s16 = prs.slides.add_slide(blank_layout)
apply_background(s16, C_LIGHT_BG)
add_header(s16, "15 · Flagship Innovation", "The Live What-If Simulation Engine", "Moving sliders to simulate inflation shocks, recessions, and demographic strain in real time.")

img_s16 = "docs/assets/compare_hero.png"
pic_s16 = None
if os.path.exists(img_s16):
    pic_s16 = s16.shapes.add_picture(img_s16, Inches(0.8), Inches(1.8), Inches(6.8), Inches(5.1))

c_s16, s_s16 = add_card(s16, 7.8, 1.8, 4.733, 5.1, C_WHITE_CARD, C_BORDER, C_ROSE)
tb_s16 = s16.shapes.add_textbox(Inches(8.05), Inches(2.0), Inches(4.3), Inches(4.7))
tf_s16 = tb_s16.text_frame; tf_s16.word_wrap = True
p = tf_s16.paragraphs[0]
p.text = "LIVE STRESS TEST WORKFLOW"
p.font.name = 'Calibri'; p.font.size = Pt(11); p.font.bold = True; p.font.color.rgb = C_ROSE; p.space_after = Pt(8)

steps_s16 = [
    ("Live Shock Simulation", "Moving Nepal's inflation slider from 5% to 22% instantly shifts stability from -0.65 to -0.82 in under 18ms."),
    ("Dynamic Risk Gauge", "Visual meter transitions dynamically from Moderate to High Risk with alert badges."),
    ("Scenario Pinning", "Supports one-click 'Recession Shock' presets and 'Pin Scenario' bookmarking to compare counterfactuals.")
]
for title, desc in steps_s16:
    p = tf_s16.add_paragraph()
    p.text = f"• {title}: "
    p.font.name = 'Calibri'; p.font.size = Pt(9.5); p.font.bold = True; p.font.color.rgb = C_TEXT_DARK
    run = p.add_run(); run.text = desc; run.font.bold = False; run.font.color.rgb = C_TEXT_MUTED
    p.space_after = Pt(8)

apply_slide_transition(s16, "wipe", "med")
s16_anim = []
if pic_s16: s16_anim.append([pic_s16.shape_id])
s16_anim.append([c_s16.shape_id, s_s16.shape_id, tb_s16.shape_id])
apply_slide_animations(s16, s16_anim)
set_speaker_notes(s16, "Our flagship innovation is the live What-If simulation engine. Moving Nepal's inflation slider from 5% to 22% recalculates stability to -0.82 in under 18 milliseconds.")

# =========================================================================
# SLIDE 17: 16 · COMPARATIVE INTELLIGENCE
# =========================================================================
s17 = prs.slides.add_slide(blank_layout)
apply_background(s17, C_LIGHT_BG)
add_header(s17, "16 · Comparative Intelligence", "Radar Polygons & Beeswarm Spectrum", "Comparing sovereign profiles across normalized multi-dimensional radar polygons.")

img_s17 = "docs/assets/beeswarm_spectrum.png"
pic_s17 = None
if os.path.exists(img_s17):
    pic_s17 = s17.shapes.add_picture(img_s17, Inches(0.8), Inches(1.8), Inches(6.8), Inches(5.1))

c_s17, s_s17 = add_card(s17, 7.8, 1.8, 4.733, 5.1, C_WHITE_CARD, C_BORDER, C_PURPLE)
tb_s17 = s17.shapes.add_textbox(Inches(8.05), Inches(2.0), Inches(4.3), Inches(4.7))
tf_s17 = tb_s17.text_frame; tf_s17.word_wrap = True
p = tf_s17.paragraphs[0]
p.text = "BENCHMARKING CAPABILITIES"
p.font.name = 'Calibri'; p.font.size = Pt(11); p.font.bold = True; p.font.color.rgb = C_PURPLE; p.space_after = Pt(8)

comp_points = [
    ("Beeswarm Risk Spectrum", "Plots all 41 sovereign states simultaneously, revealing natural regional risk clusters."),
    ("Radar Overlays", "Compares multidimensional sovereign profiles, such as Nepal (-0.85) vs Malaysia (-0.45)."),
    ("Velocity Sparklines", "Tracks 5-year directional momentum to identify improving vs declining trajectories."),
    ("Self-Service CSV Sniffer", "Ingests custom WGI and WDI datasets with automatic schema and ISO validation.")
]
for title, desc in comp_points:
    p = tf_s17.add_paragraph()
    p.text = f"• {title}: "
    p.font.name = 'Calibri'; p.font.size = Pt(9.5); p.font.bold = True; p.font.color.rgb = C_TEXT_DARK
    run = p.add_run(); run.text = desc; run.font.bold = False; run.font.color.rgb = C_TEXT_MUTED
    p.space_after = Pt(6)

apply_slide_transition(s17, "push_left", "med")
s17_anim = []
if pic_s17: s17_anim.append([pic_s17.shape_id])
s17_anim.append([c_s17.shape_id, s_s17.shape_id, tb_s17.shape_id])
apply_slide_animations(s17, s17_anim)
set_speaker_notes(s17, "Comparative intelligence tools allow multi-country benchmarking. The beeswarm spectrum plots all 41 nations simultaneously, while radar overlays benchmark multidimensional indicators.")

# =========================================================================
# SLIDE 18: 17 · VERIFICATION & TESTING
# =========================================================================
s18 = prs.slides.add_slide(blank_layout)
apply_background(s18, C_LIGHT_BG)
add_header(s18, "17 · Verification & Testing", "100% Test Pass Rate & 18ms Latency", "Validating system functionality across unit tests, edge cases, and continuous load.")

table_s18 = s18.shapes.add_table(5, 4, Inches(0.8), Inches(1.8), Inches(11.733), Inches(2.6))
tbl18 = table_s18.table
tbl18.columns[0].width = Inches(2.2)
tbl18.columns[1].width = Inches(3.2)
tbl18.columns[2].width = Inches(4.5)
tbl18.columns[3].width = Inches(1.833)

h_s18 = ["Suite ID", "Component Verified", "Observed Verification Outcome", "Status"]
cases_s18 = [
    ["TC-01 / 02", "Data Seeding & Timeline", "Seeded 1,247 rows; rendered 4 Nepal crisis markers cleanly", "PASS ✓"],
    ["TC-03 / 04", "Sliders & Shock Presets", "Sub-20ms recalculation; gauge shifted to High Risk", "PASS ✓"],
    ["TC-05 / 06", "Pinning & CSV Sniffer", "Saved ScenarioPin rows; validated ISO-3 uploads", "PASS ✓"],
    ["LOAD QA", "500-Request Stress Test", "18ms average end-to-end API response via Joblib", "PASS ✓"]
]
for col, h in enumerate(h_s18):
    cell = tbl18.cell(0, col)
    cell.text = h
    cell.fill.solid()
    cell.fill.fore_color.rgb = C_DARK_BG
    p = cell.text_frame.paragraphs[0]
    p.font.name = 'Calibri'; p.font.size = Pt(10); p.font.bold = True; p.font.color.rgb = C_WHITE

for row, rdata in enumerate(cases_s18, start=1):
    for col, val in enumerate(rdata):
        cell = tbl18.cell(row, col)
        cell.text = val
        cell.fill.solid()
        cell.fill.fore_color.rgb = RGBColor(240, 253, 244) if col == 3 else C_WHITE
        p = cell.text_frame.paragraphs[0]
        p.font.name = 'Calibri'; p.font.size = Pt(9)
        if col == 3:
            p.font.bold = True; p.font.color.rgb = C_EMERALD
        else:
            p.font.color.rgb = C_TEXT_DARK

# 3 Stat Callouts
s18_st1 = add_stat_box(s18, 0.8, 4.65, 3.6, 2.25, "100%", "Test Pass Rate", "Automated Django test runner", C_EMERALD)
s18_st2 = add_stat_box(s18, 4.8, 4.65, 3.6, 2.25, "18 ms", "Inference Latency", "Sub-second live UI responsiveness", C_BLUE_MAIN)
s18_st3 = add_stat_box(s18, 8.8, 4.65, 3.733, 2.25, "0 Errors", "Foreign-Key Discrepancies", "Strict relational integrity verified", C_AMBER)

apply_slide_transition(s18, "push_left", "med")
apply_slide_animations(s18, [
    [table_s18.shape_id],
    s18_st1 + s18_st2 + s18_st3
])
set_speaker_notes(s18, "System reliability was verified across multiple test suites. All automated tests passed 100%, and a 500-request load test confirmed an average response time of 18 milliseconds.")

# =========================================================================
# SLIDE 19: 18 · ACADEMIC HONESTY & FUTURE VISION
# =========================================================================
s19 = prs.slides.add_slide(blank_layout)
apply_background(s19, C_LIGHT_BG)
add_header(s19, "18 · Academic Honesty & Future Vision", "Candid Limitations & Next Steps", "Actionable engineering avenues to expand PoliScope into an automated intelligence suite.")

limits_s19 = [
    ("Annual WGI Lag", "World Bank Reporting Latency", "World Bank scores arrive with a 9-12 month delay. PoliScope models structural risk, not day-to-day crises.", "Add live ACLED protest & strike event streams.", C_AMBER),
    ("Macro-Only Scope", "Non-Economic Drivers Omitted", "Coups, elections, and wars occur outside economic balance sheets.", "Deploy LLM news sentiment scoring from international news wires.", C_ROSE),
    ("41-Nation Sample", "Longitudinal Data Availability", "Focused on 41 complete nations to maintain continuous panels since 1996.", "Scale to 200+ territories via matrix factorization imputation.", C_BLUE_MAIN),
    ("Sequence Models", "Deep Learning Architectures", "Current models evaluate point-in-time annual panel slices.", "Test Temporal Fusion Transformers (TFT) for multi-year wave effects.", C_PURPLE)
]

s19_anim = []
g1_19 = []
for i, idx in enumerate([0, 1]):
    tag, title, desc, next_step, accent = limits_s19[idx]
    left = 0.8 + i * 5.95
    c, s = add_card(s19, left, 1.8, 5.75, 2.4, C_WHITE_CARD, C_BORDER, accent)
    tb = s19.shapes.add_textbox(Inches(left + 0.2), Inches(1.95), Inches(5.35), Inches(2.1))
    tf = tb.text_frame; tf.word_wrap = True
    p = tf.paragraphs[0]; p.text = tag.upper(); p.font.name = 'Calibri'; p.font.size = Pt(8.5); p.font.bold = True; p.font.color.rgb = accent; p.space_after = Pt(2)
    p = tf.add_paragraph(); p.text = title; p.font.name = 'Calibri'; p.font.size = Pt(11); p.font.bold = True; p.font.color.rgb = C_TEXT_DARK; p.space_after = Pt(4)
    p = tf.add_paragraph(); p.text = desc; p.font.name = 'Calibri'; p.font.size = Pt(8.5); p.font.color.rgb = C_TEXT_MUTED; p.space_after = Pt(4)
    p = tf.add_paragraph(); p.text = f"Next Step: {next_step}"; p.font.name = 'Calibri'; p.font.size = Pt(8.5); p.font.bold = True; p.font.color.rgb = accent
    g1_19.extend([c.shape_id, s.shape_id, tb.shape_id])
s19_anim.append(g1_19)

g2_19 = []
for i, idx in enumerate([2, 3]):
    tag, title, desc, next_step, accent = limits_s19[idx]
    left = 0.8 + i * 5.95
    c, s = add_card(s19, left, 4.4, 5.75, 2.5, C_WHITE_CARD, C_BORDER, accent)
    tb = s19.shapes.add_textbox(Inches(left + 0.2), Inches(4.55), Inches(5.35), Inches(2.2))
    tf = tb.text_frame; tf.word_wrap = True
    p = tf.paragraphs[0]; p.text = tag.upper(); p.font.name = 'Calibri'; p.font.size = Pt(8.5); p.font.bold = True; p.font.color.rgb = accent; p.space_after = Pt(2)
    p = tf.add_paragraph(); p.text = title; p.font.name = 'Calibri'; p.font.size = Pt(11); p.font.bold = True; p.font.color.rgb = C_TEXT_DARK; p.space_after = Pt(4)
    p = tf.add_paragraph(); p.text = desc; p.font.name = 'Calibri'; p.font.size = Pt(8.5); p.font.color.rgb = C_TEXT_MUTED; p.space_after = Pt(4)
    p = tf.add_paragraph(); p.text = f"Next Step: {next_step}"; p.font.name = 'Calibri'; p.font.size = Pt(8.5); p.font.bold = True; p.font.color.rgb = accent
    g2_19.extend([c.shape_id, s.shape_id, tb.shape_id])
s19_anim.append(g2_19)

apply_slide_transition(s19, "push_left", "med")
apply_slide_animations(s19, s19_anim)
set_speaker_notes(s19, "We honestly acknowledge our research limitations: annual reporting lag and macroeconomic exclusivity. In future work, we plan to integrate ACLED protest streams and LLM news sentiment.")

# =========================================================================
# SLIDE 20: CONCLUSION & DEFENSE DISCUSSION
# =========================================================================
s20 = prs.slides.add_slide(blank_layout)
apply_background(s20, C_DARK_BG)

c_s20, s_s20 = add_card(s20, 1.8, 1.2, 9.733, 4.2, C_DARK_CARD, C_BORDER_DARK, C_BLUE_LIGHT)
tb20 = s20.shapes.add_textbox(Inches(2.1), Inches(1.5), Inches(9.133), Inches(3.6))
tf20 = tb20.text_frame; tf20.word_wrap = True

p = tf20.paragraphs[0]
p.text = "CONCLUSION & DEFENSE DISCUSSION"
p.font.name = 'Calibri'; p.font.size = Pt(13); p.font.bold = True; p.font.color.rgb = C_BLUE_LIGHT; p.space_after = Pt(8)

p = tf20.add_paragraph()
p.text = "Thank You! Questions & Discussion"
p.font.name = 'Calibri'; p.font.size = Pt(24); p.font.bold = True; p.font.color.rgb = C_WHITE; p.space_after = Pt(12)

p = tf20.add_paragraph()
p.text = "Candidate: Isha Thapa Magar (RU-DS-2021-042)\n" \
         "Degree: Bachelor of Computer Science (Hons) in Data Science\n" \
         "Faculty & University: Faculty of AI & Robotics, Raffles University\n" \
         "Date: December 2024"
p.font.name = 'Calibri'; p.font.size = Pt(11); p.font.color.rgb = RGBColor(203, 213, 225); p.space_after = Pt(12)

p = tf20.add_paragraph()
p.text = "We are now open for your questions, feedback, and discussion."
p.font.name = 'Calibri'; p.font.size = Pt(11.5); p.font.bold = True; p.font.color.rgb = C_EMERALD

# 3 Summary Chips
chip1 = add_stat_box(s20, 1.8, 5.7, 3.0, 1.2, "41 NATIONS", "1,247 Country-Years", "Harmonized Panel", C_BLUE_MAIN)
chip2 = add_stat_box(s20, 5.166, 5.7, 3.0, 1.2, "0.9918 R²", "Out-of-Sample MAE 0.0484", "Temporal Accuracy", C_EMERALD)
chip3 = add_stat_box(s20, 8.533, 5.7, 3.0, 1.2, "GITHUB REPO", "github.com/pycraft7/PoliScope", "Full Source Code", C_PURPLE)

apply_slide_transition(s20, "fade", "med")
apply_slide_animations(s20, [
    [c_s20.shape_id, s_s20.shape_id, tb20.shape_id],
    chip1 + chip2 + chip3
])
set_speaker_notes(s20, "Thank you very much, esteemed panel members and supervisor. I am now honored to answer any questions regarding our methodology, data cleaning decisions, model benchmarking, or live platform architecture.")

# Save presentation
out_enhanced = "PoliScope_FYP_Defense_Presentation_Enhanced.pptx"
prs.save(out_enhanced)
print(f"Successfully saved {out_enhanced} (20 slides)!")

# Attempt to copy directly into 'PoliScope FYP Defense Presentation.pptx'
try:
    shutil.copyfile(out_enhanced, "PoliScope FYP Defense Presentation.pptx")
    print("Successfully synced to 'PoliScope FYP Defense Presentation.pptx'!")
except Exception as e:
    print(f"Note on 'PoliScope FYP Defense Presentation.pptx': {e}")
