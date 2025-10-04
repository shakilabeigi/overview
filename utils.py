import pandas as pd

def load_dataset(file_path: str) -> pd.DataFrame:
    
    return pd.read_csv(file_path)


def dataset_stats(df: pd.DataFrame) -> dict:
    stats = {
        "Number of observations": int(len(df)),
         "Size of obser":df.size,
        "Number of variables": int(df.shape[1]),
        "Cells": int(df.size),
        "Duplicate rows": int(df.duplicated().sum()),
        "Duplicate rows (%)": round((df.duplicated().sum() / len(df)) * 100, 2),
        "Missing cells": int(df.isna().sum().sum()),
        "Missing cells (%)": round(df.isna().sum().sum() * 100 / df.size, 2),
        "Number of columns with missing values": int(df.isna().any().sum()),
        "Number of columns with all missing values": int(df.isna().all().sum()),
        "Memory_size_bytes": int(df.memory_usage(deep=True).sum()),
        "Memory_size_mb": round(df.memory_usage(deep=True).sum() / (1024**2), 2),
    }
    return stats



import json

def save_dict_to_json(data: dict, file_path: str):
    
    with open(file_path, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=4, ensure_ascii=False)


# from ydata_profiling import ProfileReport

# def profile_to_dict(profile: ProfileReport) -> dict:
    
#     report_json = profile.to_json()       
#     report_dict = json.loads(report_json)
#     return report_dict

import yaml

def remap_dict_keys(data: dict, yaml_path: str, mapping_section: str = "key_mapping") -> dict:
   
    with open(yaml_path, "r", encoding="utf-8") as f:
        config = yaml.safe_load(f)
    
    key_mapping = config.get(mapping_section, {})
    remapped_data = {key_mapping.get(k, k): v for k, v in data.items()}
    return remapped_data



def missing_percentage(df: pd.DataFrame) -> dict:
    
    missing_percentage = df.isnull().mean() * 100
    return {column: round(percentage, 2) for column, percentage in missing_percentage.items()}