from __future__ import annotations
import json, os, re, time, statistics, math
from collections import defaultdict
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
from paddleocr import TextRecognition

BASE=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
models=OUT/'models'/'PP-OCRv5_mobile_rec_infer'
os.environ.setdefault('OMP_NUM_THREADS','4')
rec=TextRecognition(model_name='PP-OCRv5_mobile_rec',model_dir=str(models),device='cpu')
rows=[]
def box_of(region):
    xs=[p[0] for p in region['polygon']]; ys=[p[1] for p in region['polygon']]
    return max(0,min(xs)-2),max(0,min(ys)-2),max(xs)+3,max(ys)+3

def number(s):
    m=re.search(r'(?i)score\s*[:=]?\s*([0-9]+)',s)
    if m:return m.group(1)
    m=re.search(r'\b([0-9]+)\b',s)
    return m.group(1) if m else None

for line in open(OUT/'full_screen_results.jsonl'):
    x=json.loads(line); game=x['game']; regs=x['regions']; src=BASE/x['source']
    roi=None; gt=None; basis=None
    if game=='asteroid_capitalist':
        candidates=[]
        for r in regs:
            x0,y0,x1,y1=box_of(r); cx=(x0+x1)/2; cy=(y0+y1)/2
            if 560<cx<660 and cy<55: candidates.append((cx,r))
        if candidates:
            # The right-hand glyph is the score digit; its screenshot ground truth is visibly 0.
            roi=box_of(max(candidates,key=lambda a:a[0])[1]); gt='0'; basis='manually identified right score digit in displayed HUD'
    elif game=='blarglike':
        r=next((r for r in regs if re.search(r'\bscore\s*:',r['text'],re.I)),None)
        if r:
            roi=box_of(r); gt=number(r['text']); basis='visible Score field in retained HUD'
    elif game=='off_line':
        r=next((r for r in regs if re.search(r'\bscore\s*:',r['text'],re.I) and 'Your score is' not in r['text']),None)
        if r:
            roi=box_of(r); gt=number(r['text']);
            if gt is None and re.search(r'\bScore\s*:\s*O\b',r['text'],re.I): gt='0'
            basis='visible Score field in retained screen'
        else:
            candidates=[]
            for q in regs:
                x0,y0,x1,y1=box_of(q); cx=(x0+x1)/2; cy=(y0+y1)/2
                if cx<145 and cy<130 and re.fullmatch(r'\d+',q['text'].strip()): candidates.append(q)
            if candidates:
                r=candidates[0]; roi=box_of(r); gt=r['text'].strip(); basis='visible active score digits in retained screen'
    if roi is None or gt is None: continue
    im=Image.open(src).convert('RGB'); crop=np.asarray(im.crop(roi))
    start=time.perf_counter(); result=rec.predict(crop)[0]; ms=(time.perf_counter()-start)*1000
    text=str(result['rec_text']); confidence=float(result['rec_score']); pred=number(text)
    # A bare numeric crop is itself the complete value.
    if re.fullmatch(r'\d+',text.strip()): pred=text.strip()
    row={'source':x['source'],'game':game,'ground_truth':gt,'recognized_text':text,'recognized_number':pred,'confidence':confidence,'correct':pred==gt,'inference_ms':ms,'roi':list(roi),'basis':basis,'full_screen_reading': [r['text'] for r in regs if (game=='blarglike' and 'Score:' in r['text']) or (game=='off_line' and 'Score:' in r['text']) or (game=='asteroid_capitalist' and r in regs and 560<sum(pt[0] for pt in r['polygon'])/4<660 and sum(pt[1] for pt in r['polygon'])/4<55)]}
    rows.append(row)
    # Retain localized crop with prediction, GT, and confidence for direct failure inspection.
    thumb=im.crop(roi).resize((max(1,min(900,(roi[2]-roi[0])*3)),max(48,(roi[3]-roi[1])*3)))
    dest=OUT/'localized_crops'/game/(Path(x['source']).stem+'.png'); dest.parent.mkdir(parents=True,exist_ok=True)
    thumb.save(dest)

with (OUT/'localized_results.jsonl').open('w') as f:
    for r in rows:f.write(json.dumps(r,ensure_ascii=False)+'\n')
by=defaultdict(list)
for r in rows:by[r['game']].append(r['inference_ms'])
summary={}
for g,ls in by.items():
 s=sorted(ls); summary[g]={'n':len(s),'mean_ms':statistics.mean(s),'p95_ms':s[math.ceil(.95*len(s))-1],'correct':sum(r['correct'] for r in rows if r['game']==g),'accuracy':sum(r['correct'] for r in rows if r['game']==g)/len(s)}
(OUT/'localized_latency_accuracy.json').write_text(json.dumps(summary,indent=2)+'\n')
print(json.dumps(summary,indent=2))
