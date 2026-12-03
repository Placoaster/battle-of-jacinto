# Photographic pixels, manual silhouette and programmatically drawn uniform; no image synthesis.
from PIL import Image,ImageDraw,ImageFilter,ImageEnhance
from pathlib import Path
import sys
src=Path(sys.argv[1]); dest=Path(sys.argv[2]); im=Image.open(src).convert('RGB').resize((1056,1408),Image.Resampling.LANCZOS)
# Remove the pointer on the dark lens by copying neighbouring lens pixels.
im.paste(im.crop((460,750,478,777)),(487,750))
mask=Image.new('L',im.size);d=ImageDraw.Draw(mask)
d.polygon([(296,720),(306,651),(330,582),(373,530),(430,488),(501,458),(577,445),(651,449),(722,472),(782,510),(829,564),(859,625),(879,695),(885,763),(872,829),(881,847),(878,890),(861,938),(842,969),(838,1005),(825,1048),(809,1090),(780,1135),(749,1177),(703,1219),(674,1243),(660,1290),(651,1341),(598,1384),(507,1384),(428,1350),(383,1320),(351,1267),(322,1215),(296,1165),(273,1116),(251,1057),(246,991),(224,968),(216,930),(206,874),(209,821),(220,770),(239,738),(260,725),(282,736)],fill=255)
box=(205,438,889,1392); ratio=48/684; size=(48,round((1392-438)*ratio)); crop=im.crop(box).filter(ImageFilter.MedianFilter(3)).resize(size,Image.Resampling.BOX);a=mask.crop(box).resize(size,Image.Resampling.BOX).point(lambda v:255 if v>130 else 0)
# Balanced, fixed warm tones. Preserve the actual photograph's geometry; cluster shades, no dithering.
colors=['#171619','#252326','#373136','#524043','#694b45','#856052','#a07966','#b88e79','#d1ab97','#e9c9b8','#f4e0ce','#a39a91','#796c66','#574f4d','#3c3330','#242226']
import math
pal=[tuple(bytes.fromhex(c[1:])) for c in colors]; pix=crop.load();m=a.load()
for y in range(size[1]):
 for x in range(size[0]):
  r,g,b=pix[x,y]; lum=.299*r+.587*g+.114*b
  # dark lens remains dark neutral rather than warm skin. Skin and beard use separate ramps.
  sat=max(r,g,b)-min(r,g,b)
  if lum<72: idx=min(range(4),key=lambda j:sum((pix[x,y][i]-pal[j][i])**2 for i in range(3)))
  elif sat<23 and y>size[1]*.67: idx=min([4,5,6,7,8,11,12,13],key=lambda j:sum((pix[x,y][i]-pal[j][i])**2 for i in range(3)))
  else: idx=min(range(3,11),key=lambda j:sum((pix[x,y][i]-pal[j][i])**2 for i in range(3)))
  pix[x,y]=pal[idx]
face=crop.convert('RGBA');face.putalpha(a)
out=Image.new('RGBA',(82,86)); d=ImageDraw.Draw(out)
# Modern brown officer's field jacket, asymmetric shading and simple insignia.
P=['#25211f','#39312b','#534538','#6b5945','#897455','#ad9164','#d4b578','#252326','#f0d7a1']
def poly(points,color):d.polygon(points,fill=color)
poly([(0,86),(2,72),(10,63),(26,58),(41,64),(56,58),(72,64),(80,73),(81,86)],P[0]);poly([(2,85),(4,73),(13,65),(28,61),(41,74),(37,86)],P[2]);poly([(79,85),(76,73),(69,67),(56,61),(42,74),(45,86)],P[1]);poly([(7,76),(16,69),(21,70),(11,79)],P[3]);poly([(70,69),(76,75),(72,79),(62,72)],P[2]);poly([(9,66),(23,61),(27,65),(13,71)],P[4]);poly([(56,61),(70,65),(74,70),(60,66)],P[4]);d.line([(12,67),(22,64)],fill=P[6],width=2);d.line([(60,64),(70,68)],fill=P[5],width=2)
# composite face with exact aspect ratio.
out.alpha_composite(face,(17,0));d=ImageDraw.Draw(out)
poly([(23,60),(34,68),(41,73),(33,78),(25,71)],P[3]);poly([(59,60),(48,68),(42,73),(50,78),(58,70)],P[2]);d.line([(25,63),(34,71),(39,73)],fill=P[4],width=1);d.line([(57,63),(49,70),(44,73)],fill=P[3],width=1);d.rectangle((38,77,43,85),fill=P[7]);d.rectangle((40,78,40,85),fill=P[5]);d.rectangle((55,78,65,81),fill=P[0]);d.rectangle((56,78,58,79),fill=P[6]);d.rectangle((60,78,62,79),fill='#8b5848');d.rectangle((64,78,65,79),fill=P[8]);d.rectangle((14,80,25,81),fill=P[1]);d.rectangle((14,81,25,82),fill=P[3]);out.save(dest);out.resize((492,516),Image.Resampling.NEAREST).save(dest.with_name('portrait-preview.png'))
