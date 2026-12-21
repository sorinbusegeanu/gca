import json,hashlib
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
BASE=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
rows=[json.loads(x) for x in open(OUT/'score_ground_truth.jsonl')]
for i,r in enumerate(rows):
 src=BASE/r['source']; im=Image.open(src).convert('RGB'); x0,y0,x1,y1=r['localized_roi']; crop=im.crop((x0,y0,x1,y1))
 crop=crop.resize((max(140,crop.width*4),max(80,crop.height*4)))
 card=Image.new('RGB',(crop.width,crop.height+42),'#202020');card.paste(crop,(0,42));d=ImageDraw.Draw(card)
 text=f"GT {r['ground_truth']} | OCR {r['localized_reading']!r} | conf {r['localized_confidence']:.3f}"
 d.text((6,7),text,fill='#ffffff')
 h=hashlib.sha1((str(i)+r['source']).encode()).hexdigest()[:12]
 dest=OUT/'localized_annotated'/r['game']/(f'{i:04d}-{h}.jpg');dest.parent.mkdir(parents=True,exist_ok=True);card.save(dest,quality=92)
# Annotate a small selection that makes the full-screen error modes easy to inspect.
examples=[]
for r in rows:
 if r['game']=='asteroid_capitalist' and r['source'].endswith('frame-000000108.jpg'): examples.append(r)
 if r['game']=='asteroid_capitalist' and r['source'].endswith('frame-000000920.jpg'): examples.append(r)
 if r['game']=='blarglike' and r['source'].endswith('gga-1_blarglike_124.jpg'): examples.append(r)
 if r['game']=='off_line' and r['source'].endswith('frame-000000004.jpg'): examples.append(r)
 if r['game']=='off_line' and r['source'].endswith('gga-1_off_line_76.jpg'): examples.append(r)
 if r['game']=='off_line' and r['source'].endswith('gga-1_off_line_160.jpg'): examples.append(r)
for i,r in enumerate(examples):
 src=BASE/r['source'];im=Image.open(src).convert('RGB');d=ImageDraw.Draw(im);box=r['localized_roi']
 d.rectangle(box,outline='#ff3030',width=max(4,im.width//300))
 label=f"GT {r['ground_truth']} | full: {r['full_screen_reading'] or 'MISSED'} | localized: {r['localized_reading']!r} ({r['localized_confidence']:.2f})"
 d.rectangle((0,0,min(im.width,im.width),36),fill='#151515');d.text((8,8),label[:170],fill='#fff000')
 h=hashlib.sha1(r['source'].encode()).hexdigest()[:12];dest=OUT/'failure_reviews'/(f'{i:02d}-{r["game"]}-{h}.jpg');dest.parent.mkdir(parents=True,exist_ok=True);im.save(dest,quality=94)
print('localized annotations',len(rows),'failure examples',len(examples))
