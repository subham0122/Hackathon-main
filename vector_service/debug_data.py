import requests
import json

BASE_URL = "http://localhost:6333"
COLLECTION_NAME = "knowledge_base"

print(f"Checking collection: {COLLECTION_NAME}")

# 1. Get Collection Info
try:
    resp = requests.get(f"{BASE_URL}/collections/{COLLECTION_NAME}")
    print("\nCollection Info:")
    print(json.dumps(resp.json(), indent=2))
except Exception as e:
    print(f"Error getting info: {e}")

# 2. Scroll Points (List data)
try:
    resp = requests.post(f"{BASE_URL}/collections/{COLLECTION_NAME}/points/scroll", json={"limit": 10, "with_payload": True, "with_vector": False})
    print("\nPoints in Collection:")
    print(json.dumps(resp.json(), indent=2))
except Exception as e:
    print(f"Error scrolling points: {e}")
