import json,math,os,statistics,time
from pathlib import Path
import numpy as np
from PIL import Image
from paddleocr import TextRecognition
from collections import defaultdict
BASE=Path(__file__).resolve().parents[3]; OUT=Path(__file__).resolve().parent
os.environ.setdefault('OMP_NUM_THREADS','4')
rec=TextRecognition(model_name='PP-OCRv5_mobile_rec',model_dir=str(OUT/'models'/'PP-OCRv5_mobile_rec_infer'),device='cpu')
# Manual ground-truth annotations for score regions the full-screen pass failed to detect.
ann=[]
for source in [
'data/experiments/v243-20261221_120059-gcastarter/episodes/v243-20261221_120059-gcastarter_r01_01_asteroid_capitalist_asteroid_capitalist/screenshots/frame-000000920.jpg',
'data/experiments/v243-20261221_120059-gcastarter/gcastarter_debug/v243-20261221_120059-gcastarter_r01_01_asteroid_capitalist_Asteroid Capitalist/screenshots/gga-1_asteroid_capitalist_912.jpg']:
 ann.append((source,'asteroid_capitalist','0',(610,5,635,40),'visible top HUD numeral, manually labeled'))
for source in [
'data/experiments/v243-20261221_120059-gcastarter/gcastarter_debug/v243-20261221_120059-gcastarter_r01_02_blarglike_Blarglike: Ascend. Detonate. Bloom./screenshots/gga-1_blarglike_124.jpg',
'data/experiments/v243-20261221_120059-gcastarter/start_restart_eval/v243-20261221_120059-gcastarter_r01_02_blarglike_game_episode/gga-1_blarglike_124.png']:
 ann.append((source,'blarglike','0',(515,0,650,35),'visible Score field in damaged HUD, manually labeled'))
for frame,value in [(40,'3'),(52,'7'),(76,'14'),(160,'39'),(172,'43')]:
 for folder,suffix in [
 ('gcastarter_debug/v243-20261221_120059-gcastarter_r01_04_off_line_Off Line/screenshots', '.jpg'),
 ('start_restart_eval/v243-20261221_120059-gcastarter_r01_04_off_line_game_episode', '.png')]:
  base=f'data/experiments/v243-20261221_120059-gcastarter/{folder}/gga-1_off_line_{frame}{suffix}'
  ann.append((base,'off_line',value,(70,70,140,130),'visible active score numeral, manually transcribed'))
rows=[]
for source,game,gt,box,basis in ann:
 im=Image.open(BASE/source).convert('RGB');a=np.asarray(im.crop(box));t=time.perf_counter();p=rec.predict(a)[0];ms=(time.perf_counter()-t)*1000
 text=str(p['rec_text']).strip();pred=text if text.isdecimal() else None
 row={'source':source,'game':game,'ground_truth':gt,'recognized_text':text,'recognized_number':pred,'confidence':float(p['rec_score']),'correct':pred==gt,'inference_ms':ms,'roi':list(box),'basis':basis}
 rows.append(row)
with (OUT/'localized_manual_misses.jsonl').open('w') as f:
 for r in rows:f.write(json.dumps(r,ensure_ascii=False)+'\n')
print(json.dumps({'n':len(rows),'correct':sum(r['correct'] for r in rows),'failures':[r for r in rows if not r['correct']]},indent=2))
