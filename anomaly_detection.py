from opensearchpy import OpenSearch
import pandas as pd
from pyod.models.iforest import IForest

# Connect to Wazuh indexer
es = OpenSearch(
    hosts=[{"host": "localhost", "port": 9200}],
    http_auth=("admin", "SecretPassword"),
    use_ssl=True,
    verify_certs=True,
    ssl_assert_hostname=False,
    ca_certs="C:\\Users\\MyTEK Dz\\Desktop\\siem-project\\wazuh-docker\\single-node\\config\\wazuh_indexer_ssl_certs\\root-ca.pem"
)

resp = es.search(index="wazuh-alerts-*", size=1500)
df = pd.json_normalize([hit["_source"] for hit in resp["hits"]["hits"]])

print("Available columns:", df.columns.tolist())

# Select only numeric fields
numeric_features = df[[
    "rule.level",
    "rule.firedtimes",
    "data.sca.score",
    "data.sca.total_checks",
    "data.win.system.eventID",
    "data.win.system.level"
]].fillna(0)

# Fit Isolation Forest
model = IForest()
model.fit(numeric_features)

df["anomaly"] = model.predict(numeric_features)
df.to_csv("anomaly_results.csv", index=False)

print("Done!")
