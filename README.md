# Image-Based SSI Uniform Shirt-Size Estimation: Sampling Design, Sample Size, and Model Stability

A Sampling Theory & Applied Machine Learning study from the **Symbiosis Statistical Institute (SSI)**, Symbiosis International (Deemed University), examining whether a **single front-view 2D photograph** (via MediaPipe pose landmarks and silhouette segmentation) combined with **height** can estimate a student's SSI uniform shirt size (even sizes `32`–`46`).

> [!NOTE]
> **Full Study Report:** See [`PROJECT_REPORT.docx`](PROJECT_REPORT.docx) for the complete academic report, mathematical derivations, tables, and appendices.

---

## Key Findings at a Glance

| Aspect | Summary |
|---|---|
| **Sampling Design** | Stratified random sampling (`BOYS`, `GIRLS`), SRSWOR within strata, equal allocation: planned $n = 100$ ($50 + 50$) from a frame of $N = 257$ ($132$ Boys, $125$ Girls). Planned 95% margin of error $\pm 7.7$ percentage points (with FPC). |
| **Participation** | $69$ of $100$ selected students consented ($69.0\%$, Wilson 95% CI $59.4\%$–$77.2\%$): $43$ Boys and $26$ Girls ($38$ primary list, $31$ reserve list). $31$ did not consent (including $9$ recorded explicit refusals). |
| **Eligibility Gate & Modelled Cohort** | **Boys ($n = 42$):** $43$ consented, $1$ image failed QC $\rightarrow$ `FIT` (gate requires $n \ge 40$ and merged classes $\ge 15$). **Girls ($n = 26$):** all passed QC, but merged size classes collapsed to a single class $\rightarrow$ `NOT_FIT` (descriptive profile only; not modelled). |
| **Primary Model Results (Target B, Boys $n = 42$)** | **M2** (12 image features + height, Ridge): **74.0%** within $\pm 1$ size step $[63.2, 83.6]$ and **MAE 1.08** steps $[0.87, 1.28]$, vs. majority baseline **B0** ($54.8\%$, MAE $1.44$) and height-only **B1** ($65.1\%$, MAE $1.24$). |
| **Statistical Reading** | M2 scores highest on both primary metrics, but 95% intervals overlap and a permutation test of exact accuracy does not reject chance ($p = 0.173$). Results are promising but **statistically inconclusive** at $n = 42$. |
| **Label Quality ($n = 19$ tape subset)** | Self-reported shirt size matched the tape-based chart size exactly for $6/19$ ($31.6\%$) and within $\pm 1$ size step for $12/19$ ($63.2\%$; quadratic weighted $\kappa = 0.621$). Duplicate chest readings had a technical error of measurement of $1.19\text{ cm}$, placing a ceiling on attainable accuracy. |
| **Sampling Simulation** | On the collected pool ($n = 20, 30, 40$), stratified equal allocation covered both categories in $100\%$ of draws (vs. $96.25\%$ for SRSWOR at $n = 20$) and stratification reduced mean-height RMSE by roughly $40\%$–$45\%$. |
| **Practical Takeaway** | Use image-based size estimation as a **starting suggestion**, not a replacement for physical measurement; retain tape confirmation for uncertain cases. |

### Target B Model Comparison (Boys, $n = 42$, 5-fold $\times$ 20-repeat CV)

| Model | Inputs | Learner | Within $\pm 1$ step (%) | MAE (size steps) | Exact (%) | RMSE |
|---|---|---|---|---|---|---|
| **B0** | None | Majority baseline | $54.8\ [40.5, 69.0]$ | $1.44\ [1.16, 1.74]$ | $21.4\ [9.5, 33.3]$ | $1.73\ [1.47, 1.99]$ |
| **B1** | Height (`cm`) | Ridge regression | $65.1\ [50.6, 77.9]$ | $1.24\ [1.00, 1.51]$ | $23.6\ [12.6, 35.1]$ | $1.52\ [1.24, 1.79]$ |
| **M1** | 12 image features | Ridge regression | $61.1\ [49.0, 72.7]$ | $1.42\ [1.15, 1.70]$ | $19.0\ [11.9, 27.9]$ | $1.74\ [1.43, 2.03]$ |
| **M2** | 12 image features + Height | Ridge regression | **$74.0\ [63.2, 83.6]$** | **$1.08\ [0.87, 1.28]$** | **$28.1\ [18.6, 38.0]$** | **$1.34\ [1.09, 1.57]$** |
| **M3** | 12 image features | Random Forest | $57.7\ [44.6, 70.1]$ | $1.44\ [1.17, 1.74]$ | $20.8\ [12.0, 29.8]$ | $1.76\ [1.47, 2.06]$ |

---

## Try It Out: Interactive Demo (`demo.py`)

You can run the real-time webcam or image/video demo immediately after cloning—no raw study photos are needed, as the trained model (`models/boys_model.joblib`) and MediaPipe pose model (`pose_landmarker_heavy.task`) are included in the repository.

### 1. Prerequisites & Installation

Python 3.10+ is recommended.

```bash
git clone <your-repo-url>
cd Sampling-Project

python3 -m venv .venv
source .venv/bin/activate   # On Windows: .venv\Scripts\activate

pip install -r requirements.txt
```

### 2. Run with a Webcam

```bash
python demo.py
```

**On-screen controls:**
- Press **`B`** — Boys' uniform estimation mode
- Press **`G`** — Girls' uniform mode (intentionally displays *"Girls' prediction is not available (not enough data)"* per the `NOT_FIT` eligibility gate)
- Press **`Q`** — Quit

When **`B`** is active, stand in full view facing the camera. Once 10 consecutive frames pass quality control (single person, key landmarks visible, full body height between 30%–95% of frame height, feet visible, brightness 30–220, shoulder tilt $\le 5^\circ$, Laplacian sharpness $\ge 50$), `demo.py` selects the sharpest frame, extracts the 12 scale-free body features, and displays the predicted SSI shirt size (`32`–`46`).

### 3. Run on an Image or Video File

```bash
# GUI window mode with an image or video
python demo.py --input path/to/full_body_photo.jpg

# Headless CLI mode (automatically runs in Boys mode and prints result or QC failure)
python demo.py --input path/to/full_body_photo.jpg --headless
```

> [!IMPORTANT]
> **About the demo model:** Because `demo.py` operates purely from camera frames without asking for your height, `src/ssi/save_model.py` exports **M1** (Ridge regression trained on the **12 image features only**, $n = 42$) to `models/boys_model.joblib`. In the study, combining image features with height (**M2**) performed better than image features alone (**M1**). Also remember that a single 2D front-view photograph cannot measure front-to-back chest depth or circumference, and loose clothing distorts silhouette widths.

---

## Repository Structure

```text
Sampling-Project/
├── config.yaml                   # Reproducibility seed, QC thresholds, CV/bootstrap/gate parameters
├── requirements.txt              # Python dependencies
├── pytest.ini                    # Sets pythonpath = src, testpaths = tests, and skips tests/scratch
├── demo.py                       # Live webcam / image / video prediction demo
├── run_all.py                    # Top-level pipeline runner (see note in Pipeline section)
├── pose_landmarker_heavy.task    # MediaPipe Pose Landmarker (Heavy) task bundle
├── PROJECT_REPORT.docx           # Complete M.Sc. Sampling Theory project report
├── models/
│   ├── boys_model.joblib         # Pre-trained M1 Ridge pipeline for demo.py
│   └── boys_model_meta.json      # Model metadata and feature list
├── data/
│   ├── raw/
│   │   ├── responses_export.xlsx.xlsx  # Anonymized survey export (no names/PRNs)
│   │   ├── frame_counts.csv            # Population frame counts by category/batch (N = 257)
│   │   └── outcomes_by_cell.csv        # Selection/contact/consent outcomes by cell
│   ├── interim/                  # Validated responses, photo manifest, QC decisions, 12+2 extracted features
│   └── processed/                # Model-ready Boys/Girls/Synth CSVs and gate class maps
├── src/ssi/                      # Modular project pipeline package
│   ├── config.py                 # Config loader & global RNG seeding (seed = 20260929)
│   ├── ingest.py                 # S1: Survey ingestion, validation & data audit
│   ├── photos.py                 # S2: Raw photo manifest, EXIF handling & duplicate hash checks
│   ├── qc.py                     # S3: Automated MediaPipe QC + contact sheet / manual QC merge
│   ├── features.py               # S4: Face blurring & 12 scale-free pose/silhouette features
│   ├── targets.py                # S5: Target encoding, class-merging check & analysis datasets
│   ├── sampling.py               # S6: Stratum weights, FPC precision, hypothesis tests & estimates
│   ├── gate.py                   # Eligibility gate (FIT / EXPLORATORY / NOT_FIT)
│   ├── modeling_boys.py          # S7: Repeated CV, LOO, bootstrap CIs, permutation test & sensitivity
│   ├── modeling_girls.py         # S8: Gate check for Girls (exits on NOT_FIT)
│   ├── descriptives_girls.py     # S9: Descriptive summary for the 26 consented Girls
│   ├── tape_agreement.py         # S10: Reported size vs. tape-chart size & quadratic weighted kappa
│   ├── experiments.py            # S11: Part A learning curve & Part B Monte Carlo design simulation
│   ├── save_model.py             # Fits & exports models/boys_model.joblib + metadata
│   ├── figures.py / new_figures.py # Generates study plots and schematic diagrams
│   ├── verify.py / cross_check.py  # Privacy scan (PRNs/names) & verification checklist
│   └── report*.py / check_report.py # Report facts, skeleton & docx generation helpers
├── outputs/
│   ├── tables/                   # CSV/TXT/MD statistical tables, gate records, and audit reports
│   ├── figures/                  # Generated PNG charts (300 dpi)
│   ├── report/                   # Markdown/DOCX report outputs and facts.json
│   └── verification_report.md    # Automated verification and privacy audit checklist
└── tests/                        # Unit & golden-expectation tests (plus scratch/ dev scripts)
```

### Privacy & Excluded Files

In accordance with study ethics and `.gitignore`:
- Raw and face-blurred student photographs (`data/photos_raw/`, `data/photos_blurred/`), any `*PRN*` files, and `outputs/logs/` are **not** included in this repository.
- Participants were aged $\ge 18$, gave informed consent, and were assigned random station codes (`P001`, `P002`, ...). Names and 11-digit PRNs were stripped prior to analysis (verified by `src/ssi/verify.py`).
- Anonymized intermediate outputs (`data/interim/features.csv`, `data/interim/responses_valid.csv`, `data/interim/qc_manual.csv`) and processed datasets (`data/processed/analysis_boys.csv`, `data/processed/analysis_girls.csv`) **are** included so every statistical and modelling step can be reproduced directly.

---

## Reproducing the Workflow

### Option A: Reproduce Analysis, Modelling & Simulations (Using Included Anonymized Data)

Because raw photos are excluded for privacy, start from `data/interim/` and `data/processed/` using `PYTHONPATH=src`:

```bash
export PYTHONPATH=src   # On Windows PowerShell: $env:PYTHONPATH="src"

# 1. Build processed datasets & class maps (from responses_valid, qc_manual, features)
python -m ssi.targets

# 2. Sampling weights, FPC intervals, hypothesis tests & population estimates
python -m ssi.sampling

# 3. Check category eligibility gates (BOYS -> FIT, GIRLS -> NOT_FIT)
python -m ssi.gate

# 4. Run Boys modelling (Target B & exploratory Target C, CV, LOO, bootstrap, permutation, sensitivity)
python -m ssi.modeling_boys

# 5. Run Girls gate check & descriptive profile
python -m ssi.modeling_girls
python -m ssi.descriptives_girls

# 6. Tape-vs-reported label agreement (n = 19 subset)
python -m ssi.tape_agreement

# 7. Learning curve (Part A) & Monte Carlo sampling design comparison (Part B)
python -m ssi.experiments

# 8. Export the Boys M1 model for demo.py
python -m ssi.save_model

# 9. Generate figures and run privacy/verification checks
python -m ssi.figures
python -m ssi.new_figures
python -m ssi.verify
python -m ssi.cross_check
```

### Option B: Run the Full Pipeline from Raw Photos (Your Own Data)

If you collect your own dataset with a matching survey export (`data/raw/responses_export.xlsx.xlsx`) and front-view full-body images named by participant code (`data/photos_raw/P001.jpg`, etc.):

```bash
export PYTHONPATH=src

python -m ssi.ingest     # Validate responses & generate data_audit.md
python -m ssi.photos     # Build photo_manifest.csv & check resolution/EXIF/hashes
python -m ssi.qc         # Automated MediaPipe QC checks -> qc_report.csv
python -m ssi.features   # Gaussian face-blurring (data/photos_blurred/) & 12-feature extraction
```

Then proceed with **Option A** from `python -m ssi.targets` onward.

> [!NOTE]
> `run_all.py` currently calls older entry-point names (`ingest.main`, `photos.main`, `qc.process_qc`, `features.process_features`) for stages S1–S4 and requires raw images in `data/photos_raw/`. Running the modules directly via `python -m ssi.<module>` as shown above is the reliable way to execute either Option A or Option B.

---

## Feature Engineering & Configuration

### Extracted Image Features (`src/ssi/features.py`)

Using MediaPipe `PoseLandmarker` (`pose_landmarker_heavy.task`) with segmentation masks enabled, each accepted image is face-blurred and reduced to **12 scale-free features** normalized by body height in pixels ($H_{\text{body}}$) or pairwise ratios (plus `height_cm` from the survey for B1/M2):

1. `shoulder_w` — Landmark shoulder-to-shoulder width / $H_{\text{body}}$
2. `shoulder_w_sil` — Silhouette mask width at shoulder level / $H_{\text{body}}$
3. `chest_w_sil` — Silhouette mask width at chest level ($25\%$ from shoulder to hip) / $H_{\text{body}}$
4. `waist_w_sil` — Silhouette mask width at waist level ($60\%$ from shoulder to hip) / $H_{\text{body}}$
5. `hip_w_sil` — Silhouette mask width at hip level / $H_{\text{body}}$
6. `torso_len` — Mid-shoulder to mid-hip distance / $H_{\text{body}}$
7. `arm_len` — Average shoulder-to-wrist Euclidean distance / $H_{\text{body}}$
8. `leg_len` — Mid-hip to mid-ankle distance / $H_{\text{body}}$
9. `area_ratio` — Silhouette mask area / $H_{\text{body}}^2$
10. `ratio_chest_hip` — `chest_w_sil / hip_w_sil`
11. `ratio_shoulder_torso` — `shoulder_w_sil / torso_len`
12. `ratio_waist_chest` — `waist_w_sil / chest_w_sil`

*(Two pose quality angles, `shoulder_tilt_deg` and `torso_lean_deg`, are also logged in `features.csv`.)*

### Configuration (`config.yaml`)

Key settings in [`config.yaml`](config.yaml):
- **Random seed:** `20260929`
- **SSI shirt sizes:** `[32, 34, 36, 38, 40, 42, 44, 46]`
- **Eligibility gate:** `min_category_n: 40`, `not_fit_below: 30`, `min_class_n: 10`, `fit_class_min: 15`
- **Evaluation:** `folds: 5`, `repeats: 20`, `bootstrap: 1000`, `permutations: 2000`
- **Models:** Ridge (`ridge_alpha: 1.0`), Random Forest (`n_estimators: 300`, `max_depth: 3`, `min_samples_leaf: 3`)

---

## Running Tests

The unit and golden-expectation test suite is under `tests/` (`pytest.ini` configures `pythonpath = src`):

```bash
pytest tests/
```

---

## Limitations & Scope

- **Consent & Coverage:** $69/100$ selected students consented; `MSC_1` accounts for $47.8\%$ of respondents vs. $17.5\%$ of the frame, while `MSC_2` had $0$ participants.
- **Girls Cohort Not Modelled:** With $26$ consented Girls ($13$ wearing size `32`), merged size classes could not satisfy the eligibility gate (`NOT_FIT`).
- **2D Geometry & Clothing:** A single front-view photo cannot observe chest depth/circumference, and $17$ of $69$ participants wore loose tops, hoodies, or heavy layers.
- **Label Noise:** Self-reported shirt sizes only moderately agree with tape-chart measurements ($\kappa = 0.621$), bounding supervised model performance.

---

## Credits

- **Team:** Ayush, Kapil, Vaishnavi, Mithilesh — M.Sc. (Applied Statistics & Data Science), Symbiosis Statistical Institute (2025–2026)
- **Guidance:** Prof. Dr. Madhulika Mishra, Assistant Professor, Symbiosis Statistical Institute
- **Key Libraries:** [MediaPipe](https://developers.google.com/mediapipe), [scikit-learn](https://scikit-learn.org/), `pandas`, `numpy`, `scipy`, `statsmodels`, `opencv-python`, `matplotlib`
