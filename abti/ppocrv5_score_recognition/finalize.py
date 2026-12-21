import json, math, re, statistics, hashlib
from collections import Counter, defaultdict
from pathlib import Path
BASE=Path(__file__).resolve().parents[3]; OUT=Path(__file__).resolve().parent
RUN=BASE/'data/experiments/v243-20261221_120059-gcastarter'
full=[json.loads(x) for x in open(OUT/'full_screen_results.jsonl')]
fullmap={x['source']:x for x in full}
localized=[json.loads(x) for x in open(OUT/'localized_results.jsonl')]+[json.loads(x) for x in open(OUT/'localized_manual_misses.jsonl')]
localized=[x for x in localized if x.get('game')!='asteroid_capitalist']
localized += [dict(json.loads(x),game='asteroid_capitalist') for x in open(OUT/'asteroid_localized_gtcrop.jsonl')]
localized += [json.loads(x) for x in open(OUT/'final_frame_localized.jsonl')]
# Add the two Asteroid score frames missed by the full-screen detector, annotated from the visible HUD.
astro_extra=[
('data/experiments/v243-20261221_120059-gcastarter/episodes/v243-20261221_120059-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000920.jpg',(610,5,635,40)),
('data/experiments/v243-20261221_120059-gcastarter/gcastarter_debug/v243-20261221_120059-gcastarter_r01_01_asteroid_capitalist_Asteroid Capitalist/screenshots/gga-1_asteroid_capitalist_912.jpg',(610,5,635,40))]
from PIL import Image
import numpy as np, os, time
from paddleocr import TextRecognition
os.environ.setdefault('OMP_NUM_THREADS','4')
rec=TextRecognition(model_name='PP-OCRv5_mobile_rec',model_dir=str(OUT/'models'/'PP-OCRv5_mobile_rec_infer'),device='cpu')
for source,roi in astro_extra:
 t0=time.perf_counter(); pred=rec.predict(np.asarray(Image.open(BASE/source).convert('RGB').crop(roi)))[0]
 localized.append({'source':source,'game':'asteroid_capitalist','ground_truth':'0','recognized_text':str(pred['rec_text']),'confidence':float(pred['rec_score']),'correct':str(pred['rec_text']).strip()=='0','inference_ms':(time.perf_counter()-t0)*1000,'roi':list(roi)})

def box(r):
 p=r['polygon'];return (min(v[0] for v in p),min(v[1] for v in p),max(v[0] for v in p),max(v[1] for v in p))
def full_outcome(g,x,gt):
 regs=x['regions']; chosen=[]
 if g=='asteroid_capitalist':
  chosen=[r for r in regs if 560<(sum(p[0] for p in r['polygon'])/4)<660 and sum(p[1] for p in r['polygon'])/4<55]
  return bool(chosen),False,' | '.join(r['text'] for r in chosen)
 if g=='blarglike':
  chosen=[r for r in regs if re.search(r'\bscore\s*:',r['text'],re.I)]
  text=' | '.join(r['text'] for r in chosen)
  nums=re.findall(r'(?i)score\s*:\s*([0-9]+)',text)
  return bool(chosen),bool(nums and nums[0]==gt),text
 chosen=[r for r in regs if re.search(r'\bscore\s*:',r['text'],re.I) and 'Your score is' not in r['text']]
 active=[]
 for r in regs:
  x0,y0,x1,y1=box(r);cx=(x0+x1)/2;cy=(y0+y1)/2
  if cx<145 and cy<130 and re.fullmatch(r'\d+',r['text'].strip()):active.append(r)
 nums=[]
 for r in chosen:nums += re.findall(r'(?i)score\s*:\s*([0-9]+)',r['text'])
 nums += [r['text'].strip() for r in active]
 return bool(chosen or active),gt in nums,' | '.join(r['text'] for r in chosen+active)
truth=[]
for l in localized:
 source=l['source']; game=l['game']; gt=l['ground_truth']; found=fullmap[source]
 detected,exact,text=full_outcome(game,found,gt)
 truth.append({'source':source,'game':game,'ground_truth':gt,'score_text_detected_full':detected,'full_screen_reading':text,'full_screen_exact':exact,'localized_reading':l['recognized_text'],'localized_confidence':l['confidence'],'localized_exact':l['correct'],'localized_ms':l['inference_ms'],'localized_roi':l['roi']})
with (OUT/'score_ground_truth.jsonl').open('w') as f:
 for r in truth:f.write(json.dumps(r,ensure_ascii=False)+'\n')

def p95(vals):
 s=sorted(vals);return s[math.ceil(.95*len(s))-1]
full_latency=defaultdict(list)
for r in full:full_latency[r['game']].append(r['elapsed_ms'])
fl={g:{'n':len(v),'mean_ms':statistics.mean(v),'p95_ms':p95(v)} for g,v in full_latency.items()}
allf=[x for xs in full_latency.values() for x in xs]
fl['overall']={'n':len(allf),'mean_ms':statistics.mean(allf),'p95_ms':p95(allf)}
counts=Counter(r['game'] for r in truth); score={}
for g,n in counts.items():
 rs=[r for r in truth if r['game']==g]; d=sum(r['score_text_detected_full'] for r in rs); e=sum(r['full_screen_exact'] for r in rs); le=sum(r['localized_exact'] for r in rs); lms=[r['localized_ms'] for r in rs]
 score[g]={'visible_score_instances':n,'score_text_detected':d,'score_text_detection_recall':d/n,'full_screen_exact':e,'full_screen_exact_accuracy':e/n,'full_screen_incorrect':sum(r['score_text_detected_full'] and not r['full_screen_exact'] for r in rs),'full_screen_missed':n-d,'localized_exact':le,'localized_accuracy':le/n,'localized_incorrect':n-le,'localized_missed':0,'localized_n':n,'localized_mean_ms':statistics.mean(lms),'localized_p95_ms':p95(lms)}
N=sum(counts.values());D=sum(v['score_text_detected'] for v in score.values());E=sum(v['full_screen_exact'] for v in score.values());LE=sum(v['localized_exact'] for v in score.values());localms=[r['localized_ms'] for r in truth]
overall={'visible_score_instances':N,'score_text_detected':D,'score_text_detection_recall':D/N,'full_screen_exact':E,'full_screen_exact_accuracy':E/N,'full_screen_incorrect':sum(v['full_screen_incorrect'] for v in score.values()),'full_screen_missed':sum(v['full_screen_missed'] for v in score.values()),'localized_exact':LE,'localized_accuracy':LE/N,'localized_incorrect':N-LE,'localized_missed':0,'localized_mean_ms':statistics.mean(localms),'localized_p95_ms':p95(localms)}
# file hash inventory includes repeated screenshots copied into retained artifact folders
imgs=[]
for folder in ['episodes/*/screenshots/*','gcastarter_debug/*/screenshots/*','start_restart_eval/*/*','official_runtime/*/*/final.jpg']:
 imgs += [p for p in RUN.glob(folder) if p.suffix.lower() in {'.jpg','.jpeg','.png'}]
hashes=defaultdict(set);totals=Counter()
for p in imgs:
 g=next((g for g in ['asteroid_capitalist','blarglike','cavebots','off_line'] if g in str(p)),'unknown'); hashes[g].add(hashlib.sha256(p.read_bytes()).hexdigest());totals[g]+=1
metric={'run_id':'v243-20261221_120059-gcastarter','retained_screenshot_files':len(imgs),'unique_screenshot_hashes':sum(len(v) for v in hashes.values()),'instances_by_game':dict(totals),'unique_hashes_by_game':{g:len(v) for g,v in hashes.items()},'full_screen_latency':fl,'score_metrics':score,'score_metrics_overall':overall,'score_value_counts':{g:dict(Counter(r['ground_truth'] for r in truth if r['game']==g)) for g in counts},'runtime_score_records_available':False}
(OUT/'metrics.json').write_text(json.dumps(metric,indent=2)+'\n')
print(json.dumps(metric,indent=2))
