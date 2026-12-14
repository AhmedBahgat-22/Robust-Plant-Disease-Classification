# Verification status (archived project evidence)

- The original package records a successful CPU API smoke test using both supplied E1/E2 seed-2026 weights and synthetic RGB inference at factors 0.50, 1.00 and 1.50. Invalid images and out-of-range inputs were rejected. This tests execution, not disease classification accuracy.
- All six clean-test metrics were recomputed from saved per-image predictions and matched the archived values. See `demo-test-log.txt`.
- Static HTML/CSS layout was rendered at desktop and mobile sizes; it is a layout preview only. Live browser end-to-end testing was blocked by the sandbox's localhost navigation policy.
- No fresh full-data GPU evaluation, real-image interface test, Docker build, or hosted deployment is verified here. The 30 flagged near-duplicate pairs remain unresolved.
- Frozen manifests and notebook archives are now present in this repository. Original complete binary evidence and the six trained weights still need to be transferred. Video and final shared Colab links are pending.
