"""Predict tomato leaf class with a saved checkpoint without retraining.
Usage: python quick_inference.py --image /path/to/leaf.jpg --checkpoint results/E2_seed2026_best.pth
The supplied models were trained on curated PlantVillage images, not clinically or agriculturally validated.
"""
from pathlib import Path
import argparse, json, torch
from PIL import Image
from torchvision import models
from torchvision.transforms import functional as TF

def predict(image_path, checkpoint, device='cpu'):
    root=Path(__file__).parent
    names=json.loads((root/'class_mapping.json').read_text())
    model=models.mobilenet_v3_small(weights=None)
    model.classifier[-1]=torch.nn.Linear(model.classifier[-1].in_features,len(names))
    state=torch.load(checkpoint,map_location='cpu',weights_only=True)
    model.load_state_dict(state,strict=True)
    model.to(device).eval()
    with Image.open(image_path) as im:
        rgb=im.convert('RGB')
    tensor=TF.normalize(TF.to_tensor(TF.resize(rgb,(224,224))),
                        [0.485,0.456,0.406],[0.229,0.224,0.225]).unsqueeze(0).to(device)
    with torch.inference_mode():
        probs=torch.softmax(model(tensor),dim=1)[0]
    val,idx=probs.max(dim=0)
    return {'predicted_label':names[int(idx)],'softmax_confidence':float(val),
            'checkpoint':str(checkpoint),'input_image':str(image_path),'model_input_shape':[1,3,224,224]}

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--image',required=True,help='Local RGB leaf photo')
    parser.add_argument('--checkpoint',default='results/E2_seed2026_best.pth')
    parser.add_argument('--device',default='cpu',choices=['cpu','cuda'])
    args=parser.parse_args()
    base=Path(__file__).parent
    ck=Path(args.checkpoint)
    if not ck.exists(): ck=base/args.checkpoint
    print(json.dumps(predict(args.image,ck,args.device),indent=2))
