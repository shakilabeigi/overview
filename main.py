from fastapi import FastAPI, HTTPException
import pandas as pd
import requests
import io
from overview_core import generate_overview  

app = FastAPI(title="Overview API")

@app.get("/overview")
def overview_get(dataset_url: str):
 
    try:
        response = requests.get(dataset_url)
        response.raise_for_status() 

        df = pd.read_csv(io.StringIO(response.text))

    except Exception as e:
        raise HTTPException(status_code=400, detail=f"خطا در دریافت یا خواندن دیتاست: {e}")

    overview = generate_overview(df)
    return overview
