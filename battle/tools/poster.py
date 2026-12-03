"""Original retro print backdrop, drawn using pixel polygons and rectangles."""
from PIL import Image,ImageDraw
from pathlib import Path
import random, math
out=Path(__file__).resolve().parents[1]/'assets'; random.seed(1971)
W,H=384,216; im=Image.new('RGB',(W,H),'#7a3028');d=ImageDraw.Draw(im)
C=['#281e1b','#432821','#672b25','#84362c','#a84b35','#be6340','#d3a268','#e9c88b']
# Large rising sun, halftone stepped edges, converging geometry. Strong contrast behind the portrait.
cx,cy=280,100;radius=91
d.ellipse((cx-radius,cy-radius,cx+radius,cy+radius),fill=C[6]);
for j in range(12):
 a=(j/12)*math.tau; b=a+.14; pts=[(cx,cy),(round(cx+390*math.cos(a)),round(cy+390*math.sin(a))),(round(cx+390*math.cos(b)),round(cy+390*math.sin(b)))];d.polygon(pts,fill=C[5] if j%2 else C[4])
d.ellipse((cx-72,cy-72,cx+72,cy+72),fill=C[6]);d.ellipse((cx-66,cy-66,cx+66,cy+66),fill=C[7]);
# print speckling: deliberately sparse, not random gradients
for y in range(H):
 for x in range(W):
  if random.random()<.028:
   old=im.getpixel((x,y)); im.putpixel((x,y),tuple(max(0,v-18) for v in old))
# Industrial skyline on horizon, different depths
for tier,(base,colors) in enumerate([(193,(C[3],C[2])),(211,(C[1],C[0]))]):
 x=0
 while x<W:
  w=random.randint(12,29);h=random.randint(15,54)-(tier*4);y=base-h
  d.rectangle((x,y,x+w,base),fill=colors[0]);d.polygon([(x,y),(x+w//2,y-8),(x+w,y)],fill=colors[1]);
  if random.random()<.62:
   k=x+random.randint(2,max(2,w-5));ch=random.randint(12,30);d.rectangle((k,y-ch,k+3,y),fill=colors[1]);d.rectangle((k-1,y-ch,k+4,y-ch+2),fill=colors[1])
  for yy in range(y+5,base-3,7):
   for xx in range(x+4,x+w-2,7):
    if random.random()<.62:d.rectangle((xx,yy,xx+2,yy+2),fill=C[4] if tier==0 else C[5])
  x+=w+random.randint(1,6)
# Foreground line and two fictional pennants.
d.rectangle((0,209,W,216),fill=C[0]);
for x,y,s in [(210,137,1),(370,119,1)]:
 d.rectangle((x,y,x+1,216),fill=C[0]);d.polygon([(x+2,y+2),(x+18,y+3),(x+15,y+9),(x+19,y+15),(x+2,y+14)],fill=C[2]);d.rectangle((x+4,y+4,x+7,y+11),fill=C[6])
im.save(out/'poster-bg.png')
