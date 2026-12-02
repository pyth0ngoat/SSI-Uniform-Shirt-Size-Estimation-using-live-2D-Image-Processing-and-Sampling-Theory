import json
import os
import sys
from pathlib import Path
import pandas as pd

ROOT_DIR = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT_DIR / "src"))

from ssi.gate import gate

def run_tests():
    os.chdir(ROOT_DIR)
    # Test 1: EXPLORATORY synthetic
    with open(ROOT_DIR / "data/processed/class_map_SYNTH.json", "w") as f:
        json.dump({"status": "OK", "counts_before": [20, 21], "counts_after": [27, 14]}, f)
    pd.DataFrame({'a': range(41)}).to_csv(ROOT_DIR / "data/processed/analysis_synth.csv", index=False)
    
    s, r = gate("SYNTH")
    print(f"Synthetic Gate: {s} - {r}")
    assert s == "EXPLORATORY"
    print("Tests passed!")

if __name__ == '__main__':
    run_tests()

