from __future__ import annotations
import json,math,re,statistics
from pathlib import Path
from collections import defaultdict
from agents._gcastarter.start_restart import _classify_lifecycle

OUT=Path(__file__).resolve().parent/'start_restart_comparison'
preds={x['image_hash']:x for x in map(json.loads,(OUT/'unique_predictions.jsonl').open())}
gts={x['image_hash']:x for x in map(json.loads,(OUT/'visual_ground_truth_unique.jsonl').open())}

def inside_or_iou(a,b):
    x0=max(a[0],b[0]);y0=max(a[1],b[1]);x1=min(a[2],b[2]);y1=min(a[3],b[3])
    inter=max(0,x1-x0)*max(0,y1-y0);aa=max(1,(a[2]-a[0])*(a[3]-a[1]));bb=max(1,(b[2]-b[0])*(b[3]-b[1]))
    return inter/(aa+bb-inter)
def exact_prompt(text,gt):
    s=re.sub(r'[^a-z0-9 ]',' ',text.lower());s=' '.join(s.split())
    exp=gt['expected_prompt'] or ''
    if gt['game']=='asteroid_capitalist': return 'play' in s
    if gt['game']=='blarglike': return bool(re.search(r'any\s+(?:keyboard\s+)?key.{0,20}begin',s))
    if gt['game']=='off_line': return bool(re.search(r'press.{0,12}space.{0,18}start',s))
    return False
def summarize(records,model):
    out={}
    for game in sorted({r['game'] for r in records}):
        rr=[r for r in records if r['game']==game]
        states=[r for r in rr if r['ground_truth']['state']!='unknown']
        pos=[r for r in rr if r['ground_truth']['lifecycle_positive']]
        predpos=[r for r in rr if r[model]['state'] in {'start','restart'}]
        tp=sum(r['ground_truth']['lifecycle_positive'] and r[model]['state'] in {'start','restart'} for r in rr)
        fp=sum(not r['ground_truth']['lifecycle_positive'] and r[model]['state'] in {'start','restart'} for r in rr)
        fn=sum(r['ground_truth']['lifecycle_positive'] and r[model]['state'] not in {'start','restart'} for r in rr)
        state_correct=sum(r['ground_truth']['state']==r[model]['state'] for r in states)
        active=[r for r in rr if r['ground_truth']['state']=='active']
        false_active=sum(r[model]['state'] in {'start','restart'} for r in active)
        control_ok=0;button_ok=0;button_n=0
        for r in pos:
            gt=r['ground_truth'];p=r[model]
            if gt['required_control']=='mouse-left':
                control_ok+=int(p.get('button') is not None)
            elif gt['required_control']=='Space':
                control_ok+=int(p.get('start_key')=='Space' or exact_prompt(p.get('text',''),gt))
            elif gt['required_control']=='any-key':
                control_ok+=int(exact_prompt(p.get('text',''),gt))
            if gt.get('button_bbox_normalized') is not None:
                button_n+=1;point=p.get('button')
                if point is not None:
                    target=[(gt['button_bbox_normalized'][0]+gt['button_bbox_normalized'][2])/2,
                            (gt['button_bbox_normalized'][1]+gt['button_bbox_normalized'][3])/2]
                    button_ok+=int(abs(point[0]-target[0])<=.05 and abs(point[1]-target[1])<=.05)
        lat=[r[model]['latency_ms'] for r in rr]
        lat_sort=sorted(lat)
        p95=lat_sort[max(0,math.ceil(.95*len(lat_sort))-1)]
        out[game]={'screenshots':len(rr),'unique_images':len({r['image_hash'] for r in rr}),
            'lifecycle_relevant':len(pos),'start_restart':{'tp':tp,'fp':fp,'fn':fn,
                'precision':tp/(tp+fp) if tp+fp else None,'recall':tp/(tp+fn) if tp+fn else None},
            'lifecycle_classification':{'correct':state_correct,'accuracy':state_correct/len(states) if states else None,
                'states_scored':len(states)},'missed_recovery_opportunities':fn,
            'false_recovery_detections_during_active':false_active,
            'recovery_control_identification':{'correct':control_ok,'relevant':len(pos),
                'accuracy':control_ok/len(pos) if pos else None},
            'button_localization':{'correct':button_ok,'relevant':button_n,
                'accuracy':button_ok/button_n if button_n else None},
            'latency_ms':{'mean':statistics.mean(lat),'p95':p95}}
    # Instance-weighted overall summary.
    rr=records; states=[r for r in rr if r['ground_truth']['state']!='unknown'];pos=[r for r in rr if r['ground_truth']['lifecycle_positive']]
    tp=sum(r['ground_truth']['lifecycle_positive'] and r[model]['state'] in {'start','restart'} for r in rr)
    fp=sum(not r['ground_truth']['lifecycle_positive'] and r[model]['state'] in {'start','restart'} for r in rr)
    fn=sum(r['ground_truth']['lifecycle_positive'] and r[model]['state'] not in {'start','restart'} for r in rr)
    correct=sum(r['ground_truth']['state']==r[model]['state'] for r in states)
    active=[r for r in rr if r['ground_truth']['state']=='active'];false_active=sum(r[model]['state'] in {'start','restart'} for r in active)
    control=button=button_n=0
    for r in pos:
        gt=r['ground_truth'];p=r[model]
        if gt['required_control']=='mouse-left':control+=int(p.get('button') is not None)
        elif gt['required_control']=='Space':control+=int(p.get('start_key')=='Space' or exact_prompt(p.get('text',''),gt))
        elif gt['required_control']=='any-key':control+=int(exact_prompt(p.get('text',''),gt))
        if gt.get('button_bbox_normalized') is not None:
            button_n+=1;point=p.get('button')
            if point is not None:
                target=[(gt['button_bbox_normalized'][0]+gt['button_bbox_normalized'][2])/2,
                        (gt['button_bbox_normalized'][1]+gt['button_bbox_normalized'][3])/2]
                button+=int(abs(point[0]-target[0])<=.05 and abs(point[1]-target[1])<=.05)
    lat=sorted(r[model]['latency_ms'] for r in rr)
    out['overall']={'screenshots':len(rr),'unique_images':len(preds),
        'lifecycle_relevant':len(pos),'start_restart':{'tp':tp,'fp':fp,'fn':fn,
            'precision':tp/(tp+fp) if tp+fp else None,'recall':tp/(tp+fn) if tp+fn else None},
        'lifecycle_classification':{'correct':correct,'accuracy':correct/len(states) if states else None,'states_scored':len(states)},
        'missed_recovery_opportunities':fn,'false_recovery_detections_during_active':false_active,
        'recovery_control_identification':{'correct':control,'relevant':len(pos),'accuracy':control/len(pos) if pos else None},
        'button_localization':{'correct':button,'relevant':button_n,'accuracy':button/button_n if button_n else None},
        'latency_ms':{'mean':statistics.mean(lat),'p95':lat[max(0,math.ceil(.95*len(lat))-1)]}}
    return out

instances=[]
for h,p in preds.items():
    # PP predictions retain independent regions. Feed recognized button labels
    # through the same lifecycle classifier's BUTTON: token interface.
    regions=p['ppocr']['regions']
    boxes=[]
    for z in regions:
        if re.search(r'\b(start|begin|play|continue|restart|try again|play again)\b',z['text'],re.I):
            boxes.append(('BUTTON:'+z['text'],z['bbox']))
    ppstate=_classify_lifecycle(p['ppocr']['text'],boxes,(p['width'],p['height']))
    p['ppocr']['state']=ppstate.state
    p['ppocr']['button']=ppstate.button
    p['ppocr']['start_key']=ppstate.start_key
    p['ppocr']['restart_key']=ppstate.restart_key
    if p['tesseract'].get('button') is not None:
        cx,cy=p['tesseract']['button'];w,hgt=p['width'],p['height']
        tboxes=[('BUTTON:Play',[round(cx*w)-2,round(cy*hgt)-2,
                               round(cx*w)+2,round(cy*hgt)+2])]
    else:tboxes=[]
    tessstate=_classify_lifecycle(p['tesseract']['text'],tboxes,(p['width'],p['height']))
    p['tesseract']['state']=tessstate.state
    p['tesseract']['start_key']=tessstate.start_key
    p['tesseract']['restart_key']=tessstate.restart_key
    gt=gts[h]
    for path in p['instance_paths']:
        instances.append({'image_hash':h,'path':path,'game':gt['game'],'ground_truth':gt,
            'tesseract':p['tesseract'],'ppocr':p['ppocr']})
metrics={'tesseract':summarize(instances,'tesseract'),'ppocr':summarize(instances,'ppocr')}
unique_instances=[];seen=set()
for r in instances:
    if r['image_hash'] not in seen:
        unique_instances.append(r);seen.add(r['image_hash'])
unique_metrics={'tesseract':summarize(unique_instances,'tesseract'),
                'ppocr':summarize(unique_instances,'ppocr')}
# Prediction-stage details: PP box localization and text exactness on life prompts.
stage={}
for game in sorted({r['game'] for r in instances}):
 q=[r for r in instances if r['game']==game and r['ground_truth']['lifecycle_positive']]
 d=rec=0
 for r in q:
  gt=r['ground_truth'];box=gt.get('prompt_bbox')
  if not box:continue
  found=[z for z in r['ppocr']['regions'] if inside_or_iou(z['bbox'],box)>=.25]
  d+=bool(found)
  rec+=bool(found) and exact_prompt(' '.join(z['text'] for z in found),gt)
 stage[game]={'relevant':len(q),'prompt_boxes_detected':d,'detection_recall':d/len(q) if q else None,
    'prompt_recognized_exact':rec,'recognition_recall':rec/len(q) if q else None}
stage['overall']={'relevant':sum(x['relevant'] for x in stage.values()),
    'prompt_boxes_detected':sum(x['prompt_boxes_detected'] for x in stage.values()),
    'prompt_recognized_exact':sum(x['prompt_recognized_exact'] for x in stage.values())}
stage['overall']['detection_recall']=stage['overall']['prompt_boxes_detected']/stage['overall']['relevant']
stage['overall']['recognition_recall']=stage['overall']['prompt_recognized_exact']/stage['overall']['relevant']
(OUT/'comparison_metrics.json').write_text(json.dumps({'metrics':metrics,
    'unique_image_metrics':unique_metrics,'ppocr_prompt_detection_recognition':stage},indent=2)+'\n')
(OUT/'per_screenshot_comparison.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in instances))
print(json.dumps({'overall':{m:metrics[m]['overall'] for m in metrics},
    'unique_overall':{m:unique_metrics[m]['overall'] for m in unique_metrics},
    'ppocr_prompt_detection_recognition':stage},indent=2))
