"""Offline audit: recompute saved clean-test metrics from saved predictions.
Does not load the raw PlantVillage images or claim to repeat model evaluation.
Run: python reproduce_and_verify.py
"""
from pathlib import Path
import json, pandas as pd
from sklearn.metrics import accuracy_score, f1_score
p=Path(__file__).parent
r=p/'results'
pred=pd.read_csv(r/'test_predictions_with_ids.csv')
summ=pd.read_csv(r/'final_comparison_by_seed.csv')
assert len(pred)==6*3639, f'Unexpected predictions: {len(pred)}'
for (arm,seed),group in pred.groupby(['arm','seed']):
    row=summ[(summ.arm==arm)&(summ.seed==seed)].iloc[0]
    a=accuracy_score(group.true_idx,group.pred_idx)
    f=f1_score(group.true_idx,group.pred_idx,average='macro',zero_division=0)
    assert abs(a-row.clean_accuracy)<1e-10 and abs(f-row.clean_macro_f1)<1e-10
    print(f'{arm} seed {seed}: n={len(group)}, accuracy={a:.6f}, macro-F1={f:.6f} PASS')
print('PASS: saved test prediction tables are consistent with clean metric summary')
