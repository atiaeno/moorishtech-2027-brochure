# © Atia Hegazy — atiaeno.com
# Writes 05_QA/Fold_Map.pdf (A4 landscape) with the real panels, folds and folding order.
import sys,pathlib; from playwright.sync_api import sync_playwright
R=pathlib.Path(__file__).resolve().parents[1]; P=R.parent
def sheet(img,t,ps):
    x=0; h=''
    for n,w,d in ps: h+=f'<div class="l" style="left:{x/2.97}%;width:{w/2.97}%"><b>{n}</b><span>{w} mm</span><em>{d}</em></div>'; x+=w
    f=''.join(f'<i style="left:{v/2.97}%"></i>' for v in(ps[0][1],ps[0][1]+ps[1][1]))
    return f'<figure><h2>{t}</h2><div class="s"><img src="{(P/"02_DIGITAL"/img).as_uri()}">{f}</div><div class="ls">{h}</div></figure>'
H=f'''<!doctype html><meta charset=utf-8><style>@font-face{{font-family:C;src:url({(R/"assets/fonts/Cairo-SemiBold.ttf").as_uri()})}}@font-face{{font-family:C;font-weight:900;src:url({(R/"assets/fonts/Cairo-Black.ttf").as_uri()})}}
@page{{size:297mm 210mm;margin:0}}*{{margin:0;box-sizing:border-box}}body{{font:9pt/1.4 C;color:#0B1F3A;padding:9mm 12mm;width:297mm;height:209mm}}h1{{font-size:17pt;font-weight:900}}h2{{font-size:10.5pt;font-weight:900;margin:1.5mm 0}}
.r{{display:flex;gap:9mm}}figure{{width:132mm}}.s{{position:relative;border:.2mm solid #889}}.s img{{width:100%;display:block}}.s i{{position:absolute;top:-2mm;bottom:-2mm;border-left:.5mm dashed #e0218a}}.ls{{position:relative;height:15mm}}.l{{position:absolute;text-align:center;padding-top:1.5mm;line-height:1.3}}.l b{{font-weight:900;font-size:11pt}}.l span{{margin-left:1.5mm}}.l em{{display:block;font-style:normal;font-size:8pt}}
.st{{width:150mm;display:block}}li{{margin-bottom:.8mm}}</style>
<h1>MoorishTech 2027: fold map (not for printing)</h1><p>Provisional roll fold, right-to-left opening. Flat trim 297 × 210 mm, 3 mm bleed on all sides. Pink dashed lines are the folds; they are not in the print file.</p>
<div class="r">{sheet("Exterior.png","Exterior (PDF page 1)",[("Face 1",100,"front cover"),("Face 6",100,"back, QR"),("Face 5",97,"flap, folds in first")])}{sheet("Interior.png","Interior (PDF page 2)",[("Face 4",97,"behind Face 5"),("Face 3",100,"behind Face 6"),("Face 2",100,"behind Face 1")])}</div>
<div class="r" style="align-items:center;margin-top:1mm"><img class="st" src="{(P/"03_MOCKUP/MoorishTech_2027_Folding_Steps.png").as_uri()}"><ol style="padding-left:5mm;flex:1"><li>Closed: Face 1 in front, Face 6 behind, spine on the right.</li><li>Cover opens to the right: Face 2, with the Face 5 flap beside it.</li><li>Flap opens to the left: Faces 2, 3, 4 read right to left.</li><li>Duplex: flip on the <b>short edge</b> (left-right), so Face 2 lands behind Face 1.</li><li>If the printer uses other panel widths or an accordion fold, the layout must be adjusted.</li></ol></div>'''
t=R/'.fold.html'; t.write_text(H,'utf8')
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',headless=True); g=b.new_page(); g.goto(t.as_uri()); g.wait_for_timeout(400); g.pdf(path=str(P/'05_QA/Fold_Map.pdf'),prefer_css_page_size=True,print_background=True); b.close()
t.unlink()
