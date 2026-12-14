"""CPU API smoke test using synthetic pixels, not a test of plant-disease accuracy."""
from pathlib import Path
import sys
from io import BytesIO
from PIL import Image
from fastapi.testclient import TestClient
sys.path.insert(0, str(Path(__file__).resolve().parents[1]))
from web.server import app
from web.model import load_model

buf = BytesIO()
Image.new('RGB', (310, 240), (130, 80, 20)).save(buf, 'PNG')
raw = buf.getvalue()
with TestClient(app) as client:
    assert client.get('/').status_code == 200
    assert client.get('/api/health').status_code == 200
    assert len(client.get('/api/classes').json()) == 10
    for factor in (0.5, 1.0, 1.5):
        response = client.post('/api/predict', files={'image': ('synthetic.png', raw, 'image/png')}, data={'brightness': factor, 'truth': 2})
        assert response.status_code == 200, response.text
        result = response.json()
        assert result['brightness'] == factor
        assert set(result['models']) == {'E1', 'E2'}
        for arm in ('E1', 'E2'):
            assert len(result['models'][arm]['top']) == 3
            assert all(0 <= x['score'] <= 1 for x in result['models'][arm]['top'])
            assert isinstance(result['models'][arm]['correct'], bool)
        print(f'PASS: synthetic image, brightness {factor}')
    for image, params in ((b'not an image', {}), (raw, {'brightness': 9}), (raw, {'truth': 10})):
        response = client.post('/api/predict', files={'image': ('input.png', image, 'image/png')}, data=params)
        assert response.status_code == 400, response.text
    for arm in ('E1', 'E2'):
        assert sum(p.numel() for p in load_model(arm).parameters()) == 1528106
    print('PASS: invalid input rejection; both saved checkpoints and architecture loaded')
