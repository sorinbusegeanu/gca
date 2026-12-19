import json, shutil, hashlib
from pathlib import Path
from collections import Counter, defaultdict
from PIL import Image, ImageChops
from agents.gcastarter import NotebookExplorer

ROOT=Path(__file__).resolve().parents[1]
OUT=ROOT/'data/gcastarter-strategic-cpu-v1'
OUT.mkdir(parents=True, exist_ok=True)
base=json.loads((ROOT/'data/gcastarter-llm-eval-v2/scenarios.json').read_text())['scenarios']
base_by_game={x['game_id']:x for x in base}
sources={
 'asteroid_capitalist':[
  'data/experiments/GCA-Starter/V1.2.13/gcastarter-20261219_144922/episodes/gcastarter-20261219_144922_r01_01_asteroid_capitalist_asteroid_capitalist/trace.jsonl',
  'data/experiments/GCA-Starter/V1.2.13/gcastarter-20261219_144523/episodes/gcastarter-20261219_144523_r01_01_asteroid_capitalist_asteroid_capitalist/trace.jsonl'],
 'blarglike':[
  'data/experiments/GCA-Starter/V1.2.8/gcastarter-20261219_102746/episodes/gcastarter-20261219_102746_r01_02_blarglike_blarglike/trace.jsonl',
  'data/experiments/GCA-Starter/V1.2.8/gcastarter-20261219_084827/episodes/gcastarter-20261219_084827_r01_02_blarglike_blarglike/trace.jsonl'],
 'cavebots':[
  'data/experiments/GCA-Starter/V1.2.8/gcastarter-20261219_102746/episodes/gcastarter-20261219_102746_r01_03_cavebots_cavebots/trace.jsonl',
  'data/experiments/GCA-Starter/V1.2.8/gcastarter-20261219_084827/episodes/gcastarter-20261219_084827_r01_03_cavebots_cavebots/trace.jsonl'],
 'off_line':[
  'data/experiments/GCA-Starter/V1.2.13/gcastarter-20261219_144922/episodes/gcastarter-20261219_144922_r01_02_off_line_off_line/trace.jsonl',
  'data/experiments/GCA-Starter/V1.2.13/gcastarter-20261219_144523/episodes/gcastarter-20261219_144523_r01_02_off_line_off_line/trace.jsonl'],
}

def compact_action(actions, width, height):
    if not actions: return {'action':'unknown'}
    a=actions[0]
    if a.get('action')=='gamescaling_chunk':
      steps=a.get('steps') or []
      return {'type':'native_slices','steps':[{'keys':s.get('keys',[]),'buttons':s.get('buttons',[]),
              'wheel':s.get('wheel',0),'x':s.get('x'),'y':s.get('y'),
              'duration_ms':int(s.get('duration_ms',0))} for s in steps],
              'release_at_end':a.get('release_at_end',False)}
    return a

def arm_of(action,width,height):
    if action.get('action')=='gamescaling_chunk':
      steps=action.get('steps') or []
      s=steps[0] if steps else {}
      keys=tuple(s.get('keys') or [])
      buttons=s.get('buttons') or []
      if 'left' in buttons:
        x=s.get('x',0)/max(1,width); y=s.get('y',0)/max(1,height)
        return ('firekey',(x,y,keys[0])) if keys else ('fire',(x,y))
      if keys: return ('keys',keys)
    if action.get('action')=='press_key': return ('keys',(action.get('key'),))
    if action.get('action')=='click':
      p=action.get('params',action)
      return ('click',(p.get('x',0)/max(1,width),p.get('y',0)/max(1,height)))
    return None

def arm_json(a):
  if a[0]=='idle': return ['idle',[]]
  return [a[0],list(a[1])]

def screenshot_copy(src,rel):
  dest=OUT/rel; dest.parent.mkdir(parents=True,exist_ok=True); shutil.copy2(src,dest)
  return {'path':rel.as_posix(),'sha256':hashlib.sha256(dest.read_bytes()).hexdigest()}

scenarios=[]; source_runs=[]
for game, traces in sources.items():
 for idx, reltrace in enumerate(traces,1):
  trace=ROOT/reltrace
  assert trace.is_file(), trace
  rows=[json.loads(line) for line in trace.open()]
  run_root=trace.parent.parent.parent
  start=30
  end=60
  obs=[r for r in rows if r['event_type']=='observation.available' and r['payload'].get('screenshot') and start-0.001<=r['elapsed_gameplay_s']<end]
  assert len(obs)>10,(game,trace,len(obs))
  sample=[]
  for second in range(0,30,2):
    target=start+second
    candidates=[r for r in obs if abs(r['elapsed_gameplay_s']-target)<1.05]
    assert candidates,(game,target)
    event=min(candidates,key=lambda r:abs(r['elapsed_gameplay_s']-target))
    ref=event['payload']['screenshot']; src=run_root/ref
    assert src.is_file(),src
    rel=Path('screenshots')/f'{game}-{idx:02d}-{second:02d}s.jpg'
    info=screenshot_copy(src,rel)
    with Image.open(src) as im: width,height=im.size
    sample.append({'elapsed_s':round(event['elapsed_gameplay_s'],3),'relative_s':second,
                   'sampling_offset_s':round(event['elapsed_gameplay_s']-target,3),
                   'observation_id':event['payload']['observation_id'],**info})
  width,height=(width,height)
  meta=base_by_game[game]
  explorer=NotebookExplorer(); explorer.reset_game({'controls':meta['controls'],'description':meta['game_rules']})
  arms=[arm_json(a) for a in explorer.arms]
  executions={r['payload'].get('execution_id'):r for r in rows if r['event_type']=='action.execution' and r['payload'].get('state')=='completed' and r['elapsed_gameplay_s']>=start and r['elapsed_gameplay_s']<end}
  feedback=[r for r in rows if r['event_type']=='action.execution_feedback' and r['payload'].get('actual_input') is True]
  confirmed_ids={r['payload'].get('execution_id') for r in feedback}
  # Screenshot nearest the end of the confirmed execution provides a reproducible post-action visual-change estimate.
  obs_all=[r for r in rows if r['event_type']=='observation.available' and r['payload'].get('screenshot')]
  executed=[]; stats=defaultdict(lambda:{'selection_count':0,'visual_samples':0,'visual_change_sum':0.0})
  for execution_id, ex in executions.items():
    if execution_id not in confirmed_ids: continue
    p=ex['payload']; acts=p.get('actions') or []
    if not acts: continue
    action=acts[0]
    elapsed=ex['elapsed_gameplay_s']
    compact=compact_action(acts,width,height)
    record={'elapsed_s':round(elapsed,3),'execution_id':p.get('execution_id'),
            'source_observation_id':p.get('source_observation_id'),'owner':p.get('owner'),
            'controller_id':p.get('controller_id'),'execution_mode':p.get('mode'),
            'proposal_id':p.get('proposal_id'),
            'action':compact,'confirmed':True}
    executed.append(record)
    arm=arm_of(action,width,height)
    if arm and p.get('controller_id')=='gcastarter_cpu':
      key=json.dumps(arm_json(arm),sort_keys=True)
      stats[key]['arm']=arm_json(arm); stats[key]['selection_count']+=1
      after=next((o for o in obs_all if o['elapsed_gameplay_s']>elapsed and o['elapsed_gameplay_s']-elapsed<=0.6),None)
      source_id=p.get('source_observation_id')
      before=next((o for o in obs_all if o['payload'].get('observation_id')==source_id),None)
      if before and after:
        bp=run_root/before['payload']['screenshot']; ap=run_root/after['payload']['screenshot']
        if bp.is_file() and ap.is_file():
          with Image.open(bp) as a, Image.open(ap) as b:
            a=a.convert('L').resize((64,40)); b=b.convert('L').resize((64,40))
            delta=ImageChops.difference(a,b)
            val=sum(delta.getdata())/(64*40*255)
          stats[key]['visual_samples']+=1; stats[key]['visual_change_sum']+=val
  score=[]
  for r in rows:
    if r['event_type']!='evaluator.score' or not (start<=r['elapsed_gameplay_s']<end): continue
    p=r['payload']; reading=p.get('reading') or {}
    val=p.get('current_score',p.get('score',reading.get('current_value',reading.get('value'))))
    if val is not None:
      score.append({'elapsed_s':round(r['elapsed_gameplay_s'],3),'score':val,
                    'state':reading.get('state'),'source':reading.get('details',{}).get('source')})
  arm_stats=[]
  for st in stats.values():
    arm_stats.append({'arm':st['arm'],'selection_count':st['selection_count'],
        'post_action_visual_change_samples':st['visual_samples'],
        'mean_post_action_visual_change_0_1':round(st['visual_change_sum']/st['visual_samples'],5) if st['visual_samples'] else None,
        'visual_change_measurement':'mean absolute grayscale pixel difference at 64x40, source observation to first screenshot within 0.6s after confirmed execution',
        'selection_count_qualification':'count of confirmed gcastarter_cpu executions matching this arm; the current trace does not expose NotebookExplorer arm IDs, so opener actions may be included'})
  scenario={
    'id':f'{game}-{idx:02d}','game_id':game,'game_name':meta['game_name'],'game_rules':meta['game_rules'],'controls':meta['controls'],
    'width':width,'height':height,'window_start_s':start,'window_end_s':end,
    'screenshots':sample,
    'executed_actions':executed,'score_progression':score,
    'cpu_configuration':{'arms':arms,'arm_persistence_cycles':4,'exploration_probability':0.08,
       'parameters_source':'agents/gcastarter.py NotebookExplorer.step: arm_age >= 4 and rng.random() < 0.08',
       'selection_policy':'NotebookExplorer._choose: reward mean + 0.9 * sqrt(log(total + 1) / (count + 0.5)) + uniform random jitter in [0, 0.02)',
       'reward':'min(mean absolute grayscale difference / 6, 1) + 0.35 for a novel visual signature; -0.3 after a stagnant run',
       'statistics_update':'reward_sum = reward_sum * 0.92 + reward; count = count * 0.92 + 1',
       'direct_arm_ids_available':False,
       'arm_statistics_note':'Selection counts are confirmed gcastarter_cpu executions whose observed action matches the arm representation; direct NotebookExplorer arm IDs are not recorded, so opener actions can be included.'},
    'arm_statistics':sorted(arm_stats,key=lambda x:x['arm'][0]+json.dumps(x['arm'][1])),
    'source':{'trace':reltrace,'trace_sha256':hashlib.sha256(trace.read_bytes()).hexdigest(),
       'run_id':rows[0].get('run_id'),'starter_version':reltrace.split('/')[3],
       'window_start_s':start,'window_end_s':end,'only_confirmed_action_feedback':True}
  }
  scenarios.append(scenario); source_runs.append(reltrace)
manifest={'schema_version':1,'dataset_id':'gcastarter-strategic-cpu-8-v1',
 'description':'Eight evidence windows from completed GCA Starter benchmark runs. Each contains fifteen screenshots sampled every two seconds across a 30-second interval, confirmed action executions, available evaluator score snapshots and reconstructed NotebookExplorer configuration. Arm visual-change values are descriptive post-action image differences, not causal effect estimates.',
 'scenario_count':len(scenarios),'source_runs':source_runs,'scenarios':scenarios}
(OUT/'scenarios.json').write_text(json.dumps(manifest,ensure_ascii=False,indent=2)+'\n')
print('scenarios',len(scenarios),'assets',sum(len(x['screenshots']) for x in scenarios))
for s in scenarios: print(s['id'],'actions',len(s['executed_actions']),'scores',len(s['score_progression']),'tracked arms',len(s['arm_statistics']),'screens',len(s['screenshots']))
