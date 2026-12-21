import json,os,time
from pathlib import Path
import numpy as np
from PIL import Image
from paddleocr import TextRecognition
BASE=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
os.environ.setdefault('OMP_NUM_THREADS','4')
rec=TextRecognition(model_name='PP-OCRv5_mobile_rec',model_dir=str(OUT/'models'/'PP-OCRv5_mobile_rec_infer'),device='cpu')
files=[
('data/experiments/v243-20261221_120059-gcastarter/official_runtime/v243-20261221_120059-gcastarter_r01_01_asteroid_capitalist/asteroid_capitalist/final.jpg','asteroid_capitalist','0',(610,5,635,40)),
('data/experiments/v243-20261221_120059-gcastarter/official_runtime/v243-20261221_120059-gcastarter_r01_02_blarglike/blarglike/final.jpg','blarglike','1',(520,0,630,35)),
('data/experiments/v243-20261221_120059-gcastarter/official_runtime/v243-20261221_120059-gcastarter_r01_04_off_line/off_line/final.jpg','off_line','46',(250,235,410,272)),
]
rows=[]
for source,game,gt,roi in files:
 im=Image.open(BASE/source).convert('RGB');t=time.perf_counter();r=rec.predict(np.asarray(im.crop(roi)))[0];ms=(time.perf_counter()-t)*1000;text=str(r['rec_text']).strip()
 import re
 if game=='blarglike':m=re.search(r'(?i)score\s*:\s*(\d+)',text);pred=m.group(1) if m else None
 elif game=='off_line':m=re.search(r'(?i)score\s*:\s*(\d+)',text);pred=m.group(1) if m else None
 else:pred=text if text.isdecimal() else None
 rows.append({'source':source,'game':game,'ground_truth':gt,'recognized_text':text,'recognized_number':pred,'confidence':float(r['rec_score']),'correct':pred==gt,'inference_ms':ms,'roi':list(roi),'basis':'manually annotated visible final-frame score region'})
with (OUT/'final_frame_localized.jsonl').open('w') as f:
 for r in rows:f.write(json.dumps(r,ensure_ascii=False)+'\n')
print(json.dumps(rows,indent=2))
