from pptx import Presentation
from pptx.util import Inches
from pptx.oxml import parse_xml

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
s = prs.slides.add_slide(prs.slide_layouts[6])
sp1 = s.shapes.add_shape(1, Inches(1), Inches(1), Inches(3), Inches(2))
sp2 = s.shapes.add_shape(1, Inches(5), Inches(1), Inches(3), Inches(2))

# Add transition first
trans_xml = '<p:transition xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main" spd="med"><p:push dir="l"/></p:transition>'
s._element.append(parse_xml(trans_xml))

timing_xml = """<p:timing xmlns:p="http://schemas.openxmlformats.org/presentationml/2006/main">
  <p:tnLst>
    <p:par>
      <p:cTn id="1" dur="indefinite" restart="always" nodeType="tmRoot">
        <p:childTnLst>
          <p:seq concurrent="1" nextAc="seek">
            <p:cTn id="2" dur="indefinite" nodeType="mainSeq">
              <p:childTnLst>
                <p:par>
                  <p:cTn id="3" fill="hold">
                    <p:stCondLst><p:cond delay="0"/></p:stCondLst>
                    <p:childTnLst>
                      <p:par>
                        <p:cTn id="4" fill="hold">
                          <p:childTnLst>
                            <p:animEffect transition="in" filter="fade">
                              <p:cBhvr>
                                <p:cTn id="5" dur="350"/>
                                <p:tgtEl><p:spTgt spid="2"/></p:tgtEl>
                              </p:cBhvr>
                            </p:animEffect>
                            <p:set>
                              <p:cBhvr>
                                <p:cTn id="6" dur="1" fill="hold"/>
                                <p:tgtEl><p:spTgt spid="2"/></p:tgtEl>
                                <p:attrNameLst><p:attrName>style.visibility</p:attrName></p:attrNameLst>
                              </p:cBhvr>
                              <p:to><p:strVal val="visible"/></p:to>
                            </p:set>
                          </p:childTnLst>
                        </p:cTn>
                      </p:par>
                    </p:childTnLst>
                  </p:cTn>
                </p:par>
              </p:childTnLst>
            </p:cTn>
          </p:seq>
        </p:childTnLst>
      </p:cTn>
    </p:par>
  </p:tnLst>
</p:timing>"""
s._element.append(parse_xml(timing_xml))
prs.save('test_both_trans_timing.pptx')
print("Saved test_both_trans_timing.pptx!")
