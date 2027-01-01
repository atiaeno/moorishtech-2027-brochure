# © Atia Hegazy — atiaeno.com
# Renders mockup8.html to Exterior.png and Interior.png (A4, 300 dpi), and checks margins and the QR code.
import io,pathlib,zxingcpp
from PIL import Image
from playwright.sync_api import sync_playwright
H=pathlib.Path(__file__).resolve().parent
JS='''()=>{const k=96/25.4,o=[];document.querySelectorAll('[data-p]').forEach(e=>{const s=e.closest('.sheet').getBoundingClientRect(),[a,b]=e.dataset.p.split(',').map(Number);const w=document.createTreeWalker(e,4);let n;while(n=w.nextNode()){if(!n.data.trim())continue;const g=document.createRange();g.selectNodeContents(n);for(const r of g.getClientRects()){const l=(s.right?r.left-s.left:0)/k,q=(r.right-s.left)/k,t=(r.top-s.top)/k,d=(r.bottom-s.top)/k;if(l<Math.max(a,3)+5||q>Math.min(b,300)-5||t<8||d>209)o.push([n.data.trim(),l.toFixed(1),q.toFixed(1),t.toFixed(1),d.toFixed(1)])}}});return o}'''
with sync_playwright() as p:
    b=p.chromium.launch(channel='chrome',headless=True); g=b.new_page(viewport={'width':1146,'height':1634},device_scale_factor=3.125); bad=[]
    g.on('requestfailed',lambda r:bad.append(r.url)); g.goto((H/'mockup8.html').as_uri()); g.evaluate('document.fonts.ready'); g.wait_for_timeout(400)
    print('missing',bad,'fonts',g.evaluate("[...document.fonts].map(f=>f.family+' '+f.status)")); print('margin problems',ascii(g.evaluate(JS)))
    for i,n in(('exterior','Exterior'),('interior','Interior')):
        im=Image.open(io.BytesIO(g.locator('#'+i).screenshot())).convert('RGB'); k=35; im=im.crop((k,k,im.width-k,im.height-k)).resize((3508,2480),Image.LANCZOS); im.save(H/f'{n}.png',dpi=(300,300)); print(n,[r.text for r in zxingcpp.read_barcodes(im)])
    b.close()
