from io import BytesIO
import base64
from contextlib import asynccontextmanager
from pathlib import Path
from fastapi import FastAPI, File, Form, UploadFile, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from PIL import Image, UnidentifiedImageError
from starlette.concurrency import run_in_threadpool
from .model import compare, load_model, DISPLAY

STATIC = Path(__file__).parent / 'static'
MAX_BYTES = 10 * 1024 * 1024
Image.MAX_IMAGE_PIXELS = 24_000_000

@asynccontextmanager
async def lifespan(app):
    await run_in_threadpool(load_model, 'E1')
    await run_in_threadpool(load_model, 'E2')
    yield

app = FastAPI(title='Tomato Leaf Lab', lifespan=lifespan)
app.mount('/static', StaticFiles(directory=STATIC), name='static')

@app.get('/')
def index():
    return FileResponse(STATIC / 'index.html')

@app.get('/api/health')
def health():
    return {'status': 'ok', 'seed': 2026, 'models': ['E1', 'E2']}

@app.get('/api/classes')
def classes():
    return DISPLAY

@app.post('/api/predict')
async def predict(image: UploadFile = File(...), brightness: float = Form(1.0), truth: int = Form(-1)):
    if not 0.5 <= brightness <= 1.5 or truth not in range(-1, len(DISPLAY)):
        raise HTTPException(400, 'Invalid brightness or reference label.')
    raw = await image.read(MAX_BYTES + 1)
    await image.close()
    if not raw or len(raw) > MAX_BYTES:
        raise HTTPException(400, 'Choose an image smaller than 10 MB.')
    try:
        with Image.open(BytesIO(raw)) as handle:
            if handle.format not in ('JPEG', 'PNG', 'WEBP') or handle.width * handle.height > 24_000_000:
                raise ValueError('Unsupported image format or dimensions.')
            rgb = handle.convert('RGB')
    except (UnidentifiedImageError, OSError, ValueError, Image.DecompressionBombError):
        raise HTTPException(400, 'Choose a valid JPG, PNG or WebP image (up to 24 megapixels).')
    output, preview = await run_in_threadpool(compare, rgb, brightness, None if truth == -1 else truth)
    buf = BytesIO(); preview.save(buf, format='PNG')
    return {'models': output, 'brightness': brightness, 'preview': 'data:image/png;base64,' + base64.b64encode(buf.getvalue()).decode('ascii')}
