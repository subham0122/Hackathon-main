import requests
import json
import uuid

# Configuration
BASE_URL = "http://127.0.0.1:8005"

print("=" * 60)
print("Vector Service - Quick Test")
print("=" * 60)

# Test 1: Health Check
print("\n1. Testing Health Endpoint...")
try:
    response = requests.get(f"{BASE_URL}/health")
    print(f"   Status: {response.status_code}")
    print(f"   Response: {response.json()}")
except Exception as e:
    print(f"   Error: {e}")

# Test 2: Upsert Vectors
print("\n2. Testing Upsert Vectors...")
try:
    # Generate UUIDs for IDs
    id1 = str(uuid.uuid4())
    id2 = str(uuid.uuid4())
    
    payload = {
        "points": [
            {
                "id": id1,
                "vector": [0.1] * 384,  # 384 dimensions to match collection
                "payload": {"source": "test.pdf", "page": 1}
            },
            {
                "id": id2,
                "vector": [0.9] * 384,  # 384 dimensions to match collection
                "payload": {"source": "test2.pdf", "page": 2}
            }
        ]
    }
    response = requests.post(f"{BASE_URL}/vectors", json=payload)
    print(f"   Status: {response.status_code}")
    print(f"   Response: {response.json()}")
except Exception as e:
    print(f"   Error: {e}")

# Test 3: Search Vectors
print("\n3. Testing Vector Search...")
try:
    search_payload = {
        "vector": [0.1] * 384,  # 384 dimensions to match collection
        "top_k": 2
    }
    response = requests.post(f"{BASE_URL}/search/vector", json=search_payload)
    print(f"   Status: {response.status_code}")
    print(f"   Results:")
    for result in response.json():
        print(f"      - ID: {result['id']}, Score: {result['score']:.4f}")
except Exception as e:
    print(f"   Error: {e}")

# Test 4: Delete Vector
print("\n4. Testing Delete Vector...")
try:
    response = requests.delete(f"{BASE_URL}/vectors/{id1}")
    print(f"   Status: {response.status_code}")
    print(f"   Response: {response.json()}")
except Exception as e:
    print(f"   Error: {e}")

print("\n" + "=" * 60)
print("[OK] All tests completed!")
print("=" * 60)
