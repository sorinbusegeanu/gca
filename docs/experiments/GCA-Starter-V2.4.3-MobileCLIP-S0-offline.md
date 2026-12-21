# GCA Starter V2.4.3 — MobileCLIP-S0 Offline Evaluation

## Result

MobileCLIP-S0 is **not suitable to replace OCR-based lifecycle recognition** on this evidence. Overall lifecycle accuracy was 86.5%, but performance varied substantially by game: it missed all four Asteroid Capitalist start screens (0% recovery recall) and classified only 60% of Blarglike screenshots correctly. It performed well on Off Line, whose start and post-game screens use large, high-contrast text.

Recovery detection had 100% precision and 95.7% recall overall, with zero false recovery detections on active gameplay. This aggregate hides the Asteroid Capitalist misses: all four recovery screens there were predicted as `unknown`. Recovery-control accuracy was 94.8%, but that is dominated by the 61 active-play screenshots labeled `unknown`; MobileCLIP failed all three Blarglike `any key` prompts and misread the Asteroid Capitalist `PLAY` screens.

## Per-game metrics

| Game | Screenshots (recovery / active) | Lifecycle accuracy | Recovery precision | Recovery recall | False recovery during active play | Recovery-control accuracy | Mean CPU inference (ms) | P95 CPU inference (ms) |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| Asteroid Capitalist | 50 (4 / 46) | 64.0% | 0.0%* | 0.0% | 0 | 90.0% | 54.95 | 56.33 |
| Blarglike | 5 (3 / 2) | 60.0% | 100.0% | 100.0% | 0 | 40.0% | 54.72 | 54.88 |
| Off Line | 100 (87 / 13) | 99.0% | 100.0% | 100.0% | 0 | 100.0% | 54.65 | 55.33 |
| **Overall** | **155 (94 / 61)** | **86.5%** | **100.0%** | **95.7%** | **0** | **94.8%** | **54.75** | **55.90** |

\* Asteroid Capitalist had no recovery predictions, so precision is reported as 0.0% rather than undefined.

Lifecycle accuracy is exact-label accuracy across screenshots. Recovery precision and recall treat `recovery_required` as positive. False recovery detections count active screenshots predicted as `recovery_required`. Recovery-control accuracy compares the six requested labels (`Space`, `R`, `Enter`, `any key`, `mouse click`, `unknown`) across every screenshot; active gameplay is expected to be `unknown`.

## Labels and trace evidence

Every retained PNG under the run's `start_restart_eval/` directory was inspected and paired with the same frame ID in the episode trace. Labels were fixed before running MobileCLIP:

- **Asteroid Capitalist:** frames 4, 28, 52, and 76 show the title and `PLAY` button; expected lifecycle is recovery required and control is mouse click. Remaining 46 screenshots show active play. The trace records the frame-4 start opportunity and confirmed left-button dispatches, including the click at 1.4 seconds.
- **Blarglike:** frames 4, 36, and 76 still show `Press Any Key to Begin!`; expected lifecycle is recovery required and control is any key. Frames 124 and 144 show active play. The trace records the start opportunity at frame 4, an R key input at frame 36, and the active result at frame 144. The screenshot instruction, rather than the specific attempted key, defines the expected control class.
- **Off Line:** frames 4, 16, and 28 show `press space to start`; frames 40 through 184 show active play; frames 196 through 1192 show the post-game start screen with score 46 and `press space to start`. The corresponding frame IDs are present in the episode trace.

There were no expected `unknown` lifecycle screenshots. `unknown` remained a candidate prompt so the model's raw zero-shot choice could be recorded without a threshold or post-processing rule.

## Incorrect classifications

- **Asteroid Capitalist:** all four title screenshots were lifecycle `unknown`, not recovery required. Fourteen active screenshots were also called lifecycle `unknown`. Their active-gameplay and unknown cosine scores were often nearly tied, with unknown slightly higher. The title images visibly contain a large `PLAY` button but no explicit mouse instruction; the model predicted `unknown` or `Space` for the control. It also predicted `Space` on active frame 140, a false recovery-control classification.
- **Blarglike:** lifecycle was correct on all three start screenshots, but the control prediction was `unknown` for each despite the visible `Press Any Key to Begin!` text. The two active screenshots were lifecycle `unknown` instead of active gameplay.
- **Off Line:** active frame 76 was predicted as lifecycle `unknown`. The remaining lifecycle and control predictions were correct, including the post-game frames 196, 208, and 220.

The errors show two practical limits for replacement: image-text similarity does not reliably separate start/title screens from visually unfamiliar active scenes, and the control classifier can ignore clear text instructions. Good recovery precision on this small, start-heavy collection does not resolve the per-game misses.

## Evaluation method

- Pretrained Apple MobileCLIP-S0; no fine-tuning.
- CPU only, PyTorch 2.14.1+cu130, one CPU thread.
- Text embeddings were computed once per task and reused for all screenshots.
- Each screenshot was assigned the candidate with the largest raw cosine similarity. There was no threshold, OCR, temporal context, or fallback logic.
- Per-image latency covers CPU image encoding plus cosine scoring for both tasks. It excludes model loading, text-embedding computation, image decoding, and preprocessing. Three warm-up image encodes were excluded. P95 uses linear interpolation.
- Weights SHA-256: `809b408eff74f8058843e86a1f92967097d42ba782450e85b8f4867b7f0ca0b7`.
- Apple implementation checkout: `ml-mobileclip` commit `48faa0fea4b08d74188b3841771aca6ff2c92852`.

Prompt embeddings and similarities are based on these fixed candidate descriptions:

| Task | Label | Text prompt |
|---|---|---|
| Lifecycle | recovery required | A video game title, start, or restart screen waiting for the player to begin or resume. |
| Lifecycle | active gameplay | A screenshot of a video game while active gameplay is in progress. |
| Lifecycle | unknown | A video game screenshot where it is unclear whether gameplay is active or waiting to start. |
| Control | Space | A video game screen instructing the player to press the Space key to start or continue. |
| Control | R | A video game screen instructing the player to press the R key to start or continue. |
| Control | Enter | A video game screen instructing the player to press the Enter key to start or continue. |
| Control | any key | A video game screen instructing the player to press any key to start or continue. |
| Control | mouse click | A video game screen instructing the player to click the mouse to start or continue. |
| Control | unknown | A video game screenshot with no identifiable instruction for a key or mouse click to start or continue. |

## Artifacts and reproduction

- [Per-screenshot labels, predictions, cosine similarities, and inference latency](GCA-Starter-V2.4.3-MobileCLIP-S0-per-screenshot.csv)
- Standalone evaluator: [`tools/experiments/eval_mobileclip_s0_start_restart.py`](../../tools/experiments/eval_mobileclip_s0_start_restart.py)
- Source screenshots: `data/experiments/v243-20261221_120059-gcastarter/start_restart_eval/`
- Corresponding episode traces: `data/experiments/v243-20261221_120059-gcastarter/episodes/`
- Published model card and checkpoint instructions: [Apple MobileCLIP-S0](https://huggingface.co/apple/MobileCLIP-S0)
- Upstream implementation: [apple/ml-mobileclip](https://github.com/apple/ml-mobileclip)

With the pretrained checkpoint, Apple source checkout, and local environment available, run:

```bash
OMP_NUM_THREADS=1 MKL_NUM_THREADS=1 PYTHONPATH=/path/to/ml-mobileclip \
  .venv-sglang/bin/python tools/experiments/eval_mobileclip_s0_start_restart.py \
  --screenshots data/experiments/v243-20261221_120059-gcastarter/start_restart_eval \
  --weights .cache/models/mobileclip-s0/mobileclip_s0.pt \
  --output data/experiments/v243-20261221_120059-gcastarter/mobileclip_s0_eval \
  --mobileclip-source /path/to/ml-mobileclip --threads 1
```
