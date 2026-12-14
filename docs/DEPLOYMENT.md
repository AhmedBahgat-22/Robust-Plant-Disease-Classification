# Deploy Tomato Leaf Lab

Public hosting is not yet configured or verified. The FastAPI application requires the exact original `results/E1_seed2026_best.pth` and `results/E2_seed2026_best.pth` files from the course package. No dummy predictions are used.

For Hugging Face Spaces, create a Docker Space with CPU hardware, verify the model/data redistribution terms, and transfer `web/`, `class_mapping.json`, `requirements-demo.txt`, `Dockerfile`, `.dockerignore`, and the two original weights. Set the Space README front matter to `sdk: docker` and `app_port: 7860`.

Verify the hosted build, open the site in a separate browser session, test a known leaf image at brightness 1.00 and 0.50, and test invalid inputs and reset. Only then add the actual working link to README.md. Do not publish private academic documents or student IDs.
