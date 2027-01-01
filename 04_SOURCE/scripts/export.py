# © Atia Hegazy — atiaeno.com
# RGB master -> PDF/X-4 CMYK print file, light digital PDF and PNG previews.
# Usage: python export.py <work dir with rgb.pdf> <gswin64c.exe>
import sys,subprocess,pathlib,os,pikepdf,pymupdf
from PIL import Image
T=pathlib.Path(sys.argv[1]); GS=sys.argv[2]; R=pathlib.Path(__file__).resolve().parent.parent; P=R.parent; MM=72/25.4
ICC=(R/'assets/icc/PSOcoated_v3.icc').as_posix()
(T/'x4.ps').write_text(f"""%!
[ /Title (MoorishTech 2027 trifold) /Trapped /False /DOCINFO pdfmark
[/_objdef {{icc}} /type /stream /OBJ pdfmark
[{{icc}} << /N 4 >> /PUT pdfmark
[{{icc}} ({ICC}) (r) file /PUT pdfmark
[/_objdef {{oi}} /type /dict /OBJ pdfmark
[{{oi}} << /Type /OutputIntent /S /GTS_PDFX /OutputCondition (Coated paper, FOGRA51) /OutputConditionIdentifier (FOGRA51) /RegistryName (http://www.color.org) /Info (PSO Coated v3) /DestOutputProfile {{icc}} >> /PUT pdfmark
[{{Catalog}} << /OutputIntents [ {{oi}} ] >> /PUT pdfmark
""")
out=P/'01_PRINT/MoorishTech_2027_Print.pdf'
def gs(*a): 
    r=subprocess.run([GS,'-dBATCH','-dNOPAUSE','-dQUIET',f'--permit-file-read={ICC}',*a],capture_output=True,text=True); print((r.stdout+r.stderr).strip()[:1500]); r.check_returncode()
gs('-sDEVICE=pdfwrite','-dPDFX=4','-dCompatibilityLevel=1.6','-sColorConversionStrategy=CMYK','-sProcessColorModel=DeviceCMYK',f'-sOutputICCProfile={ICC}','-dRenderIntent=1','-dBlackPtComp=1','-dEmbedAllFonts=true','-dSubsetFonts=true','-dAutoRotatePages=/None',
   '-dDownsampleColorImages=false','-dDownsampleGrayImages=false','-dAutoFilterColorImages=false','-dColorImageFilter=/FlateEncode','-dAutoFilterGrayImages=false','-dGrayImageFilter=/FlateEncode',f'-sOutputFile={out}',str(T/'x4.ps'),str(T/'rgb.pdf'))
with pikepdf.open(out,allow_overwriting_input=True) as f:
    for g in f.pages:
        m=[float(v) for v in g.mediabox]; print('media mm',[round((m[i+2]-m[i])/MM,3) for i in(0,1)])
        for k in('ArtBox','CropBox'):
            if '/'+k in g.obj: del g.obj['/'+k]
        g.obj.BleedBox=m; g.obj.TrimBox=[m[0]+3*MM,m[1]+3*MM,m[2]-3*MM,m[3]-3*MM]
    # QR (drawn as strokes): use black ink only, so a small registration shift cannot blur it
    g=f.pages[0]; n=0; new=[]
    for o in pikepdf.parse_content_stream(g):
        if str(o.operator)=='K' and float(o.operands[3])>.9 and sum(map(float,o.operands))>2.7: o=pikepdf.ContentStreamInstruction([0,0,0,1],o.operator); n+=1
        new.append(o)
    print('QR strokes set to black ink only:',n); g.obj.Contents=f.make_stream(pikepdf.unparse_content_stream(new)); f.save(out)
# digital version: trimmed page, RGB, images at 200 ppi as JPEG, text stays live
d=pymupdf.open(T/'rgb.pdf'); d.rewrite_images(dpi_threshold=220,dpi_target=200,quality=88); d.save(T/'dig.pdf',garbage=4,deflate=True); d.close()
with pikepdf.open(T/'dig.pdf') as f:
    for g in f.pages:
        b=[float(v) for v in g.obj.TrimBox]
        for k in('MediaBox','CropBox','TrimBox','BleedBox'): g.obj['/'+k]=b
    f.docinfo['/Title']='MoorishTech 2027'; f.save(T/'digital_final.pdf')
d=pymupdf.open(T/'rgb.pdf')
for g,n in zip(d,('Exterior','Interior')):
    x=g.get_pixmap(dpi=300); im=Image.frombytes('RGB',(x.width,x.height),x.samples); im.save(T/f'{n}_bleed.png',dpi=(300,300))
    b=round(3/25.4*300); im.crop((b,b,im.width-b,im.height-b)).resize((3508,2480),Image.LANCZOS).save(P/f'02_DIGITAL/{n}.png',dpi=(300,300),optimize=True)
import shutil
try: shutil.copyfile(T/'digital_final.pdf',P/'02_DIGITAL/MoorishTech_2027_Digital.pdf')
except PermissionError: print('LOCKED: digital PDF is open in another program; new copy is in',T/'digital_final.pdf')
