from __future__ import annotations
import json, os, statistics, time
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont
from paddleocr import PaddleOCR

ROOT = Path(__file__).resolve().parents[3]
RUN = ROOT / 'data/experiments/v243-20261221_120059-gcastarter'
OUT = Path(__file__).resolve().parent
MODELS = OUT / 'models'

os.environ.setdefault('OMP_NUM_THREADS', '4')
os.environ.setdefault('OPENBLAS_NUM_THREADS', '4')
os.environ.setdefault('MKL_NUM_THREADS', '4')
ocr = PaddleOCR(
    text_detection_model_name='PP-OCRv5_mobile_det',
    text_detection_model_dir=str(MODELS / 'PP-OCRv5_mobile_det_infer'),
    text_recognition_model_name='PP-OCRv5_mobile_rec',
    text_recognition_model_dir=str(MODELS / 'PP-OCRv5_mobile_rec_infer'),
    device='cpu', use_doc_orientation_classify=False, use_doc_unwarping=False,
    use_textline_orientation=False,
)

files = sorted(set(RUN.glob('episodes/*/screenshots/*')) | set(RUN.glob('gcastarter_debug/*/screenshots/*')) | set(RUN.glob('start_restart_eval/*/*')) | set(RUN.glob('official_runtime/*/*/final.jpg')))
files = [p for p in files if p.suffix.lower() in {'.jpg', '.jpeg', '.png'} and p.is_file()]
results=[]
latencies=[]
annroot=OUT/'annotated'
for i,p in enumerate(files, 1):
    start=time.perf_counter()
    pred=ocr.predict(str(p))[0]
    ms=(time.perf_counter()-start)*1000
    latencies.append(ms)
    polys=pred.get('rec_polys')
    texts=pred.get('rec_texts') or []
    scores=pred.get('rec_scores') or []
    regs=[]
    im=Image.open(p).convert('RGB')
    draw=ImageDraw.Draw(im)
    for j,(poly,text,score) in enumerate(zip(polys or [],texts,scores)):
        points=[[int(x),int(y)] for x,y in poly]
        regs.append({'polygon':points,'text':str(text),'confidence':float(score)})
        draw.polygon([tuple(x) for x in points],outline=(255,60,60),width=max(2,im.width//800))
        x=min(pt[0] for pt in points); y=min(pt[1] for pt in points)
        label=f'{text} [{float(score):.2f}]'
        draw.rectangle((x,y-18,x+min(im.width-x,8*len(label)),y),fill=(20,20,20))
        draw.text((x,y-17),label,fill=(255,255,0))
    rel=p.relative_to(RUN)
    game=next((g for g in ('asteroid_capitalist','blarglike','cavebots','off_line') if g in p.name or g in str(p.parent)), 'unknown')
    dest=annroot/game/(str(rel).replace('/','__')+'.jpg')
    dest.parent.mkdir(parents=True,exist_ok=True)
    im.save(dest,quality=88)
    results.append({'source':str(p.relative_to(ROOT)),'game':game,'elapsed_ms':ms,'annotated':str(dest.relative_to(ROOT)),'regions':regs})
    if i%25==0:
        print(f'{i}/{len(files)}',flush=True)

with (OUT/'full_screen_results.jsonl').open('w') as f:
    for row in results: f.write(json.dumps(row,ensure_ascii=False)+'\n')
s=sorted(latencies)
def pct(q): return s[max(0,min(len(s)-1,(__import__('math').ceil(q*len(s))-1)))]
summary={'images':len(files),'cpu_threads':4,'mean_ms':statistics.mean(latencies),'p95_ms':pct(.95),'min_ms':min(latencies),'max_ms':max(latencies)}
(OUT/'latency_summary.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(summary,indent=2))
