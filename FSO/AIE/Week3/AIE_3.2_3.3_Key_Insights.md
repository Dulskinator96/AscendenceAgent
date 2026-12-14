# AIE Week 3 — learning systems and image processing

**Checkpoint:** 2026-12-13 EST. Owner reports coursework complete, pending instructor feedback. No further development or submission action authorized. Instructor grade and LMS receipt not independently inspected. Keep AIE separate from IDB, GET GPT and unrelated projects.

## 5Ws

- **Who:** Student establishes artistic intent, selects inputs, operates local programs, examines actual images, asks questions and approves results. ChatGPT assists with explanations, Python implementation, troubleshooting and interpretation. Instructor evaluates coursework.
- **What:** Activity 3.2, AI: From AI Winter to GPT (5%); Activity 3.3, Image Classification and Processing (10%). Both due December 14, 2026, 23:59 EST according to supplied LMS text.
- **Where:** FSO AIE Term C202612 Section 01, Week 3. Local Windows/Ubuntu WSL2 native Linux workspace `~/projects/Artificial_Intelligence_Ecosystem/Image_Classification`; separate intended GitHub assignment fork, not this coordination branch.
- **When:** Baseline and enhanced processing ran December 13; successful enhanced run at 21:40:43, file verification at 21:43:15 EST.
- **Why:** Demonstrate AI-assisted learning, real classification, interpretable spatial activation, reproducible artistic image processing and critical reflection.

## Activity 3.2 — discussion

Instructor presentation AI Learning Systems: historical failure to meet promises during AI Winter; transition from fixed rules to data-driven methods; transfer learning; Transformer self-attention; human–AI collaboration. Discussion used a game-development scenario: human creativity and judgment establish desired fidelity; AI analyzes photographic references, code and past failures. GET GPT was used as an example of actual retrieval from a collection of 522 records, **not** proof of permanent learning, improved reasoning, or improved execution. Draft addressed the discussion prompt. Attendance and individual submission not independently verified; owner reports work complete. No proprietary slides or student submission copied into this repo.

## Activity 3.3 — actual evidence

Instructor starter: https://github.com/Chelsea-Myers/Artificial_Intelligence_Ecosystem/tree/main/Image_Classification . Use original starter, not completed example. Original MobileNetV2/ImageNet model, 224x224 input, original Pillow Gaussian blur (128x128 resize, radius 2), Matplotlib save. Approved primary input was an AI-generated romantic celestial cityscape with Canon-inspired appearance, not a real Canon capture.

Python 3.14.4, WSL2 native storage, dependencies installed and CPU inference succeeded; TensorFlow CUDA unavailable during run. Model weights and class index downloaded. Baseline predicted steel_arch_bridge (0.08), fountain (0.08), pier (0.07). Enhanced run exact scores:

| Label | Score | Report display |
|---|---:|---:|
| steel_arch_bridge | 0.079737 | 8.0% |
| fountain | 0.078225 | 7.8% |
| pier | 0.068995 | 6.9% |

Low scores indicate limited confidence in these ImageNet classes, not calibrated probabilities or proof of identified objects. Grad-CAM used MobileNetV2 out_relu spatial activations and top class pre-softmax logit; global average gradient weights, positive weighted activation sum, normalization, resize and overlay. Actual activation grid 7x7, peak center (0.357,0.357) in normalized x/y coordinates. Strongest region means: middle-center 0.5250, middle-left 0.4864, top-center 0.3858. These are normalized activation values, not classification confidence. Overlay and heatmap decoded at 1024x1536. Region metrics examined; direct visual inspection of overlay by assistant not established. Avoid inferring exact object attribution from region coordinates.

Cinematic Sapphire filter: luminance-aware cool shadows, warm tones, highlight weighting, saturation, midtone contrast, subtle unsharp mask, no resizing. Parameter trials on cityscape and instructor axolotl sample:

| Input | Strength | Mean absolute RGB channel change (0–255) | Saturated-channel pixels before → after (%) |
|---|---:|---:|---:|
| Cityscape | 0.65 | 4.8535 | 0.1581 → 1.3342 |
| Cityscape | 1.0 | 7.5571 | 0.1581 → 1.5976 |
| Axolotl | 0.65 | 3.9345 | 0.0509 → 0.0517 |
| Axolotl | 1.0 | 6.1176 | 0.0509 → 0.0547 |

Both cityscape outputs preserved 1024x1536; both axolotl outputs preserved 1000x1000. Original blur output 369x369 RGBA, from square resize and plot export. Owner supplied both Sapphire cityscape images and expressed strong satisfaction; supplied side-by-side axolotl outputs and questioned subtle difference. This is genuine visual feedback, not an objective photorealism benchmark. Moderate 0.65 recommended for final effect, stronger trial retained. Higher strength yielded larger mean changes on both tested inputs. Increased saturated-channel pixels on cityscape expose a highlight-preservation tradeoff; no claim that every highlight was protected. Two-input experiment only.

### Local artifact evidence

Eight files decoded successfully. Hashes from actual run matched subsequent owner-supplied PowerShell file verification. Original input and original basic_filter.py unchanged according to before/after checks. Modified base_classifier.py, new_filter.py and images/ only in reported working tree. Exit code 0 for enhanced run.

| Image | SHA-256 |
|---|---|
| romantic_cityscape.png | 14feb69059e54a32af9153b6f4bd5f66cc9672db5037ffb20602a7b919f41942 |
| romantic_cityscape_blurred.png | 0c9562b98bd9c6d9f2171294a61de8eb8504dc5dc09208a7f2d06ddc615be64e |
| romantic_cityscape_gradcam.png | 1a9d57f81e519faf62b78d89463ac579cd92b71ff17f6ae002ff706c0f2b9d90 |
| romantic_cityscape_heatmap.png | ce0991bae106fabdb17bcfd4093ae726f92a21f488a9ea494664b4e9f754b676 |
| romantic_cityscape_sapphire.png | d061954d250dc3da80772fb323d7c20e1501c18bdabb4470248f1b9de22868b9 |
| romantic_cityscape_sapphire_strong.png | b5a3012f314c78abfbd647abe438cdb52364f17b08961341083e0b247d5e6bb8 |
| axolotl_sapphire.png | 3ef17ae34c6dff509c62708d3b85b2da4f77ce507bdd9f38074a1fde180f4286 |
| axolotl_sapphire_strong.png | d1c5b3a0a8d8a37e977b9748bcea30ebee45241d9dcc652ac45fe22345368c4c |

Publication: follow-up remote tree inspection verified that `Dulskinator96/Artificial_Intelligence_Ecosystem` main contains the modified `base_classifier.py` (Grad-CAM function present), `new_filter.py` (Sapphire function present), and all eight image files at the repository **root** (`images/`), with all eight image byte sizes matching the local receipts. Remote content hashes were not compared to local SHA-256 values. The nested `Image_Classification/` directory still contains the instructor starter, without the new filter or images. Correct project landing link: https://github.com/Dulskinator96/Artificial_Intelligence_Ecosystem . If the submitted report uses the nested directory link, it does not directly show the completed files; owner should supply the root link to instructor if necessary. No changes made to the submitted project repo or LMS. Student reported completion; LMS acceptance and grade remain unverified. Final report filename AIE_3.3_Final_Report.txt; student-controlled paste into LMS. No raw report, images, starter materials, venv, personal data or logs uploaded to this branch.

## Defects and reusable lessons

1. Initial fork clone failed with exit 128 (credentials prompt disabled; fork unavailable to assistant). Public upstream clone allowed local work to continue. Confirm repository identity and access before assuming a fork exists. WSL systemd-user warning and unknown .wslconfig keys did not prevent successful processing; no unrelated system changes needed.
2. Baseline ended exit 127 from trailing carriage return despite actual successful classifier and blur outputs. UTF-8 Base64 command transport eliminated this observed failure in the enhanced run. Distinguish processing results from transport exit state.
3. Keras input-structure warning was nonfatal. CPU inference succeeded; do not claim GPU acceleration. No performance benchmark or comparative AI productivity trial established.
4. Clipboard success message did not prove clipboard contents. User reported failure; readback/fallback correction supplied. Future commands should compare actual clipboard content, handle null/error, and minimize unnecessary repeated diagnostics. User explicitly prioritized finishing assignment over more diagnostics.
5. Code should be readable and commented where useful; retain verified functionality instead of cosmetic rewriting to imitate a human author. AI assistance expressly part of this exercise.
6. **Academic perspective fidelity:** internally use two distinct roles: student with sufficient but non-expert technical knowledge and AI with technical expertise. Produce one natural first-person student report grounded in the student's actual experience, questions, observations and developing understanding. Do not output back-and-forth dialogue unless asked, invent a conversation, attribute AI's implementation expertise to the student, or claim the student performed/understood work without evidence. Explicitly credit AI contributions and distinguish explanation from demonstrated understanding. Student specifically requested this correction after earlier reports overstated expertise and a dialogue rewrite misunderstood the intent.
7. **Reporting precision:** nearest tenth for presented measurements when requested; retain exact raw values and actual parameter settings for reproducibility. Avoid rounding away meaningful comparisons (especially small percentages); label units.
8. Source implementation and numeric receipts support functional execution, not exhaustive correctness or objective image fidelity. Verify actual publication and feedback separately; no rerun simply to create another receipt.

## Rubric closeout

Four equal 25% categories: code/images and accessible repo; specific heatmap analysis; custom filter description and experimentation; AI collaboration reflection. Local execution and artifact existence evidenced; owner visual acceptance of filter demonstrated. Earlier assistant estimate 97/100 was conditional, not actual grade and not independently validated. Remote root files verified as present; exact local/remote byte equality, LMS acceptance and instructor grade not established. Owner says done, pending feedback. Next action only: record actual feedback/grade when supplied and identify any improvements; no unsolicited reopening.
