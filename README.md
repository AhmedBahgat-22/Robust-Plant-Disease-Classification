# Robust Plant Disease Classification Under Illumination Changes

A controlled deep learning study on tomato-leaf classification using PyTorch and MobileNetV3-Small. Istanbul Arel University, LCEN360 Deep Learning, Fall 2026.

**Team:** Ahmed Abdelmoula and Mahamadou Traore.

## Tomato Leaf Lab

A custom responsive HTML/CSS/JavaScript interface with FastAPI and PyTorch. Upload a tomato leaf, adjust brightness (0.50–1.50), compare the E1/E2 predictions and top three softmax scores, and optionally supply the reference label.

**Public deployment status:** Not deployed. This repository currently contains the application source and selected measured results. The three checkpoint notebooks (including saved Checkpoint 3 outputs), frozen split manifests, measured evaluation tables, six original training histories and notebook-rendered figures are available here. The six trained weights, full unabridged notebook originals and other binary course artifacts remain in the original package. The application requires the actual seed-2026 checkpoints, not randomly initialized models.

### Local demo

After obtaining the two original files `results/E1_seed2026_best.pth` and `results/E2_seed2026_best.pth` from the project package:

```bash
python -m venv .venv
# Windows PowerShell: .venv\Scripts\Activate.ps1
# Linux/macOS: source .venv/bin/activate
python -m pip install -r requirements-demo.txt
python -m uvicorn web.server:app --host 127.0.0.1 --port 7860
```

Open http://127.0.0.1:7860. For Docker, after restoring the checkpoints: `docker build -t tomato-leaf-lab .` and `docker run --rm -p 7860:7860 tomato-leaf-lab`.

## Research question

Can training-time brightness augmentation improve mean macro-F1 under four synthetic brightness stresses by at least 0.03, without a clean macro-F1 reduction greater than 0.02?

- **E1 (baseline):** ImageNet-pretrained MobileNetV3-Small, training-only horizontal and vertical flips.
- **E2 (candidate):** identical architecture, matched starting state, flips and training budget; adds brightness U(0.65, 1.35) with probability 0.5.
- Three paired seeds (11, 23, 2026), six five-epoch full-fine-tuning runs, AdamW, batch 64, Tesla T4.

## Dataset and results

PlantVillage tomato color subset, ten inherited labels. Frozen image-level splits: 11,607 train, 2,901 validation, 3,639 test (18,147 records). Zero exact SHA-256 cross-split matches; one duplicate within test and 30 unadjudicated perceptual-hash pairs.

| Metric (three-seed mean) | E1 | E2 |
|---|---:|---:|
| Clean accuracy | 0.9934 | 0.9934 |
| Clean macro-F1 | 0.9921 | 0.9922 |
| Four-stress macro-F1 | 0.8881 | 0.9851 |
| Two-extreme macro-F1 | 0.8158 | 0.9793 |
| Mean training time (T4) | 223.7 s | 231.9 s |

Mean paired four-stress gain: **+0.0971 (9.71 percentage points)**; sample SD 0.0130. Stress factors: 0.50, 0.75, 1.25 and 1.50. The numerical objectives were met for synthetic brightness on this split.

[Measured per-seed results](results/final_comparison_by_seed.csv) · [Recorded environment](results/environment_and_config.json) · [Clean metrics](results/clean_test_metrics.csv) · [Stress metrics](results/brightness_stress_metrics.csv) · [Training runs](results/training_runs.csv) · [Notebook-rendered figures](results/notebook_figures/) · [Archived verification](docs/VERIFICATION.md)

### Development checkpoints

- Checkpoint 1: B0 CNN pilot, 85.41% clean accuracy and 79.83% macro-F1; different historical protocol.
- Checkpoint 2: single-seed E1/E2 comparison, extreme-stress macro-F1 0.7819 vs 0.9784.
- Checkpoint 3: three matched seed pairs, deterministic augmentation, frozen manifests, error analysis and saved inference.

## Reproduction

Dataset: [mohanty/PlantVillage](https://huggingface.co/datasets/mohanty/PlantVillage), revision `9e97599868962bd0079b8db4b7f1efa9185fa1e7`. The final notebook obtains three frozen manifests from the [team research repository](https://github.com/Mahamadou-M-Traore/Mahamadou-M-Traore-RoBusT-PLANT-DISEASE-CLASSIFICATION-UNDER-ILLUMINATION-CHANGES/tree/7ed7b2003c59e18f31146a248247850bda0b71fb). See [reproduction notes](docs/REPRODUCTION.md).

The raw dataset is not redistributed. Original six training runs took about 22.8 minutes excluding setup and evaluation. A fresh full Colab run has not been verified. Final course video and notebook-sharing links are pending.

## Repository structure

| Location | Contents |
|---|---|
| `web/` | Responsive web interface and checkpoint inference API |
| `results/` | Measured result tables, six byte-verified training histories, figures and recorded configuration |
| `notebooks/` | Checkpoint 1, 2 and 3 notebook archives |
| `data/manifests/` | Three frozen split manifests |
| `tests/` | CPU API smoke test (requires original model weights) |
| `quick_inference.py` | Single-image inference (requires checkpoint) |
| `reproduce_and_verify.py` | Offline metric audit (requires saved prediction CSV) |
| `Dockerfile` | CPU deployment configuration |
| `docs/` | Reproduction and deployment notes |

## Limitations and attribution

Closed-set research prototype, not agricultural diagnosis or treatment advice. Softmax scores are not calibrated probabilities. Physical-leaf independence and external field generalization remain unverified; the test set was used in Checkpoint 2.

PlantVillage, ImageNet pretrained weights and PyTorch/torchvision are reused. References: Hughes & Salathé (2015), Mohanty et al. (2016), Howard et al. (2019), Noyan (2022), Hendrycks & Dietterich (2019). Dataset and weight redistribution terms must be verified before publishing original assets. ChatGPT assisted with explanations, debugging, documentation and interface construction. Reported experiment numbers come from saved runs.

The complete course package includes additional binary artifacts and personal academic documentation, which are not included in this public source-only transfer.
