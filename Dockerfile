FROM python:3.11-slim
WORKDIR /app
RUN pip install --no-cache-dir torch==2.10.0 torchvision==0.25.0 --index-url https://download.pytorch.org/whl/cpu
COPY requirements-demo.txt .
RUN pip install --no-cache-dir -r requirements-demo.txt
COPY web web
COPY class_mapping.json .
COPY results/E1_seed2026_best.pth results/E2_seed2026_best.pth results/
EXPOSE 7860
CMD ["python", "-m", "uvicorn", "web.server:app", "--host", "0.0.0.0", "--port", "7860"]
