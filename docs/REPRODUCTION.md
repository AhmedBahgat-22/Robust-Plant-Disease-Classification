# Reproduction notes

Final protocol: three paired seed comparisons, E1 vs E2. Train 11,607; validation 2,901; test 3,639. The test contains 3,638 unique exact hashes.

Dataset source: `mohanty/PlantVillage` (Hugging Face), revision `9e97599868962bd0079b8db4b7f1efa9185fa1e7`, `data.zip`. Frozen manifests at team repository commit `7ed7b2003c59e18f31146a248247850bda0b71fb`:

| File | Expected Git blob SHA-1 |
|---|---|
| manifest_train_v2.csv | 9ae2a363bd34eba582a900d78d42187894bc5382 |
| manifest_val_v2.csv | 8eac89bde906cb5d5f07a9fdb0b176187388ff2b |
| manifest_test_v2.csv | 3fc4faeabacc3e725bb3c213ba02fd09b1f7c084 |

The final course notebook checks the manifests and image hashes before training. It uses RGB 224x224, ImageNet normalization, MobileNetV3-Small with 10 logits and 1,528,106 trainable parameters. Five epochs, AdamW lr 0.001, weight decay 0.0001, batch 64, cosine schedule, cross entropy, T4 mixed precision. The best epoch is selected by validation macro-F1.

Restore the executed notebook from the course package, select GPU in Colab, and run all cells. The original training time was 22.8 minutes across six runs, excluding download/setup/evaluation. No fresh run has been verified.

For offline metric verification restore `results/test_predictions_with_ids.csv`, install requirements.txt, then run `python reproduce_and_verify.py`.

For single-image inference restore the original checkpoint and run `python quick_inference.py --image /path/to/leaf.jpg --checkpoint results/E2_seed2026_best.pth`.

The earlier pilot and CP2 differ from the final paired comparison. Physical-leaf independence, real-field performance, and a newly untouched holdout for the whole development history are not established.
