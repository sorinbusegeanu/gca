import json, math, os, statistics, time
from pathlib import Path
import numpy as np
from PIL import Image
from paddleocr import TextRecognition
BASE=Path(__file__).resolve().parents[3]; OUT=Path(__file__).resolve().parent
os.environ.setdefault('OMP_NUM_THREADS','4')
rec=TextRecognition(model_name='PP-OCRv5_mobile_rec',model_dir=str(OUT/'models'/'PP-OCRv5_mobile_rec_infer'),device='cpu')
rows=[]
for line in open(OUT/'full_screen_results.jsonl'):
 x=json.loads(line)
 if x['game']!='asteroid_capitalist':continue
 found=any(560<sum(p[0] for p in r['polygon'])/4<660 and sum(p[1] for p in r['polygon'])/4<55 for r in x['regions'])
 if not found:continue
 im=Image.open(BASE/x['source']).convert('RGB')
 # This is the manually annotated numeral-only ROI on the actual displayed score field.
 crop=np.asarray(im.crop((610,5,635,40)))
 t=time.perf_counter(); r=rec.predict(crop)[0]; ms=(time.perf_counter()-t)*1000
 pred=str(r['rec_text']).strip(); rows.append({'source':x['source'],'ground_truth':'0','recognized_text':pred,'confidence':float(r['rec_score']),'correct':pred=='0','inference_ms':ms,'roi':[610,5,635,40]})
with (OUT/'asteroid_localized_gtcrop.jsonl').open('w') as f:
 for r in rows:f.write(json.dumps(r)+'\n')
ls=sorted(r['inference_ms'] for r in rows)
print(json.dumps({'n':len(rows),'correct':sum(r['correct'] for r in rows),'accuracy':sum(r['correct'] for r in rows)/len(rows),'mean_ms':statistics.mean(ls),'p95_ms':ls[math.ceil(.95*len(ls))-1],'outputs':dict(__import__('collections').Counter(r['recognized_text'] for r in rows))},indent=2))
