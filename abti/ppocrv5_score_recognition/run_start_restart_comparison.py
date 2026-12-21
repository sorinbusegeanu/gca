from __future__ import annotations
import csv,hashlib,json,os,time
from pathlib import Path
import numpy as np
from PIL import Image
from paddleocr import TextDetection,TextRecognition
from agents._gcastarter.start_restart import recognize_lifecycle,_classify_lifecycle

ROOT=Path(__file__).resolve().parents[2]
OUT=Path(__file__).resolve().parent/'start_restart_comparison'
RUNS=ROOT/'data/experiments'
SRC=ROOT/'data/experiments/ppocrv5_score_recognition'
os.environ.setdefault('OMP_NUM_THREADS','4');os.environ.setdefault('OPENBLAS_NUM_THREADS','4');os.environ.setdefault('MKL_NUM_THREADS','4')
det=TextDetection(model_name='PP-OCRv5_mobile_det',model_dir=str(SRC/'models/PP-OCRv5_mobile_det_infer'),device='cpu')
rec=TextRecognition(model_name='PP-OCRv5_mobile_rec',model_dir=str(SRC/'models/PP-OCRv5_mobile_rec_infer'),device='cpu')

def digest(path): return hashlib.sha256(path.read_bytes()).hexdigest()
files=sorted(p for p in RUNS.glob('*/start_restart_eval/*/*') if p.is_file() and p.suffix.lower() in {'.png','.jpg','.jpeg'})
instances={}
for p in files: instances.setdefault(digest(p),[]).append(p)

# Reuse existing per-screenshot Tesseract strings and PP region predictions
# when byte-identical retained screenshots exist.
tess_cache={};
for x in csv.DictReader((ROOT/'abti/cpu_ocr01_annotations.csv').open()):
    if x['tool']=='ReadInstructions':
        p=ROOT/x['screenshot']
        if p.exists(): tess_cache[digest(p)]=x['all_ocr_text']
pp_cache={}
for x in map(json.loads,(SRC/'text_regions/predictions.jsonl').open()):
    pp_cache[digest(ROOT/x['source'])]=x

detector=None;recognizer=None
rows=[]
for i,(h,paths) in enumerate(instances.items(),1):
    image_path=paths[0];image_bytes=image_path.read_bytes();im=Image.open(image_path).convert('RGB')
    # Existing Tesseract recognition is retained for matching CPU-OCR labels.
    if h in tess_cache:
        ttext=tess_cache[h]; t0=time.perf_counter()
        current_tess=recognize_lifecycle(image_bytes)
        tess_ms=(time.perf_counter()-t0)*1000
        # Preserve saved text while using current lifecycle classifier semantics.
        # The call above supplies button/key classification where the old CSV
        # did not retain boxes; text-only evidence is classified directly.
        from agents._gcastarter.start_restart import _classify_lifecycle
        tstate=_classify_lifecycle(ttext,[],im.size)
        tess={'state':tstate.state,'text':ttext,'button':current_tess.button,
              'start_key':tstate.start_key,'restart_key':tstate.restart_key,'latency_ms':tess_ms,
              'source':'saved_cpu_ocr01_annotation'}
    else:
        t0=time.perf_counter(); result=recognize_lifecycle(image_bytes);tess_ms=(time.perf_counter()-t0)*1000
        tess={'state':result.state,'text':result.text,'button':result.button,
              'start_key':result.start_key,'restart_key':result.restart_key,'latency_ms':tess_ms,
              'source':'tesseract_current_pipeline'}
    if h in pp_cache:
        saved=pp_cache[h]; regs=saved['regions']; pp_ms=saved['total_ms']; psource='saved_ppocr_crop_prediction'
    else:
        t0=time.perf_counter();d=det.predict(np.asarray(im))[0]
        boxes=d.get('dt_polys')
        if boxes is None: boxes=d.get('rec_polys')
        if boxes is None: boxes=[]
        regs=[]
        for poly in boxes:
            points=[[int(x),int(y)] for x,y in poly]
            x0=max(0,min(q[0] for q in points));y0=max(0,min(q[1] for q in points))
            x1=min(im.width,max(q[0] for q in points)+1);y1=min(im.height,max(q[1] for q in points)+1)
            crop=np.asarray(im)[y0:y1,x0:x1]
            if crop.size==0:continue
            result=rec.predict(crop)[0]
            regs.append({'polygon':points,'bbox':[x0,y0,x1,y1],
                'text':str(result.get('rec_text','')),'confidence':float(result.get('rec_score',0))})
        pp_ms=(time.perf_counter()-t0)*1000;psource='new_ppocr_detection_crop_recognition'
    ordered=sorted(regs,key=lambda r:((r['bbox'][1]+r['bbox'][3])/2,r['bbox'][0]))
    pptext=' '.join(r['text'] for r in ordered)
    ppboxes=[(r['text'],tuple(r['bbox'])) for r in regs]
    pred=_classify_lifecycle(pptext,ppboxes,im.size)
    rows.append({'image_hash':h,'instance_paths':[str(p.relative_to(ROOT)) for p in paths],
        'instance_count':len(paths),'game':next((g for g in ('asteroid_capitalist','blarglike','cavebots','off_line') if g in str(image_path).lower()),'unknown'),
        'width':im.width,'height':im.height,'tesseract':tess,
        'ppocr':{'state':pred.state,'text':pptext,'button':pred.button,
            'start_key':pred.start_key,'restart_key':pred.restart_key,'latency_ms':pp_ms,
            'source':psource,'regions':regs},
        'ground_truth':None})
    if i%50==0:print(f'{i}/{len(instances)} unique',flush=True)
OUT.mkdir(parents=True,exist_ok=True)
(OUT/'unique_predictions.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in rows))
(OUT/'instance_manifest.jsonl').write_text(''.join(json.dumps({'image_hash':x['image_hash'],
    'instance_paths':x['instance_paths'],'instance_count':x['instance_count'],'game':x['game']})+'\n' for x in rows))
print(json.dumps({'instances':len(files),'unique':len(rows),'saved_tesseract_reuse':sum(x['tesseract']['source']=='saved_cpu_ocr01_annotation' for x in rows),
    'saved_pp_reuse':sum(x['ppocr']['source']=='saved_ppocr_crop_prediction' for x in rows)},indent=2))
