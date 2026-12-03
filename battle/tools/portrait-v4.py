"""Draw original pixel portraits from the supplied photo, without generative AI."""
from PIL import Image, ImageDraw, ImageFilter, ImageOps
from pathlib import Path
import sys, numpy as np
src=Path(sys.argv[1]); dest=Path(__file__).resolve().parents[1]/'assets'
photo=Image.open(src).convert('RGB').resize((1056,1408),Image.Resampling.LANCZOS)
# Remove the white mouse pointer by local interpolation within the lens.
import cv2
arr=np.asarray(photo).copy(); mask=np.zeros(arr.shape[:2],np.uint8)
cv2.fillPoly(mask,[np.array([(485,744),(508,744),(512,766),(500,778),(482,770)],np.int32)],255)
arr=cv2.inpaint(arr,mask,5,cv2.INPAINT_TELEA); photo=Image.fromarray(arr)
alpha=Image.new('L',photo.size); d=ImageDraw.Draw(alpha)
d.polygon([(296,720),(306,651),(330,582),(373,530),(430,488),(501,458),(577,445),(651,449),(722,472),(782,510),(829,564),(859,625),(879,695),(885,763),(872,829),(881,847),(878,890),(861,938),(842,969),(838,1005),(825,1048),(809,1090),(780,1135),(749,1177),(703,1219),(674,1243),(660,1290),(651,1341),(598,1384),(507,1384),(428,1350),(383,1320),(351,1267),(322,1215),(296,1165),(273,1116),(251,1057),(246,991),(224,968),(216,930),(206,874),(209,821),(220,770),(239,738),(260,725),(282,736)],fill=255)
head=photo.filter(ImageFilter.MedianFilter(5)).convert('RGBA'); head.putalpha(alpha)
head=head.crop((185,420,910,1395)).rotate(8,Image.Resampling.BICUBIC,expand=True);head=head.crop(head.getbbox()); w=61;head=head.resize((w,round(head.height*w/head.width)),Image.Resampling.LANCZOS)
a=np.array(head);pix=a[:,:,:3].astype(float); luma=pix@np.array([.299,.587,.114]);
# Ink shadows, neutral lenses, warm skin ramp. Slightly stronger contrast than the photograph.
levels=np.array([35,57,79,99,120,143,166,190,215,240]); colors=np.array([[30,26,27],[47,39,39],[66,51,48],[88,62,54],[114,78,64],[145,99,77],[172,125,99],[194,151,121],[218,183,148],[239,211,176]],np.uint8)
# Luminance-based colour clusters. Nearest levels, no dithering.
idx=np.abs(luma[:,:,None]-levels[None,None,:]).argmin(axis=2); a[:,:,:3]=colors[idx];a[:,:,3]=np.where(a[:,:,3]>130,255,0); head=Image.fromarray(a)
# Character anatomy: torso considerably broader than head; structured field uniform.
out=Image.new('RGBA',(128,136));d=ImageDraw.Draw(out)
C=['#211f1d','#37332d','#534a3a','#6e604a','#887454','#ac9365','#d5b77b','#e6ce9f','#852f27','#b75237']
def P(points,k): d.polygon(points, fill=C[k] if isinstance(k,int) else k)
def L(points,k,width=1):d.line(points, fill=C[k],width=width)
P([(1,135),(1,113),(5,101),(19,91),(37,83),(52,82),(65,87),(78,82),(93,86),(110,95),(124,105),(127,117),(127,135)],0)
P([(3,134),(5,111),(17,100),(38,89),(49,88),(63,100),(56,135)],2)
P([(125,134),(123,113),(112,102),(91,91),(78,88),(64,101),(70,135)],1)
P([(4,112),(16,100),(23,98),(19,116),(10,126),(7,134),(3,134)],1)
P([(115,105),(123,116),(125,134),(119,134),(113,120),(106,110)],2)
# Shirt and neck. Head itself remains the photographic proportions.
P([(44,81),(53,87),(64,90),(78,82),(82,95),(65,111),(46,99)],0)
head_x=34;head_y=2;out.alpha_composite(head,(head_x,head_y));d=ImageDraw.Draw(out)
# Collar sits below the chin and only overlaps the neck.
P([(36,86),(44,86),(64,99),(55,111),(42,103)],3)
P([(82,86),(93,90),(84,102),(69,112),(64,99)],2)
L([(38,88),(45,89),(57,100)],5);L([(90,91),(83,99),(72,109)],3)
P([(58,110),(64,106),(69,110),(72,135),(57,135)],0);L([(65,111),(65,134)],4)
# Epaulettes and small field-command insignia; no real-world insignia.
P([(13,97),(30,89),(37,89),(39,95),(21,104)],4);L([(17,99),(30,93),(35,93)],6,2)
P([(93,91),(110,98),(115,104),(109,107),(93,100),(88,96)],3);L([(94,94),(108,101)],5,2)
P([(16,116),(36,116),(40,120),(40,131),(17,131)],1);L([(18,116),(37,116),(39,119)],3);L([(27,121),(27,130)],2)
P([(88,116),(110,116),(110,131),(88,131)],0);L([(89,116),(109,116)],3);L([(98,121),(98,130)],2)
d.rectangle((89,109,91,112),fill=C[6]);d.rectangle((94,109,96,112),fill=C[8]);d.rectangle((99,109,101,112),fill=C[5]);d.rectangle((104,109,106,112),fill=C[7]);d.rectangle((64,119,65,120),fill=C[6]);d.rectangle((64,130,65,131),fill=C[5]);
out.save(dest/'jacinto.png');out.resize((512,544),Image.Resampling.NEAREST).save(dest/'portrait-preview.png')
# Poster print: remap the complete sprite to a small, deliberately screen-printed warm palette.
pa=np.array(out); ll=pa[:,:,:3]@np.array([.299,.587,.114]); inks=np.array([[29,24,23],[50,32,28],[81,43,33],[112,55,36],[152,78,46],[185,117,68],[218,162,100],[242,209,152]],np.uint8); bins=np.array([25,45,65,86,111,145,183,225]);pa[:,:,:3]=inks[np.abs(ll[:,:,None]-bins).argmin(axis=2)];Image.fromarray(pa).save(dest/'jacinto-poster.png')
