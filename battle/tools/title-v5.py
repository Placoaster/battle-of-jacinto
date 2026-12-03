"""Original pixel-grid title logo and emblem; no image generation model."""
from PIL import Image, ImageDraw, ImageChops
from pathlib import Path
import math, random
A=Path(__file__).resolve().parents[1]/'assets'
letters={
'J':['..#######','..#######','.....###.','.....###.','.....###.','.....###.','.....###.','###..###.','###..###.','.######..','..####...'],
'A':['..#####..','.#######.','###...###','###...###','###...###','#########','#########','###...###','###...###','###...###','###...###'],
'C':['..######.','.########','###......','###......','###......','###......','###......','###......','###......','.########','..######.'],
'I':['#######','#######','..###..','..###..','..###..','..###..','..###..','..###..','..###..','#######','#######'],
'N':['###...###','####..###','####..###','#####.###','###.#.###','###.#####','###..####','###..####','###...###','###...###','###...###'],
'T':['#########','#########','...###...','...###...','...###...','...###...','...###...','...###...','...###...','...###...','...###...'],
'O':['..#####..','.#######.','###...###','###...###','###...###','###...###','###...###','###...###','###...###','.#######.','..#####..']}
small={'T':['#####','..#..','..#..','..#..','..#..'],'H':['#...#','#...#','#####','#...#','#...#'],'E':['#####','#....','####.','#....','#####'],'B':['####.','#...#','####.','#...#','####.'],'A':['.###.','#...#','#####','#...#','#...#'],'L':['#....','#....','#....','#....','#####'],'O':['.###.','#...#','#...#','#...#','.###.'],'F':['#####','#....','####.','#....','#....'],' ':['...']*5}
def mask(text, alphabet, scale=1, spacing=1):
 w=sum(len(alphabet[c][0]) for c in text)+spacing*(len(text)-1);h=len(alphabet[text[0]])
 img=Image.new('L',(w*scale,h*scale));d=ImageDraw.Draw(img);x=0
 for c in text:
  rows=alphabet[c]
  for y,row in enumerate(rows):
   for j,v in enumerate(row):
    if v=='#':d.rectangle(((x+j)*scale,y*scale,(x+j+1)*scale-1,(y+1)*scale-1),fill=255)
  x+=len(rows[0])+spacing
 return img
main=mask('JACINTO',letters,3,2);top=mask('THE BATTLE OF',small,2,2)
W,H=main.width+12,main.height+top.height+22
logo=Image.new('RGBA',(W,H))
def apply(m,x,y,color):logo.paste(color,(x,y,x+m.width,y+m.height),m)
x=(W-main.width)//2;y=top.height+9
for i in range(7,0,-1):apply(main,x+i//2,y+i,'#57231f' if i>4 else '#a14c35')
apply(main,x,y,'#f3d9a1')
low=main.copy();ImageDraw.Draw(low).rectangle((0,0,low.width,low.height-7),fill=0);apply(low,x,y,'#d7ad72')
xx=(W-top.width)//2;apply(top,xx+1,3,'#54231e');apply(top,xx,2,'#f5dfb1')
logo.save(A/'title-logo.png')
# The title emblem is now drawn by portrait-v6.py.
W,H=480,270;bg=Image.new('RGB',(W,H),'#8f322c');d=ImageDraw.Draw(bg);rng=random.Random(3842)
for pts,color in [([(0,0),(96,0),(0,123)],'#92362e'), ([(480,0),(384,0),(480,123)],'#92362e'), ([(0,270),(0,153),(125,270)],'#87302a'), ([(480,270),(480,153),(355,270)],'#87302a')]:d.polygon(pts,fill=color)
for side in [0,1]:
 x=-3
 while x<111:
  w=rng.randint(10,26);h=rng.randint(12,37);y=270-h
  def box(x0,y0,x1,y1,color):
   if side:x0,x1=W-1-x1,W-1-x0
   d.rectangle((x0,y0,x1,y1),fill=color)
  box(x,y,x+w,269,'#7c2d28');box(x+2,y-2,x+w-2,y,'#7c2d28')
  if rng.random()<.7:box(x+4,y-15,x+7,y,'#7c2d28');box(x+3,y-16,x+8,y-15,'#7c2d28')
  for yy in range(y+5,267,7):
   for xx in range(x+4,x+w-2,7):box(xx,yy,xx+1,yy+1,'#963a2d')
  x+=w+3
for _ in range(900):
 x=rng.randrange(W);y=rng.randrange(H);r,g,b=bg.getpixel((x,y));bg.putpixel((x,y),(max(0,r-7),max(0,g-4),max(0,b-3)))
bg.save(A/'title-red.png')
