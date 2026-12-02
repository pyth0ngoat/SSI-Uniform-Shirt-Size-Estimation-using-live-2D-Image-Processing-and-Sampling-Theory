from pathlib import Path
import pandas as pd
import json

ROOT_DIR = Path(__file__).resolve().parents[2]

df = pd.read_csv(ROOT_DIR / 'data/processed/analysis_boys.csv')
with open(ROOT_DIR / 'data/processed/class_map_BOYS.json') as f:
    cmap = json.load(f)

print("n=", len(df))
print("cmap=", cmap)
