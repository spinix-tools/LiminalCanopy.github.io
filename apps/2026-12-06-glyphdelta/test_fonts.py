from fontTools.ttLib import TTFont
from pathlib import Path
import json,random,subprocess,tempfile
root=Path(__file__).resolve().parent
paths=[Path('/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'),Path('/usr/share/fonts/truetype/dejavu/DejaVuSerif.ttf'),Path('/usr/share/fonts/truetype/adf/AccanthisADFStd-Regular.otf')]
r=random.Random(20261206); cases=[]
for p in paths:
    f=TTFont(p); cmap=f.getBestCmap(); pts=sorted(set(cmap)|set(range(128))|{0x20bb7,0x10ffff}|{r.randrange(0x110000) for _ in range(500)})
    cases.append([str(p),pts,[cp in cmap and f.getGlyphID(cmap[cp])>0 for cp in pts]])
    print(p.name, len(pts), f['cmap'].getBestCmap() is not None)
with tempfile.NamedTemporaryFile(mode='w',suffix='.json') as t:
    json.dump(cases,t);t.flush();subprocess.run(['node',str(root/'test.cjs'),t.name],check=True)
