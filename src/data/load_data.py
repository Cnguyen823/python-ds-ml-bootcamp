import pandas as pd
from pathlib import Path

def load_csv(name, base_dir='datasets'):
    return pd.read_csv(Path(base_dir)/name)
