# © Atia Hegazy — atiaeno.com
# Builds the orange mockup from brochure-orange.html. Needs Chrome, playwright, segno, pymupdf.
import sys,os,re,io,pathlib
R=pathlib.Path(__file__).resolve().parent.parent; P=R.parent; T=pathlib.Path(sys.argv[1])
import segno, pymupdf
from playwright.sync_api import sync_playwright
URL='https://wa.me/212708252500'   # change here if the WhatsApp number changes
q=segno.make(URL,error='q',boost_error=False); b=io.BytesIO(); q.save(b,kind='svg',border=4,xmldecl=False,dark='#000000',light='#ffffff',omitsize=True)
(R/'assets/brand/qr-whatsapp.svg').write_bytes(b.getvalue())
h=(R/'brochure-orange.html').read_text('utf8').replace('<!--QR-->',b.getvalue().decode())
t=R/'.build.html'; t.write_text(h,'utf8')
with sync_playwright() as p:
    br=p.chromium.launch(channel='chrome',headless=True); pg=br.new_page(); miss=[]
    pg.on('requestfailed',lambda r:miss.append(r.url)); pg.goto(t.as_uri()); pg.evaluate('document.fonts.ready')
    pg.emulate_media(media='print'); pg.wait_for_timeout(500)
    print('missing',miss)
    # text overflow / safe-margin check, in trimmed panel mm
    for r in pg.evaluate('''()=>{const k=96/25.4,o=[];document.querySelectorAll('.p').forEach(p=>{const b=p.getBoundingClientRect();const w=document.createTreeWalker(p,4);let n;while(n=w.nextNode()){if(!n.data.trim())continue;const g=document.createRange();g.selectNodeContents(n);for(const r of g.getClientRects()){const l=(r.left-b.left)/k,rr=(b.right-r.right)/k,t=(r.top-b.top)/k,d=(b.bottom-r.bottom)/k;if(Math.min(l,rr)<4.95||Math.min(t,d)<5)o.push([p.className,n.data.trim().slice(0,30),l.toFixed(1),rr.toFixed(1),t.toFixed(1),d.toFixed(1)])}}});return o}'''): print('MARGIN',ascii(r))
    pg.pdf(path=str(T/'rgb_orange.pdf'),prefer_css_page_size=True,print_background=True); br.close()
t.unlink()
import pikepdf
MM=72/25.4
with pikepdf.open(T/'rgb_orange.pdf',allow_overwriting_input=True) as f:
    assert len(f.pages)==2
    for g in f.pages:
        top=float(g.mediabox[3]); x0,y1=1*MM,top-1*MM; m=[x0,y1-216*MM,x0+303*MM,y1]; tr=[m[0]+3*MM,m[1]+3*MM,m[2]-3*MM,m[3]-3*MM]
        g.obj.MediaBox=m; g.obj.CropBox=m; g.obj.BleedBox=m; g.obj.TrimBox=tr
    f.save(T/'rgb_orange.pdf')
d=pymupdf.open(T/'rgb_orange.pdf'); print('pages',len(d),[tuple(round(v/72*25.4,2) for v in(x.rect.width,x.rect.height)) for x in d])
for x,n in zip(d,('ext','int')): x.get_pixmap(dpi=int(sys.argv[2]) if len(sys.argv)>2 else 130).save(T/f'orange_{n}.png')
