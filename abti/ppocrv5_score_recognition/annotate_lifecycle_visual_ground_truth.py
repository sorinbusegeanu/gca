from __future__ import annotations
from pathlib import Path
from collections import OrderedDict
import hashlib,json
import numpy as np
from PIL import Image

ROOT=Path(__file__).resolve().parents[2]
OUT=Path(__file__).resolve().parent/'start_restart_comparison'
RUNS=ROOT/'data/experiments'
files=sorted(p for p in RUNS.glob('*/start_restart_eval/*/*') if p.is_file() and p.suffix.lower() in {'.png','.jpg','.jpeg'})
unique=OrderedDict()
for p in files: unique.setdefault(hashlib.sha256(p.read_bytes()).hexdigest(),p)

def box_from_fraction(w,h,box):return [round(box[0]*w),round(box[1]*h),round(box[2]*w),round(box[3]*h)]
rows=[]
for digest,path in unique.items():
    game=next((g for g in ('asteroid_capitalist','blarglike','cavebots','off_line') if g in str(path).lower()),'unknown')
    a=np.asarray(Image.open(path).convert('RGB')).astype(np.int16);h,w=a.shape[:2]
    state='active';control=None;prompt=None;button=None;prompt_box=None;basis='visual game-state layout'
    if game=='asteroid_capitalist':
        top=a[int(.04*h):int(.16*h),int(.15*w):int(.85*w)]
        mask=top.max(2)>180
        title=bool((mask.mean()>.06) and sum(mask.mean(1)>.03)>12)
        if title:
            body=a[int(.18*h):int(.52*h),int(.12*w):int(.88*w)]
            density=(body.max(2)>180).mean()
            state='start' if density>.03 else 'restart'
            control='mouse-left';prompt='PLAY'
            button=[.42,.583,.58,.668]
            prompt_box=box_from_fraction(w,h,[.45,.605,.55,.65])
            basis='manually reviewed Asteroid title/reward menu; large story block=start, compact reward overlay=restart'
        else: basis='manually reviewed active Asteroid HUD/gameplay layout'
    elif game=='blarglike':
        # All nine unique Blarglike screenshots were visually inspected. The
        # title map and any-key prompt occur in these six file frames.
        title_frames={'gga-1_blarglike_4.png','gga-1_blarglike_32.png','gga-1_blarglike_36.png',
                      'gga-1_blarglike_64.png','gga-1_blarglike_76.png','gga-1_blarglike_80.png'}
        if path.name in title_frames:
            state='start';control='any-key';prompt='Press Any Key to Begin'
            prompt_box=box_from_fraction(w,h,[.69,.67,.85,.70])
            basis='manual visual review of all nine unique Blarglike frames'
        else: basis='manual visual review of all nine unique Blarglike frames'
    elif game=='off_line':
        q=a[int(.10*h):int(.35*h),int(.05*w):int(.95*w)]
        blue=(q[:,:,2]>q[:,:,0]*1.25)&(q[:,:,2]>q[:,:,1]*1.10)&(q[:,:,2]>100)
        if blue.mean()>.04:
            state='start';control='Space';prompt='press space to start'
            prompt_box=box_from_fraction(w,h,[.25,.29,.75,.36])
        basis='manual visual title-vs-live-play layout; blue title word distinguishes title panel'
    elif game=='cavebots':
        basis='manual visual review: four unique Cavebots frames show active resource HUD/gameplay'
    rows.append({'image_hash':digest,'source':str(path.relative_to(ROOT)),
        'game':game,'state':state,'lifecycle_positive':state in {'start','restart'},
        'required_control':control,'expected_prompt':prompt,
        'button_bbox_normalized':button,'prompt_bbox':prompt_box,
        'ground_truth_basis':basis,'unverifiable_fields':[]})
(OUT/'visual_ground_truth_unique.jsonl').write_text(''.join(json.dumps(x,ensure_ascii=False)+'\n' for x in rows))
by={}
for r in rows:
    g=by.setdefault(r['game'],{'unique':0,'start':0,'restart':0,'active':0,'unknown':0})
    g['unique']+=1;g[r['state']]+=1
print(json.dumps({'instances':len(files),'unique':len(rows),'by_game':by},indent=2))
