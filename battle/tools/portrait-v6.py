"""Pixel-grid portrait. Uses the supplied photograph for the head, not a generative model.
Usage: python tools/portrait-v6.py /path/to/1000080587.jpg
"""
from PIL import Image, ImageDraw, ImageFilter, ImageChops
from pathlib import Path
import sys, numpy as np, cv2
A=Path(__file__).resolve().parents[1]/'assets'
photo=Image.open(sys.argv[1]).convert('RGB').resize((1056,1408),Image.Resampling.LANCZOS)
a=np.array(photo); mask=np.zeros(a.shape[:2],np.uint8)
cv2.fillPoly(mask,[np.array([(485,744),(508,744),(512,766),(500,778),(482,770)],np.int32)],255)
a=cv2.inpaint(a,mask,5,cv2.INPAINT_TELEA)
photo=Image.fromarray(a).filter(ImageFilter.MedianFilter(5)).convert('RGBA')
# Carefully trace scalp, ears and jaw. The original photograph's lower neck is not used.
alpha=Image.new('L',photo.size); d=ImageDraw.Draw(alpha)
d.polygon([(296,720),(306,651),(330,582),(373,530),(430,488),(501,458),(577,445),(651,449),(722,472),(782,510),(829,564),(859,625),(879,695),(885,763),(872,829),(881,847),(878,890),(861,938),(842,969),(838,1005),(825,1048),(809,1090),(780,1135),(749,1177),(703,1219),(670,1242),(635,1261),(596,1274),(556,1276),(518,1270),(480,1254),(440,1237),(402,1215),(366,1188),(331,1156),(302,1120),(273,1081),(251,1057),(246,991),(224,968),(216,930),(206,874),(209,821),(220,770),(239,738),(260,725),(282,736)],fill=255)
photo.putalpha(alpha)
head=photo.crop((185,420,910,1300)).rotate(8,Image.Resampling.BICUBIC,expand=True);head=head.crop(head.getbbox());w=78;head=head.resize((w,round(head.height*w/head.width)),Image.Resampling.LANCZOS)
a=np.array(head); luma=a[:,:,:3].astype(float)@np.array([.299,.587,.114]);
levels=np.array([32,51,70,91,113,136,160,184,208,235]); colors=np.array([[27,25,26],[46,39,39],[65,49,46],[86,62,54],[114,80,68],[143,101,82],[171,126,104],[197,153,124],[221,183,149],[239,211,178]],np.uint8)
a[:,:,:3]=colors[np.abs(luma[:,:,None]-levels[None,None,:]).argmin(axis=2)];a[:,:,3]=np.where(a[:,:,3]>120,255,0);head=Image.fromarray(a)
# 144 x 154 sprite. First paint an anatomical neck; then the structured dress uniform.
W,H=144,154;out=Image.new('RGBA',(W,H));d=ImageDraw.Draw(out)
C={'ink':'#201d1b','deep':'#2b2b26','shadow':'#37382f','dark':'#48483a','base':'#595747','light':'#6d6852','edge':'#847858','khaki':'#9d8b63','goldDark':'#8c6637','gold':'#ba9553','goldLight':'#e0c58a','goldHi':'#f0d7a2','red':'#743b32','redLight':'#a65a45','redDark':'#502a29','steel':'#7f8277','steelHi':'#b8b7a0','leather':'#433329','leatherLight':'#6b4d38','paper':'#d7c6a0'}
def P(points,k):d.polygon(points,fill=C.get(k,k))
def L(points,k,width=1):d.line(points,fill=C.get(k,k),width=width)
def R(coords,k):d.rectangle(coords,fill=C.get(k,k))
def pixel(x,y,k):d.point((x,y),fill=C.get(k,k))
x=(W-head.width)//2;y=2;bottom=y+head.height
# Shoulder line rises naturally to a collar fitted to the sides of the neck.
s=bottom-7
P([(0,H-1),(0,s+48),(4,s+34),(12,s+25),(25,s+18),(42,s+12),(49,s+4),(54,s),(89,s),(96,s+5),(103,s+12),(120,s+18),(133,s+25),(140,s+35),(143,s+47),(143,H-1)],'ink')
# Rear neck, behind face, not a thin stalk. Collar hides the bottom of the neck.
P([(52,bottom-18),(90,bottom-18),(91,bottom-2),(96,bottom+9),(82,bottom+19),(62,bottom+19),(48,bottom+9),(53,bottom-2)],'#563d34')
P([(56,bottom-12),(65,bottom-8),(82,bottom-9),(87,bottom+4),(80,bottom+12),(63,bottom+11),(54,bottom+3)],'#8d6250')
P([(70,bottom-7),(83,bottom-8),(87,bottom+4),(79,bottom+9),(69,bottom+8)],'#aa7d62')
# Tailored silhouette and large angular cloth planes.
P([(3,H-1),(4,s+39),(13,s+28),(30,s+20),(44,s+16),(54,s+12),(66,s+25),(65,H-1)],'base')
P([(140,H-1),(139,s+39),(130,s+28),(113,s+20),(100,s+15),(89,s+12),(77,s+25),(78,H-1)],'shadow')
P([(3,H-1),(5,s+43),(12,s+31),(25,s+27),(22,s+44),(17,H-1)],'dark')
P([(5,H-1),(6,s+50),(15,s+41),(13,H-1)],'deep')
P([(141,H-1),(139,s+42),(130,s+30),(122,s+27),(124,s+45),(131,H-1)],'dark')
P([(131,H-1),(128,s+42),(134,s+44),(139,H-1)],'deep')
P([(25,s+26),(41,s+19),(51,s+17),(59,s+32),(51,s+40),(27,s+42)],'light')
P([(97,s+17),(118,s+24),(118,s+41),(90,s+39),(82,s+32)],'dark')
P([(23,s+46),(29,s+51),(28,H-1),(18,H-1)],'dark')
P([(117,s+44),(111,s+51),(112,H-1),(127,H-1)],'deep')
L([(23,s+31),(23,s+42),(20,s+56),(20,H-1)],'shadow')
L([(122,s+31),(122,s+44),(127,s+58),(127,H-1)],'ink')
# Head on top of neck, retaining the proportions of the photograph.
outline=head.getchannel('A').filter(ImageFilter.MaxFilter(3));out.paste(C['ink'],(x,y,x+head.width,y+head.height),outline)
out.alpha_composite(head,(x,y));d=ImageDraw.Draw(out)
# Close stand collar follows jaw, with a small open vee over an undershirt.
P([(49,s+4),(54,s+2),(58,bottom+3),(70,bottom+9),(63,bottom+21),(48,bottom+11),(43,bottom+5)],'deep')
P([(95,s+4),(90,s+2),(86,bottom+3),(74,bottom+9),(81,bottom+21),(96,bottom+11),(101,bottom+5)],'ink')
P([(47,bottom+3),(54,bottom+1),(61,bottom+8),(69,bottom+11),(64,bottom+19),(50,bottom+10)],'dark')
P([(97,bottom+3),(90,bottom+1),(83,bottom+8),(75,bottom+11),(80,bottom+19),(94,bottom+10)],'base')
L([(48,bottom+3),(54,bottom+3),(62,bottom+10),(67,bottom+12)],'gold',1)
L([(96,bottom+3),(90,bottom+3),(82,bottom+10),(77,bottom+12)],'goldDark',1)
P([(67,bottom+9),(72,bottom+12),(77,bottom+9),(79,bottom+23),(72,bottom+29),(65,bottom+23)],'ink')
# Collar tabs with miniature original rank symbols.
P([(49,bottom+5),(54,bottom+5),(61,bottom+11),(57,bottom+15),(50,bottom+10)],'red')
P([(95,bottom+5),(90,bottom+5),(83,bottom+11),(87,bottom+15),(94,bottom+10)],'redDark')
for xx,yy in [(54,bottom+8),(90,bottom+8)]:R((xx-1,yy,xx+1,yy+1),'gold');pixel(xx,yy-1,'goldLight')
# Front overlapping placket, hem and topstitching.
P([(65,bottom+20),(73,bottom+18),(79,bottom+25),(79,H-1),(66,H-1)],'deep')
L([(65,bottom+23),(65,H-1)],'light');L([(78,bottom+26),(78,H-1)],'ink')
for yy in range(bottom+26,H-2,10):
 R((70,yy,73,yy+3),'goldDark');R((70,yy,72,yy+1),'goldLight');pixel(73,yy+3,'ink')
# Reinforced shoulder boards. Three bands and fictional four-point ranks.
P([(11,s+28),(19,s+23),(39,s+14),(49,s+15),(48,s+23),(30,s+29),(15,s+35)],'ink')
P([(13,s+28),(21,s+24),(39,s+16),(47,s+17),(46,s+21),(29,s+27),(15,s+33)],'goldDark')
L([(15,s+28),(22,s+25),(39,s+18),(46,s+18)],'goldLight',2)
P([(129,s+28),(121,s+23),(105,s+15),(95,s+15),(96,s+23),(114,s+29),(129,s+35)],'ink')
P([(127,s+28),(119,s+24),(105,s+17),(97,s+17),(98,s+21),(115,s+27),(129,s+33)],'goldDark')
L([(127,s+28),(119,s+25),(105,s+19),(98,s+19)],'gold',2)
for xx,yy in [(25,s+25),(33,s+22),(41,s+19),(111,s+23),(119,s+26),(103,s+20)]:
 R((xx-1,yy,xx+1,yy),'goldHi');pixel(xx,yy-1,'goldHi');pixel(xx,yy+1,'gold')
# Left pocket and a radio-like field badge. Right pocket and ribbon bars.
p=bottom+29
for x0,x1,face,sh in [(28,57,'dark','shadow'),(87,116,'dark','deep')]:
 P([(x0,p),(x1,p),(x1,p+16),(x1-4,p+20),(x0+4,p+20),(x0,p+16)],'ink')
 P([(x0+1,p+2),(x1-1,p+2),(x1-1,p+15),(x1-5,p+18),(x0+5,p+18),(x0+1,p+15)],face)
 P([(x0,p),(x1,p),(x1,p+5),((x0+x1)//2,p+8),(x0,p+5)],'light' if x0==28 else 'base')
 L([(x0+1,p+1),(x1-1,p+1)],'edge');L([(x0+1,p+6),((x0+x1)//2,p+9),(x1-1,p+6)],sh)
 L([((x0+x1)//2,p+9),((x0+x1)//2,p+17)],sh)
 R((((x0+x1)//2)-1,p+5,((x0+x1)//2)+1,p+6),'goldDark')
# Metal nameplate and stylized wing badge (fictional).
R((31,p-8,53,p-3),'ink');R((32,p-7,52,p-4),'goldDark');L([(34,p-6),(50,p-6)],'goldLight')
for i in range(4):pixel(35+i*4,p-5,'deep')
R((87,p-9,115,p-3),'ink');
for i,(c,c2) in enumerate([('red','goldLight'),('steel','paper'),('gold','redDark'),('redLight','paper')]):
 xx=89+i*7;R((xx,p-8,xx+5,p-4),c);L([(xx+2,p-8),(xx+2,p-4)],c2)
# Small hanging service medallions, no real-world symbols.
for xx in [91,103]:
 R((xx,p+9,xx+3,p+12),'redDark');P([(xx,p+12),(xx+3,p+12),(xx+4,p+14),(xx+3,p+16),(xx,p+16),(xx-1,p+14)],'goldDark');pixel(xx+1,p+13,'goldLight');R((xx,p+14,xx+2,p+14),'gold')
# Diagonal leather strap across left shoulder and chest, integrated into coat.
P([(22,s+33),(28,s+30),(36,s+38),(58,H-1),(48,H-1),(33,s+52)],'ink')
P([(24,s+34),(28,s+32),(34,s+39),(55,H-1),(50,H-1),(35,s+52)],'leather')
L([(26,s+34),(33,s+42),(53,H-1)],'leatherLight')
# Sleeve insignia and seams.
P([(119,s+40),(132,s+43),(132,s+54),(126,s+58),(119,s+52)],'ink');P([(120,s+42),(130,s+44),(130,s+52),(126,s+55),(120,s+51)],'redDark')
L([(122,s+47),(125,s+50),(128,s+47)],'gold',2)
L([(10,s+51),(11,s+57),(9,H-1)],'base');L([(135,s+52),(137,H-1)],'shadow')
# A few economical cloth highlights, limited palette and intentional pixel clusters.
for pts in [[(30,s+36),(39,s+33),(46,s+33)],[(16,s+42),(17,s+38)],[(107,s+34),(114,s+36)],[(84,H-8),(90,H-5)],[(31,H-6),(39,H-4)]]:L(pts,'light' if pts[0][0]<65 else 'dark')
out.save(A/'jacinto.png');out.resize((W*4,H*4),Image.Resampling.NEAREST).save(A/'portrait-preview.png')
# Alternate warm print version used by existing UI assets.
pa=np.array(out); ll=pa[:,:,:3]@np.array([.299,.587,.114]); inks=np.array([[29,24,23],[50,32,28],[81,43,33],[112,55,36],[152,78,46],[185,117,68],[218,162,100],[242,209,152]],np.uint8);bins=np.array([25,45,65,86,111,145,183,225]);pa[:,:,:3]=inks[np.abs(ll[:,:,None]-bins).argmin(axis=2)];Image.fromarray(pa).save(A/'jacinto-poster.png')
# Red medallion: no circular clipping of the shoulders; clean bust silhouette.
E=Image.new('RGBA',(168,160));d=ImageDraw.Draw(E)
d.ellipse((17,1,151,135),fill='#b95840');d.ellipse((21,5,147,131),fill='#c66a49')
# Sparse pixel line on halo gives a subtle print impression.
d.arc((21,5,147,131),205,316,fill='#d78055',width=1)
E.alpha_composite(out,((E.width-W)//2,2));E.save(A/'title-emblem.png')
print('Head:',head.size,'chin:',bottom,'sprite:',out.size)
