from PIL import Image,ImageDraw,ImageFont
import numpy as np, cv2, pathlib, cairosvg
root=pathlib.Path(__file__).resolve().parents[1]; out=root/'public/brand'
import sys
src=Image.open(sys.argv[1]).convert('RGB'); a=np.array(src); v=a.max(axis=2); mask=(v>85).astype('uint8')*255
# trace original source, preserving letter outlines and counter shapes
regions=[(150,205,'#9c168d'),(210,260,'#1746d3'),(262,307,'#fa2328'),(308,354,'#ffe700'),(360,415,'#46bf77'),(430,935,'#ffffff')]
def path(mask):
 cs,h=cv2.findContours(mask,cv2.RETR_CCOMP,cv2.CHAIN_APPROX_SIMPLE); parts=[]
 for c in cs:
  if cv2.contourArea(c)<5:continue
  q=cv2.approxPolyDP(c,0.75,True).reshape(-1,2)
  parts.append('M'+' L'.join(f'{x} {y}' for x,y in q)+' Z')
 return ' '.join(parts)
paths=[]
for l,r,col in regions:
 m=mask.copy();m[:,:l]=0;m[:,r:]=0;m[:420]=0;m[670:]=0;paths.append((path(m),col))
for variant in ['white','black','color','color-dark']:
 for icon in [False,True]:
  name=('icon-' if icon else 'logo-')+variant; view='145 425 270 240' if icon else '150 425 780 245'
  ps=paths[:5] if icon else paths
  body=''.join(f'<path fill="{("#fff" if variant=="white" else "#111" if variant=="black" or (variant=="color-dark" and c=="#ffffff") else c)}" fill-rule="evenodd" d="{p}"/>' for p,c in ps)
  svg=f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{view}">{body}</svg>'
  (out/(name+'.svg')).write_text(svg)
  cairosvg.svg2png(bytestring=svg.encode(),write_to=str(out/(name+'.png')),output_width=512 if icon else 1200)
# square favicon on dark background
im=Image.new('RGBA',(512,512),'#101117'); mark=Image.open(out/'icon-color.png').convert('RGBA');mark.thumbnail((390,390)); im.alpha_composite(mark,((512-mark.width)//2,(512-mark.height)//2));im.save(out/'app-icon.png');im.save(root/'public/favicon.ico',sizes=[(16,16),(32,32),(48,48)])
share=Image.new('RGB',(1200,630),'#101117');d=ImageDraw.Draw(share); colors=['#9c168d','#1746d3','#fa2328','#ffe700','#46bf77'];
for i,c in enumerate(colors):d.rectangle((i*240,0,(i+1)*240,9),fill=c)
logo=Image.open(out/'logo-color.png').convert('RGBA');logo.thumbnail((390,150));share.paste(logo,(75,65),logo)
f='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'; g='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf';d.text((75,260),'Build what’s next.',font=ImageFont.truetype(f,76),fill='white');d.text((78,385),'Technology. Creative. Growth.',font=ImageFont.truetype(g,37),fill='#aeb5c5');d.text((78,540),'BMC PINNACLE TECH',font=ImageFont.truetype(f,22),fill='#aeb5c5');share.save(out/'social-share.png')
