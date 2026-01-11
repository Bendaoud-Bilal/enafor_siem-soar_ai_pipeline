import requests
import pandas as pd

df = pd.read_csv("anomaly_results.csv")
API="http://localhost:9000/api/case"
KEY="m5nrVSyzOsoIrvkt3CzgahA4pcScAR4r"

for idx,row in df.iterrows():
    data={"title":"SIEM Alert","description":str(row.to_dict())}
    headers={"Authorization":f"ApiKey {KEY}"}
    requests.post(API, headers=headers, json=data)
