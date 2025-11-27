import requests
import json

BASE_URL = "http://127.0.0.1:8005"
VECTOR = [0.1] * 384  # The same vector we upserted

print("Testing Search Endpoint...")

payload = {
    "vector": VECTOR,
    "top_k": 5,
    "threshold": 0.0
}

try:
    response = requests.post(f"{BASE_URL}/search/vector", json=payload)
    print(f"Status Code: {response.status_code}")
    if response.status_code == 200:
        results = response.json()
        print(f"Found {len(results)} results:")
        print(json.dumps(results, indent=2))
    else:
        print(f"Error: {response.text}")
except Exception as e:
    print(f"Exception: {e}")
