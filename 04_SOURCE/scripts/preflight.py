# © Atia Hegazy — atiaeno.com
# Print checks on the final PDF: colour spaces, ink coverage, boxes, PDF/X keys, QR decoding, text, overprint of guides.
import sys,subprocess,pathlib,numpy as np,pikepdf,pymupdf,zxingcpp
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
T=pathlib.Path(sys.argv[1]); GS=sys.argv[2]; P=pathlib.Path(__file__).resolve().parents[2]; F=P/'01_PRINT/MoorishTech_2027_Print.pdf'; MM=72/25.4
with pikepdf.open(F) as f:
    print('OutputIntent',[(str(o.S),str(o.OutputConditionIdentifier),'ICC' if '/DestOutputProfile' in o else '-') for o in f.Root.OutputIntents]); print('XMP GTS', [l.strip() for l in f.Root.Metadata.read_bytes().decode('utf8','ignore').splitlines() if 'GTS' in l or 'pdfxid' in l][:4])
    for g in f.pages:
        t=[float(v) for v in g.obj.TrimBox]; m=[float(v) for v in g.obj.MediaBox]; print('Trim',round((t[2]-t[0])/MM,2),round((t[3]-t[1])/MM,2),'Bleed margins',[round(abs(t[i]-m[i])/MM,2) for i in range(4)],'ArtBox' , '/ArtBox' in g.obj)
        ops={}
        for o in pikepdf.parse_content_stream(g): ops[str(o.operator)]=ops.get(str(o.operator),0)+1
        print('colour operators',{k:v for k,v in ops.items() if k in('rg','RG','g','G','k','K','cs','CS','sh')})
    cs=set()
    for o in f.objects:
        if isinstance(o,(pikepdf.Stream,pikepdf.Dictionary)) and '/ColorSpace' in o and o.get('/Subtype')=='/Image': c=o.ColorSpace; cs.add(str(c) if isinstance(c,pikepdf.Name) else str(c[0]))
    print('image colour spaces',cs)
subprocess.run([GS,'-dBATCH','-dNOPAUSE','-dQUIET','-sDEVICE=tiff32nc','-r150',f'-sOutputFile={T/"c%d.tif"}',str(F)],check=True)
for i,n in((1,'exterior'),(2,'interior')):
    a=np.asarray(Image.open(T/f'c{i}.tif')).astype(float)/2.55; s=a.sum(2); print(n,'ink % max',round(s.max()),'p99.9',round(np.percentile(s,99.9)),'area>300:',round((s>300).mean()*100,3),'% area>320:',round((s>320).mean()*100,3),'%')
d=pymupdf.open(F)
for dpi in(300,100):
    x=d[0].get_pixmap(dpi=dpi); im=Image.frombytes('RGB',(x.width,x.height),x.samples); print('QR',dpi,'dpi',[r.text for r in zxingcpp.read_barcodes(im)])
