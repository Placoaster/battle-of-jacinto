"""Build self-contained HTML using only standard Python. Frontend for GitHub also runs as ES modules."""
from pathlib import Path
import base64,re
root=Path(__file__).resolve().parents[1]
html=(root/'index.html').read_text();css=(root/'style.css').read_text()
# Strip module imports/exports; each file has been authored to share one namespace.
code='\n'.join(re.sub(r'\bexport\s+(?=(?:const|let|function|class)\b)','',re.sub(r'\bimport\s+[^;]+;','',(root/f).read_text())) for f in ['engine.js','graphics.js','audio.js','main.js'])
html=html.replace('<link rel="stylesheet" href="style.css">','<style>'+css+'</style>')
for asset in ['jacinto.png','jacinto-poster.png','poster-bg.png','title-red.png','title-emblem.png','title-logo.png']:
 html=html.replace('assets/'+asset,'data:image/png;base64,'+base64.b64encode((root/'assets'/asset).read_bytes()).decode())
html=html.replace('<script src="config.js"></script>','<script>'+ (root/'config.js').read_text() +'</script>')
html=html.replace('<script type="module" src="main.js"></script>','<script type="module">\n'+code.replace('</script','<\\/script')+'\n</script>')
(root/'JUGAR.html').write_text(html)
(root/'tools'/'bundle-check.mjs').write_text(code)
