import csv, json, re
from pathlib import Path
from collections import defaultdict

base=Path(__file__).resolve().parents[3]
out=Path(__file__).resolve().parent/'text_regions'
preds=[json.loads(x) for x in (out/'predictions.jsonl').open()]
labels=list(csv.DictReader((base/'abti/cpu_ocr01_annotations.csv').open()))
by_source={x['screenshot']:x for x in labels}
score=[json.loads(x) for x in (base/'data/experiments/ppocrv5_score_recognition/score_ground_truth.jsonl').open()]
score_by_key={}
for x in score:
    name=Path(x['source']).stem
    score_by_key[(x['game'],name)]=x
rows=[]
for p in preds:
    name=Path(p['source']).name
    r={'source':p['source'],'game':p['game'],'regions':p['regions'],
       'annotated':p['annotated'],'detection_ms':p['detection_ms'],
       'localized_recognition_ms':p['localized_recognition_ms'],'total_ms':p['total_ms'],
       'capabilities':{}}
    for tool in ('GetTextRegions','GetScore','StartRestart','GetHealth','ReadInstructions'):
        r['capabilities'][tool]={'ground_truth_status':'not_annotated','expected':None}
    for tool in ('GetScore','GetIndicators','ReadInstructions'):
        gt=by_source.get(p['source']+'')
        if gt:
            dest={'GetScore':'GetScore','GetIndicators':'GetHealth','ReadInstructions':'ReadInstructions'}.get(tool)
            if dest:
                r['capabilities'][dest]={'ground_truth_status':gt['status'],
                    'expected':gt['visually_expected'],'existing_recognition':gt['recognized_information'],
                    'failure_type':gt['failure_type']}
    s=score_by_key.get((p['game'],Path(p['source']).stem))
    if s:
        r['capabilities']['GetScore']={'ground_truth_status':'verified_score_annotation',
            'expected':s['ground_truth'],'full_screen_reading':s.get('full_screen_reading'),
            'localized_reading':s.get('localized_reading')}
    rows.append(r)
(out/'per_screenshot_expected_vs_recognized.jsonl').write_text(''.join(json.dumps(r,ensure_ascii=False)+'\n' for r in rows))
counts=defaultdict(lambda:defaultdict(int))
for r in rows:
    for c,v in r['capabilities'].items(): counts[c][v['ground_truth_status']]+=1
(out/'ground_truth_coverage.json').write_text(json.dumps({k:dict(v) for k,v in counts.items()},indent=2)+'\n')
print(json.dumps({k:dict(v) for k,v in counts.items()},indent=2))
