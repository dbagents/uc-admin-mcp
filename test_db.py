import requests
from config import DATABRICKS_HOST, DATABRICKS_TOKEN, WAREHOUSE_ID

url = f"{DATABRICKS_HOST}/api/2.0/sql/statements"

payload = {
    "statement": "SHOW CATALOGS",
    "warehouse_id": WAREHOUSE_ID
}

headers = {
    "Authorization": f"Bearer {DATABRICKS_TOKEN}",
    "Content-Type": "application/json"
}

response = requests.post(
    url,
    headers=headers,
    json=payload
)

print("Status:", response.status_code)
print(response.json())