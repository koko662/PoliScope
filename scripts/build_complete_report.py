# -*- coding: utf-8 -*-
"""
Build Complete PoliScope FYP Report.
Preserves university styles, page margins, fonts, and inserts all content,
tables, diagrams, and screenshots into FYP Report Sample.docx.
"""

import os
import sys
import docx
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement, parse_xml
from docx.oxml.ns import nsdecls, qn

sys.path.append(os.path.dirname(os.path.abspath(__file__)))
from report_content import (
    ACKNOWLEDGEMENT_TEXT,
    ABSTRACT_TEXT,
    ABBREVIATIONS_DATA,
    TABLES_LIST_DATA,
    FIGURES_LIST_DATA,
    CHAPTER_2_CONTENT,
    TABLE_2_1_DATA,
    CHAPTER_4_EXTENSIONS,
    TABLE_4_2_DATA,
    TABLE_4_3_DATA,
    TABLE_4_4_DATA,
    TABLE_4_5_DATA,
    CHAPTER_5_CONTENT,
    REFERENCES_LIST
)

def set_cell_background(cell, fill_hex):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = parse_xml(f'<w:shd {nsdecls("w")} w:fill="{fill_hex}"/>')
    tcPr.append(shd)

def set_cell_margins(cell, top=100, bottom=100, left=150, right=150):
    tcPr = cell._tc.get_or_add_tcPr()
    tcMar = OxmlElement('w:tcMar')
    for m, val in [('top', top), ('bottom', bottom), ('left', left), ('right', right)]:
        node = OxmlElement(f'w:{m}')
        node.set(qn('w:w'), str(val))
        node.set(qn('w:type'), 'dxa')
        tcMar.append(node)
    tcPr.append(tcMar)

def insert_paragraph_before_target(target_p, text="", style='Normal', space_after=6, line_spacing=1.15, bold=False, italic=False, size_pt=12):
    p = target_p.insert_paragraph_before(style=style)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.line_spacing = line_spacing
    if text:
        r = p.add_run(text)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(size_pt)
        r.font.bold = bold
        r.font.italic = italic
    return p

def insert_image_before_target(target_p, image_path, caption="", width_in=5.8):
    if not os.path.exists(image_path):
        print(f"Warning: Image not found: {image_path}")
        return None
    p_img = target_p.insert_paragraph_before()
    p_img.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p_img.paragraph_format.space_before = Pt(8)
    p_img.paragraph_format.space_after = Pt(4)
    r = p_img.add_run()
    r.add_picture(image_path, width=Inches(width_in))
    
    if caption:
        p_cap = target_p.insert_paragraph_before()
        p_cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p_cap.paragraph_format.space_after = Pt(10)
        r_cap = p_cap.add_run(caption)
        r_cap.font.name = 'Times New Roman'
        r_cap.font.size = Pt(10)
        r_cap.font.italic = True
        r_cap.font.bold = True
    return p_img

def create_table_before_target(doc, target_p, data, col_widths=None, has_header=True):
    rows_cnt = len(data)
    cols_cnt = len(data[0])
    table = doc.add_table(rows=rows_cnt, cols=cols_cnt)
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    table.autofit = False

    for r_idx, row_data in enumerate(data):
        row = table.rows[r_idx]
        is_hdr = (r_idx == 0 and has_header)
        for c_idx, val in enumerate(row_data):
            cell = row.cells[c_idx]
            cell.text = str(val)
            set_cell_margins(cell, top=100, bottom=100, left=130, right=130)
            if is_hdr:
                set_cell_background(cell, "2B6CB0")
                for p in cell.paragraphs:
                    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
                    for r in p.runs:
                        r.font.name = 'Times New Roman'
                        r.font.bold = True
                        r.font.size = Pt(9.5)
                        r.font.color.rgb = RGBColor(255, 255, 255)
            else:
                bg = "F7FAFC" if (r_idx % 2 == 1) else "FFFFFF"
                set_cell_background(cell, bg)
                for p in cell.paragraphs:
                    for r in p.runs:
                        r.font.name = 'Times New Roman'
                        r.font.size = Pt(9.0)
                        r.font.color.rgb = RGBColor(45, 55, 72)
            if col_widths and c_idx < len(col_widths):
                cell.width = Inches(col_widths[c_idx])

    # Insert table before target paragraph in XML
    target_p._p.addprevious(table._tbl)
    return table

def remove_element(el):
    el.getparent().remove(el)

def main():
    print("Opening FYP Report Sample_Backup.docx...")
    doc = docx.Document('FYP Report Sample_Backup.docx')

    # Identify primary anchors
    anchors = {}
    for i, p in enumerate(doc.paragraphs):
        txt = p.text.strip()
        if txt in ['ACKNOWLEDGEMENT', 'ABSTRACT', 'TABLE OF CONTENTS', 'CHAPTER 1 INTRODUCTION', 
                    'CHAPTER 2 LITERATURE REVIEW', 'CHAPTER 3 SYSTEM ANALYSIS AND DESIGN', 
                    'CHAPTER 4 IMPLEMENTATION AND TESTING', '4.5              Feature Selection and Engineering', 
                    'REFERENCES']:
            anchors[txt] = p

    # 1. Update Acknowledgement (insert before ABSTRACT anchor)
    print("Writing Acknowledgement...")
    p_abs_anchor = anchors['ABSTRACT']
    for t in ACKNOWLEDGEMENT_TEXT:
        insert_paragraph_before_target(p_abs_anchor, t, space_after=6)
    insert_paragraph_before_target(p_abs_anchor, "", space_after=12)

    # 2. Update Abstract (insert before TABLE OF CONTENTS anchor)
    print("Writing Abstract...")
    p_toc_anchor = anchors['TABLE OF CONTENTS']
    insert_paragraph_before_target(p_toc_anchor, ABSTRACT_TEXT, space_after=12)

    # 3. Update List of Tables (Table 4)
    print("Updating List of Tables...")
    t_tables = doc.tables[4]
    while len(t_tables.rows) > 1:
        t_tables._tbl.remove(t_tables.rows[-1]._tr)
    for t_id, title, pg in TABLES_LIST_DATA:
        row = t_tables.add_row()
        row.cells[0].text = t_id
        row.cells[1].text = title
        row.cells[2].text = pg
        for c in row.cells:
            set_cell_margins(c)
            for p in c.paragraphs:
                for r in p.runs:
                    r.font.name = 'Times New Roman'
                    r.font.size = Pt(10)

    # 4. Update List of Figures (Table 5)
    print("Updating List of Figures...")
    t_figs = doc.tables[5]
    while len(t_figs.rows) > 1:
        t_figs._tbl.remove(t_figs.rows[-1]._tr)
    for f_id, title, pg in FIGURES_LIST_DATA:
        row = t_figs.add_row()
        row.cells[0].text = f_id
        row.cells[1].text = title
        row.cells[2].text = pg
        for c in row.cells:
            set_cell_margins(c)
            for p in c.paragraphs:
                for r in p.runs:
                    r.font.name = 'Times New Roman'
                    r.font.size = Pt(10)

    # 5. Update List of Abbreviations & Symbols (Table 6)
    print("Updating List of Abbreviations...")
    t_abbr = doc.tables[6]
    while len(t_abbr.rows) > 0:
        t_abbr._tbl.remove(t_abbr.rows[-1]._tr)
    for a_code, dash, desc in ABBREVIATIONS_DATA:
        row = t_abbr.add_row()
        row.cells[0].text = a_code
        row.cells[1].text = dash
        row.cells[2].text = desc
        for c in row.cells:
            set_cell_margins(c, top=50, bottom=50)
            for p in c.paragraphs:
                for r in p.runs:
                    r.font.name = 'Times New Roman'
                    r.font.size = Pt(10)

    # 6. Populate Chapter 2: Literature Review
    print("Populating Chapter 2 (Literature Review)...")
    target_c3 = anchors['CHAPTER 3 SYSTEM ANALYSIS AND DESIGN']
    c2_anchor = anchors['CHAPTER 2 LITERATURE REVIEW']
    
    # Remove old empty heading paragraphs between Chapter 2 and Chapter 3
    curr = c2_anchor._p.getnext()
    while curr is not None and curr != target_c3._p:
        nxt = curr.getnext()
        remove_element(curr)
        curr = nxt

    # Now insert Chapter 2 sections before target_c3
    for sec_key in ["2.1", "2.2", "2.3", "2.4", "2.5", "2.6", "2.7", "2.8"]:
        sec_info = CHAPTER_2_CONTENT[sec_key]
        insert_paragraph_before_target(target_c3, sec_info["title"], style='Heading 2', space_after=8, bold=True, size_pt=14)
        for para_text in sec_info["paragraphs"]:
            insert_paragraph_before_target(target_c3, para_text, space_after=6, size_pt=12)
        
        # Insert Table 2.1 under section 2.6
        if sec_key == "2.6":
            insert_paragraph_before_target(target_c3, "Table 2.1: Comparative Analysis of Political Stability Assessment Methodologies", space_after=4, bold=True, italic=True, size_pt=10.5)
            create_table_before_target(doc, target_c3, TABLE_2_1_DATA, col_widths=[1.5, 1.8, 1.8, 1.9])
            insert_paragraph_before_target(target_c3, "", space_after=6)

    # 7. Insert Diagrams into Chapter 3
    print("Inserting Chapter 3 Diagrams...")
    for p in doc.paragraphs:
        txt = p.text.strip()
        if txt == "3.4 System Architecture":
            insert_image_before_target(p, "generated_figures/figure_3_1_architecture.png", "Figure 3.1: PoliScope High-Level System Architecture", width_in=5.8)
            insert_image_before_target(p, "generated_figures/figure_3_2_workflow.png", "Figure 3.2: System Architecture Component Interaction Workflow Diagram", width_in=5.8)
        elif txt == "3.5 System Flowchart and Data Pipeline":
            insert_image_before_target(p, "generated_figures/figure_3_3_pipeline_flowchart.png", "Figure 3.3: Data Ingestion and Machine Learning Pipeline Flowchart", width_in=5.8)
        elif "Figure 3.4: Use Case Diagram of PoliScope" in txt:
            p.text = ""
            insert_image_before_target(p, "generated_figures/figure_3_4_use_case.png", "Figure 3.4: Use Case Diagram of PoliScope Web Application", width_in=5.6)
        elif "Figure 3.5: Activity Diagram for Political Stability Prediction" in txt:
            p.text = ""
            insert_image_before_target(p, "generated_figures/figure_3_5_activity_diagram.png", "Figure 3.5: Activity Diagram: Political Stability Prediction Workflow", width_in=5.5)
        elif "Figure 3.6: Level 1 Data Flow Diagram of PoliScope" in txt:
            p.text = ""
            insert_image_before_target(p, "generated_figures/figure_3_6_dfd_level1.png", "Figure 3.6: Level 1 Data Flow Diagram (DFD) of PoliScope", width_in=5.6)
        elif "Figure 3.7: Conceptual Entity Relationship Diagram for PoliScope" in txt:
            p.text = ""
            insert_image_before_target(p, "generated_figures/figure_3_7_erd.png", "Figure 3.7: Entity Relationship Diagram (ERD) of PoliScope Database", width_in=5.6)

    # 8. Update Chapter 4 EDA figures
    print("Updating Chapter 4 EDA figures...")
    for p in doc.paragraphs:
        txt = p.text.strip()
        if "Figure 4.1: Historical political stability heat map" in txt:
            p.text = ""
            insert_image_before_target(p, "generated_figures/figure_4_1_stability_heatmap.png", "Figure 4.1: Historical Political Stability Heatmap Across Sovereign Nations (1996 - 2024)", width_in=5.8)
        elif "Figure 4.2: Historical Political Stability Trend" in txt:
            p.text = ""
            insert_image_before_target(p, "generated_figures/figure_4_2_trend_analysis.png", "Figure 4.2: Historical Political Stability Trajectories and Crisis Event Shocks", width_in=5.8)
        elif "Figure 4.3: Correlation Heatmap" in txt:
            p.text = ""
            insert_image_before_target(p, "generated_figures/figure_4_3_correlation_matrix.png", "Figure 4.3: Empirical Pearson Correlation Matrix: Governance and Macroeconomics", width_in=5.2)

    # 9. Populate Chapter 4 (4.5 to 4.12) & Chapter 5
    print("Populating Chapter 4 (4.5 - 4.12) and Chapter 5...")
    target_ref = anchors['REFERENCES']
    target_4_5 = anchors['4.5              Feature Selection and Engineering']

    # Remove empty placeholder paragraphs between 4.5 and REFERENCES
    curr = target_4_5._p
    while curr is not None and curr != target_ref._p:
        nxt = curr.getnext()
        remove_element(curr)
        curr = nxt

    # Insert complete 4.5 through 4.12 before target_ref
    for sec_key in ["4.5", "4.6", "4.7", "4.8", "4.9", "4.10", "4.11", "4.12"]:
        sec_info = CHAPTER_4_EXTENSIONS[sec_key]
        insert_paragraph_before_target(target_ref, sec_info["title"], style='Heading 2', space_after=8, bold=True, size_pt=14)
        
        for para_text in sec_info["paragraphs"]:
            insert_paragraph_before_target(target_ref, para_text, space_after=6, size_pt=12)

        if sec_key == "4.5":
            insert_paragraph_before_target(target_ref, "Table 4.2: Machine Learning Feature Transformations and Engineering Parameters", space_after=4, bold=True, italic=True, size_pt=10.5)
            create_table_before_target(doc, target_ref, TABLE_4_2_DATA, col_widths=[1.3, 1.6, 1.8, 2.3])
            insert_paragraph_before_target(target_ref, "", space_after=6)
        
        elif sec_key == "4.6":
            insert_paragraph_before_target(target_ref, "Table 4.3: Model Training and Out-of-Sample Testing Dataset Split Specifications", space_after=4, bold=True, italic=True, size_pt=10.5)
            create_table_before_target(doc, target_ref, TABLE_4_3_DATA, col_widths=[1.5, 1.3, 1.2, 1.0, 2.0])
            insert_paragraph_before_target(target_ref, "", space_after=6)
        
        elif sec_key == "4.8":
            insert_image_before_target(target_ref, "docs/assets/dashboard_hero.png", "Figure 4.4: PoliScope Global Overview and Geopolitical Risk Matrix User Interface", width_in=5.8)
            insert_image_before_target(target_ref, "docs/assets/explorer_hero.png", "Figure 4.5: Country Explorer Deep-Dive and Historical Milestone Interface", width_in=5.8)
            insert_image_before_target(target_ref, "docs/assets/beeswarm_spectrum.png", "Figure 4.6: Multi-Country Beeswarm Risk Distribution Spectrum", width_in=5.8)
            insert_image_before_target(target_ref, "docs/assets/compare_hero.png", "Figure 4.7: Cross-Country Comparative Radar and Macroeconomic Spectrum UI", width_in=5.8)

        elif sec_key == "4.9":
            insert_paragraph_before_target(target_ref, "Table 4.4: Comprehensive Functional Test Cases and System Verification Results", space_after=4, bold=True, italic=True, size_pt=10.5)
            create_table_before_target(doc, target_ref, TABLE_4_4_DATA, col_widths=[0.8, 1.4, 1.5, 1.5, 1.3, 0.7])
            insert_paragraph_before_target(target_ref, "", space_after=6)

        elif sec_key == "4.10":
            insert_paragraph_before_target(target_ref, "Table 4.5: Quantitative Machine Learning Model Performance Benchmarks (R², MAE, RMSE)", space_after=4, bold=True, italic=True, size_pt=10.5)
            create_table_before_target(doc, target_ref, TABLE_4_5_DATA, col_widths=[1.8, 0.9, 0.9, 0.9, 2.5])
            insert_paragraph_before_target(target_ref, "", space_after=6)
            insert_image_before_target(target_ref, "generated_figures/figure_4_11_actual_vs_predicted.png", "Figure 4.8: Model Evaluation: Actual vs. Predicted Political Stability (Residual Scatter Plot)", width_in=5.5)
            insert_image_before_target(target_ref, "generated_figures/figure_4_12_feature_importance.png", "Figure 4.9: Feature Importance Hierarchy for Political Stability Prediction", width_in=5.5)

    # 10. Insert Chapter 5: Conclusion and Future Work before target_ref
    print("Writing Chapter 5 (Conclusion and Future Work)...")
    insert_paragraph_before_target(target_ref, "CHAPTER 5 CONCLUSION AND FUTURE WORK", style='Heading 1', space_after=14, bold=True, size_pt=18)
    for sec_key in ["5.1", "5.2", "5.3", "5.4", "5.5", "5.6"]:
        sec_info = CHAPTER_5_CONTENT[sec_key]
        insert_paragraph_before_target(target_ref, sec_info["title"], style='Heading 2', space_after=8, bold=True, size_pt=14)
        for para_text in sec_info["paragraphs"]:
            insert_paragraph_before_target(target_ref, para_text, space_after=6, size_pt=12)

    # 11. Replace References with 23 genuine IEEE citations
    print("Updating References section...")
    curr = target_ref._p.getnext()
    while curr is not None:
        nxt = curr.getnext()
        remove_element(curr)
        curr = nxt

    # Insert references after target_ref
    for ref_str in REFERENCES_LIST:
        p_ref = doc.add_paragraph(style='Normal')
        p_ref.paragraph_format.space_after = Pt(4)
        p_ref.paragraph_format.line_spacing = 1.15
        r = p_ref.add_run(ref_str)
        r.font.name = 'Times New Roman'
        r.font.size = Pt(10)

    # Save final assembled document
    out_file = 'FYP Report Sample.docx'
    doc.save(out_file)
    print(f"SUCCESS: Complete report assembled and saved to '{out_file}'!")

if __name__ == '__main__':
    main()
