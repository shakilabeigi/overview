# overview_core.py
import pandas as pd
import json
from utils import dataset_stats, missing_percentage

def generate_overview(df: pd.DataFrame) -> dict:
    
    stats = dataset_stats(df)
    missing_dict = missing_percentage(df)
    stats["Missing cells (%) per column"] = missing_dict
    return stats
