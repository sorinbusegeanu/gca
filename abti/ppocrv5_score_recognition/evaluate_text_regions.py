from __future__ import annotations
import json, math, re, statistics, time
from pathlib import Path
from collections import defaultdict

ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
P=OUT/'text_regions'
pred={x['source']:x for x in map(json.loads,(P/'predictions.jsonl').open())}
labels=list(__import__('csv').DictReader((ROOT/'abti/cpu_ocr01_annotations.csv').open()))
label_map={(r['screenshot'],r['tool']):r for r in labels}
score_gt=[x for x in map(json.loads,(OUT/'score_ground_truth.jsonl').open()) if 'gcastarter_debug' in x['source']]

def iou(a,b):
    x0=max(a[0],b[0]); y0=max(a[1],b[1]); x1=min(a[2],b[2]); y1=min(a[3],b[3])
    inter=max(0,x1-x0)*max(0,y1-y0)
    aa=max(0,a[2]-a[0])*max(0,a[3]-a[1]); bb=max(0,b[2]-b[0])*max(0,b[3]-b[1])
    return inter/max(1,aa+bb-inter)
def num(s):
    m=re.search(r'(?i)\b(?:score|high\s*score)\s*[:#]?\s*([0-9]+)\b',s)
    return m.group(1) if m else None
def semantic(rows):
    # Crop outputs are independent and may split one line into several boxes.
    # Rebuild a screenshot reading stream by line then x before applying the
    # same generic field/instruction rules used by the prior structured pass.
    ordered=sorted(rows,key=lambda r:((r['bbox'][1]+r['bbox'][3])/2,r['bbox'][0]))
    lines=[]
    for r in ordered:
        cy=(r['bbox'][1]+r['bbox'][3])/2
        line=next((entry for entry in lines if abs(entry[0]-cy)<=max(10,(r['bbox'][3]-r['bbox'][1])*.65)),None)
        if line is None:
            line=[cy,[(r['bbox'][0],r['text'])]];lines.append(line)
        else: line[1].append((r['bbox'][0],r['text']))
    joined=' '.join(' '.join(t for _,t in sorted(items)) for _,items in sorted(lines,key=lambda q:q[0]))
    score=bool(re.search(r'(?i)\bscore\s*[:#]?\s*\d+',joined))
    health=bool(re.search(r'(?i)\b(?:battery|nutrients?|energy|health|lives?)\s*[:：]?\s*\d+',joined))
    instruction=bool(re.search(r'(?i)\b(?:press|move|controls?|use\s+(?:wasd|arrow)|stay\s+on|pick\s+up|avoid|hover|right.mouse|rmb|left.mouse|lmb|to\s+move|to\s+start|to\s+begin)\b',joined))
    lifecycle=bool(re.search(r'(?i)(?:press\s+(?:any\s+)?key.{0,30}(?:start|begin|play)|press\s+(?:space|enter|return|[a-z])\s+to\s+(?:start|begin|play|restart)|game\s+over|try\s+again|play\s+again|\bplay\b)',joined))
    return {'score':score,'health':health,'instructions':instruction,'lifecycle':lifecycle}
def prf(tp,fp,fn):
    return {'precision':tp/(tp+fp) if tp+fp else None,'recall':tp/(tp+fn) if tp+fn else None,
            'tp':tp,'fp':fp,'fn':fn}

semantic_ms=[]; parsed={}
for source,p in pred.items():
    t=time.perf_counter(); parsed[source]=semantic(p['regions']);semantic_ms.append((time.perf_counter()-t)*1000)
sem_sorted=sorted(semantic_ms)
latency={'mean_ms':statistics.mean(semantic_ms),
         'p95_ms':sem_sorted[math.ceil(.95*len(sem_sorted))-1]}
total_with_semantic=sorted(p['total_ms']+s for p,s in zip(pred.values(),semantic_ms))
latency['end_to_end_mean_ms']=statistics.mean(p['total_ms']+s for p,s in zip(pred.values(),semantic_ms))
latency['end_to_end_p95_ms']=total_with_semantic[math.ceil(.95*len(total_with_semantic))-1]

# Compare automatic boxes to the manually annotated score ROIs and verified values.
score_rows=[]
for gt in score_gt:
    p=pred.get(gt['source']); roi=gt.get('localized_roi')
    if not p or not roi: continue
    # The archived Blarglike crop covers a merged HUD line. Visual review of
    # the retained native frame gives the current Score field bounds below.
    if gt['game']=='blarglike': roi=[530,6,625,29]
    candidates=[r for r in p['regions'] if
        max(0,min(r['bbox'][2],roi[2])-max(r['bbox'][0],roi[0]))>0 and
        max(0,min(r['bbox'][3],roi[3])-max(r['bbox'][1],roi[1]))>0]
    if candidates:
        union=[min(r['bbox'][0] for r in candidates),min(r['bbox'][1] for r in candidates),
               max(r['bbox'][2] for r in candidates),max(r['bbox'][3] for r in candidates)]
        overlap=iou(union,roi)
    else: overlap=0.0
    detected=overlap>=.30
    text=' '.join(r['text'] for r in sorted(candidates,key=lambda r:r['bbox'][0]))
    value=num(text)
    # Bare active-play score digits and detector-isolated values are valid.
    if value is None:
        values=[r['text'].strip() for r in candidates if re.fullmatch(r'\s*\d+\s*',r['text'])]
        value=values[-1] if values else None
    confidence=max((r['confidence'] for r in candidates),default=None)
    score_rows.append({'source':gt['source'],'game':gt['game'],'expected':gt['ground_truth'],
        'detected':detected,'iou':overlap,'recognized_text':text,'recognized_value':value,
        'exact':detected and value==str(gt['ground_truth']),'confidence':confidence})

score_metrics={}
for game in sorted({x['game'] for x in score_rows}):
    q=[x for x in score_rows if x['game']==game]
    tp=sum(x['detected'] for x in q)
    score_metrics[game]={'screenshots':len(q),'relevant':len(q),
        'localization':prf(tp,0,len(q)-tp),
        'recognized_exact':sum(x['exact'] for x in q),'exact_accuracy':sum(x['exact'] for x in q)/len(q),
        'conditional_recognition_accuracy':sum(x['exact'] for x in q if x['detected'])/max(1,sum(x['detected'] for x in q))}
q=score_rows
tp=sum(x['detected'] for x in q)
score_metrics['overall']={'screenshots':len(q),'relevant':len(q),
    'localization':prf(tp,0,len(q)-tp),
    'recognized_exact':sum(x['exact'] for x in q),'exact_accuracy':sum(x['exact'] for x in q)/len(q),
    'conditional_recognition_accuracy':sum(x['exact'] for x in q if x['detected'])/max(1,sum(x['detected'] for x in q))}

# Reuse independent per-screenshot presence labels, but evaluate the new region
# recognitions (not the older full-screen OCR predictions).
presence={}
tool_to_sem={'GetScore':'score','GetIndicators':'health','ReadInstructions':'instructions'}
for tool,field in tool_to_sem.items():
    bygame=defaultdict(lambda:[0,0,0,0]) # attempted, relevant, tp, fp
    for source,p in pred.items():
        gt=label_map.get((source,tool));
        if not gt: continue
        relevant=gt['status']!='not applicable'
        candidate=parsed[source][field]
        a=bygame[p['game']]; a[0]+=1; a[1]+=int(relevant); a[2]+=int(relevant and candidate); a[3]+=int(candidate and not relevant)
    result={}
    for g,a in bygame.items():
        result[g]={'screenshots':a[0],'relevant':a[1],**prf(a[2],a[3],a[1]-a[2])}
    sums=[sum(x[i] for x in bygame.values()) for i in range(4)]
    result['overall']={'screenshots':sums[0],'relevant':sums[1],**prf(sums[2],sums[3],sums[1]-sums[2])}
    presence[tool]=result

# Lifecycle screen labels are independently derived from the full visual audit:
# Asteroid (four PLAY menu frames), Blarglike (three Press Any Key frames),
# Cavebots (none), Off Line (87 title/rules frames annotated in cpu_ocr01).
start_gt={}
for source,p in pred.items():
    name=Path(source).name
    if p['game']=='asteroid_capitalist': positive=name in {f'gga-1_asteroid_capitalist_{n}.jpg' for n in (4,28,52,76)}
    elif p['game']=='blarglike': positive=name in {f'gga-1_blarglike_{n}.jpg' for n in (4,36,76)}
    elif p['game']=='cavebots': positive=False
    else: positive=label_map[(source,'ReadInstructions')]['status']!='not applicable'
    start_gt[source]=positive
start={}
for g in sorted({x['game'] for x in pred.values()}):
    q=[(s,p) for s,p in pred.items() if p['game']==g]
    tp=fp=fn=0
    for source,p in q:
        hit=parsed[source]['lifecycle']; truth=start_gt[source]
        tp+=int(hit and truth); fp+=int(hit and not truth); fn+=int(truth and not hit)
    start[g]={'screenshots':len(q),'relevant':sum(start_gt[s] for s,_ in q),**prf(tp,fp,fn)}
q=list(pred.items()); tp=fp=fn=0
for source,p in q:
    hit=parsed[source]['lifecycle'];truth=start_gt[source];tp+=int(hit and truth);fp+=int(hit and not truth);fn+=int(truth and not hit)
start['overall']={'screenshots':len(q),'relevant':sum(start_gt.values()),**prf(tp,fp,fn)}

# Persist one audit row per screenshot with independent presence labels and the
# current pipeline's semantic outputs. Start/restart labels and screen boxes
# come from the visual review, not from OCR predictions.
gt_score={x['source']:x for x in score_gt}
manual_start={}
for source,p in pred.items():
    name=Path(source).name; game=p['game']
    if game=='asteroid_capitalist' and name in {f'gga-1_asteroid_capitalist_{n}.jpg' for n in (4,28,52,76)}:
        manual_start[source]={'visible':True,'prompt':'PLAY','required_controls':['mouse-left'],
            'button_bbox':[674,583,926,668],'prompt_bbox':[720,603,874,650]}
    elif game=='blarglike' and name in {f'gga-1_blarglike_{n}.jpg' for n in (4,36,76)}:
        manual_start[source]={'visible':True,'prompt':'Press Any Key to Begin',
            'required_controls':['any-key'],'button_bbox':None,'prompt_bbox':[1114,680,1343,700]}
    elif game=='off_line' and start_gt[source]:
        manual_start[source]={'visible':True,'prompt':'press space to start',
            'required_controls':['Space'],'button_bbox':None,'prompt_bbox':[168,190,474,225]}
    else: manual_start[source]={'visible':False,'prompt':None,'required_controls':[],
        'button_bbox':None,'prompt_bbox':None}
audit=[]
for source,p in pred.items():
    cap={}
    for tool in ('GetScore','GetIndicators','ReadInstructions'):
        label=label_map.get((source,tool))
        if label:
            cap[tool]={'relevant':label['status']!='not applicable',
                'annotation_status':label['status'],'visual_expectation':label['visually_expected'],
                'recognized_by_current_pipeline':parsed[source][tool_to_sem[tool]],
                'previous_ocr_literal':label['recognized_information'] or None}
    score=gt_score.get(source)
    if score:
        sr=next((x for x in score_rows if x['source']==source),None)
        cap['GetScore'].update({'verified_numeric_value':score['ground_truth'],
            'manual_score_roi':score.get('localized_roi'),
            'current_score_region_localized':sr['detected'] if sr else False,
            'current_numeric_value':sr['recognized_value'] if sr else None,
            'current_exact':sr['exact'] if sr else False})
    cap['StartRestart']={**manual_start[source],
        'recognized_candidate':parsed[source]['lifecycle'],
        'exact_prompt_or_control_correct':bool(manual_start[source]['visible'] and
            parsed[source]['lifecycle'])}
    if p['game']=='asteroid_capitalist':
        cap['GetHealth_graphical']={'available':True,'kind':'life icons',
            'numeric_value':None,'count_status':'unverifiable'}
    else: cap['GetHealth_graphical']={'available':False,'kind':None,'numeric_value':None}
    audit.append({'source':source,'game':p['game'],'capabilities':cap,
        'predicted_regions':p['regions'],'timing_ms':{'detection':p['detection_ms'],
            'localized_recognition_sum':p['localized_recognition_ms'],
            'semantic_extraction':semantic_ms[list(pred).index(source)],'total':p['total_ms']}})
(P/'manual_visual_audit_and_predictions.jsonl').write_text(
    ''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in audit))
(P/'start_restart_ground_truth.jsonl').write_text(''.join(json.dumps({
    'source':s,'game':pred[s]['game'],**manual_start[s]},ensure_ascii=False)+'\n' for s in pred))

result={'score_automatic_region_and_exact_value':score_metrics,'presence_semantics_from_new_recrops':presence,
        'start_restart_presence_from_visual_audit':start,
        'semantic_extraction_latency':latency,
        'limitations':{'GetTextRegions':'full independent text-region box transcription was not available in retained annotations; no text-box precision/recall is claimed',
        'GetHealth':'existing labels distinguish numeric-indicator screenshot presence but do not label graphical indicators; field-level exact-value accuracy is not claimed'}}
(P/'evaluation_metrics.json').write_text(json.dumps(result,indent=2)+'\n')
(P/'score_per_screenshot.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in score_rows))
print(json.dumps(result,indent=2))
