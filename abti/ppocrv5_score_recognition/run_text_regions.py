from __future__ import annotations

import json, math, os, statistics, time
from pathlib import Path

import numpy as np
from PIL import Image, ImageDraw
from paddleocr import TextDetection, TextRecognition

ROOT = Path(__file__).resolve().parents[3]
RUN = ROOT / 'data/experiments/v243-20261221_120059-gcastarter'
OUT = Path(__file__).resolve().parent / 'text_regions'
MODELS = Path(__file__).resolve().parent / 'models'
os.environ.setdefault('OMP_NUM_THREADS', '4')
os.environ.setdefault('OPENBLAS_NUM_THREADS', '4')
os.environ.setdefault('MKL_NUM_THREADS', '4')

det = TextDetection(model_name='PP-OCRv5_mobile_det',
                    model_dir=str(MODELS/'PP-OCRv5_mobile_det_infer'), device='cpu')
rec = TextRecognition(model_name='PP-OCRv5_mobile_rec',
                      model_dir=str(MODELS/'PP-OCRv5_mobile_rec_infer'), device='cpu')
files = sorted(p for p in (RUN/'gcastarter_debug').glob('*/screenshots/*')
               if p.suffix.lower() in {'.jpg', '.jpeg', '.png'} and p.is_file())
unique = files
rows=[]
for n,p in enumerate(unique,1):
    im=Image.open(p).convert('RGB'); arr=np.asarray(im)
    t=time.perf_counter(); d=det.predict(arr)[0]; det_ms=(time.perf_counter()-t)*1000
    boxes=d.get('dt_polys')
    if boxes is None: boxes=d.get('rec_polys')
    if boxes is None: boxes=[]
    regs=[]; rec_times=[]
    for box in boxes:
        poly=[[int(x),int(y)] for x,y in box]
        x0=max(0,min(q[0] for q in poly)); y0=max(0,min(q[1] for q in poly))
        x1=min(im.width,max(q[0] for q in poly)+1); y1=min(im.height,max(q[1] for q in poly)+1)
        crop=arr[y0:y1,x0:x1]
        if crop.size == 0: continue
        t=time.perf_counter(); r=rec.predict(crop)[0]; rec_ms=(time.perf_counter()-t)*1000
        rec_times.append(rec_ms)
        regs.append({'polygon':poly,'bbox':[x0,y0,x1,y1],
                     'text':str(r.get('rec_text','')),'confidence':float(r.get('rec_score',0)),
                     'recognition_ms':rec_ms})
    ann=im.copy(); draw=ImageDraw.Draw(ann)
    for r in regs:
        draw.polygon([tuple(q) for q in r['polygon']],outline=(255,40,40),width=2)
        x,y=r['bbox'][:2]; label=f"{r['text']} [{r['confidence']:.2f}]"
        draw.rectangle((x,y-17,x+min(im.width-x,8*len(label)),y),fill=(0,0,0))
        draw.text((x,y-16),label,fill=(255,255,0))
    dest=OUT/'annotated'/p.parent.parent.name/(p.stem+'.jpg'); dest.parent.mkdir(parents=True,exist_ok=True); ann.save(dest,quality=88)
    game=next((g for g in ('asteroid_capitalist','blarglike','cavebots','off_line') if g in p.parent.parent.name.lower()),'unknown')
    rows.append({'source':str(p.relative_to(ROOT)),'game':game,'detection_ms':det_ms,
                 'localized_recognition_ms':sum(rec_times),'total_ms':det_ms+sum(rec_times),
                 'regions':regs,'annotated':str(dest.relative_to(ROOT))})
    if n%20==0: print(f'{n}/{len(unique)}',flush=True)
OUT.mkdir(parents=True,exist_ok=True)
(OUT/'predictions.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows))
def stats(k):
    vals=sorted(x[k] for x in rows); return {'mean_ms':statistics.mean(vals),'p95_ms':vals[math.ceil(.95*len(vals))-1]}
(OUT/'latency.json').write_text(json.dumps({'unique_images':len(rows),'detection':stats('detection_ms'),
 'localized_recognition_sum_per_image':stats('localized_recognition_ms'),'total':stats('total_ms')},indent=2)+'\n')
print((OUT/'latency.json').read_text())
