from pathlib import Path
from playwright.sync_api import sync_playwright
root=Path(__file__).resolve().parents[1]
html=(root/'JUGAR.html').read_text().replace('<head>','<head><script>const store=new Map();Object.defineProperty(window,"localStorage",{value:{getItem:k=>store.get(k)??null,setItem:(k,v)=>store.set(k,String(v)),removeItem:k=>store.delete(k)}});</script>',1)
with sync_playwright() as p:
 b=p.chromium.launch(executable_path='/usr/bin/chromium',headless=True,args=['--no-sandbox','--disable-dev-shm-usage','--autoplay-policy=no-user-gesture-required'])
 for w,h,name in [(1440,900,'desktop'),(861,532,'reference'),(390,844,'mobile'),(844,390,'landscape')]:
  page=b.new_page(viewport={'width':w,'height':h},device_scale_factor=1);page.set_default_timeout(7000);errs=[];page.on('pageerror',lambda e:errs.append(e.stack));page.set_content(html,wait_until='domcontentloaded');page.wait_for_timeout(1450)
  assert page.locator('#cover').is_visible();assert page.locator('#lobby').is_hidden();assert page.locator('#coverSound').is_hidden();assert page.evaluate('Array.from(document.images).every(i=>i.complete&&i.naturalWidth>0)')
  c=page.locator('#cover').bounding_box(); logo=page.locator('.title-logo').bounding_box();but=page.locator('#introNext').bounding_box();assert c['x']==0 and c['y']==0 and abs(c['width']-w)<1 and abs(c['height']-h)<1,(name,c);assert abs(logo['x']+logo['width']/2-w/2)<1,(name,logo);assert 0<=but['y'] and but['y']+but['height']<=h,(name,but); em=page.locator('.title-emblem').bounding_box(); assert em['y']>=-1 and em['y']+em['height']<=logo['y']+1,(name,em,logo)
  page.screenshot(path=f'/mnt/data/jacinto-v6-{name}.png');page.click('#introNext');page.wait_for_timeout(450);assert page.locator('#lobby').is_visible();page.click('#backCover');page.wait_for_timeout(1100);assert page.locator('#cover').is_visible();page.keyboard.press('Enter');page.wait_for_timeout(450);assert page.locator('#lobby').is_visible();assert not errs,errs;print('PASS',name,c,flush=True)
  if name=='desktop':
   page.click('#soloBtn');page.click('#toMayor');page.click('#finishIdentity');page.wait_for_timeout(2600);assert page.locator('#hud').is_visible();assert not errs,errs;print('PASS entry into city',flush=True)
  page.close()
 b.close()
