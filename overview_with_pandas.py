import pandas as pd
import json
from utils import load_dataset 
from utils import dataset_stats
from utils import save_dict_to_json
from utils import missing_percentage

df = load_dataset("payment.csv")

stats = dataset_stats(df)

save_dict_to_json(stats, "dataset_statistics1.json")

missing_dict = missing_percentage(df)

with open("dataset_statistics1.json", "r", encoding="utf-8") as f:
    dataset_stats = json.load(f)

dataset_stats["Missing cells (%) per column"] = missing_dict

with open("dataset_statistics1.json", "w", encoding="utf-8") as f:
    json.dump(dataset_stats, f, indent=4, ensure_ascii=False)