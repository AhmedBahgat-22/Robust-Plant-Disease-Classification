"""Inference for the saved Checkpoint 3 E1/E2 pair; no training or weight downloads."""
from pathlib import Path
import json
from functools import lru_cache
import torch
from torchvision import models
from torchvision.transforms import functional as TF

ROOT = Path(__file__).resolve().parents[1]
LABELS = json.loads((ROOT / 'class_mapping.json').read_text(encoding='utf-8'))
DISPLAY = ['Bacterial spot', 'Early blight', 'Late blight', 'Leaf mold', 'Septoria leaf spot', 'Spider mites', 'Target spot', 'Yellow leaf curl virus', 'Mosaic virus', 'Healthy']
MEAN = (0.485, 0.456, 0.406)
STD = (0.229, 0.224, 0.225)
DEVICE = torch.device('cpu')
torch.set_num_threads(min(4, torch.get_num_threads()))

@lru_cache(maxsize=2)
def load_model(arm):
    if arm not in ('E1', 'E2'):
        raise ValueError('Unknown model')
    model = models.mobilenet_v3_small(weights=None)
    model.classifier[-1] = torch.nn.Linear(model.classifier[-1].in_features, len(LABELS))
    state = torch.load(ROOT / 'results' / f'{arm}_seed2026_best.pth', map_location=DEVICE, weights_only=True)
    model.load_state_dict(state, strict=True)
    return model.eval().to(DEVICE)

def prepare(image, brightness):
    # Same order as final notebook: resize, normalize, then float-domain stress.
    x = TF.normalize(TF.to_tensor(TF.resize(image.convert('RGB'), (224, 224))), MEAN, STD).unsqueeze(0)
    if brightness != 1.0:
        mean = torch.tensor(MEAN, dtype=x.dtype).view(1, 3, 1, 1)
        std = torch.tensor(STD, dtype=x.dtype).view(1, 3, 1, 1)
        x = (torch.clamp(torch.clamp(x * std + mean, 0, 1) * brightness, 0, 1) - mean) / std
    preview = TF.to_pil_image((x[0] * torch.tensor(STD).view(3,1,1) + torch.tensor(MEAN).view(3,1,1)).clamp(0,1))
    return x, preview

@torch.inference_mode()
def compare(image, brightness, truth=None):
    x, preview = prepare(image, brightness)
    output = {}
    for arm in ('E1', 'E2'):
        probs = load_model(arm)(x.to(DEVICE)).softmax(1)[0].cpu()
        values, indices = probs.topk(3)
        top = [{'label': DISPLAY[i], 'class_id': i, 'score': float(v)} for v, i in zip(values.tolist(), indices.tolist())]
        output[arm] = {'top': top, 'correct': None if truth is None else top[0]['class_id'] == truth}
    return output, preview
