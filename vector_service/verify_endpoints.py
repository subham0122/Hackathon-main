import requests
import json
import uuid

BASE_URL = "http://localhost:8005"

def print_section(title):
    print("\n" + "="*70)
    print(f"  {title}")
    print("="*70)

def test_all_endpoints():
    """Comprehensive test of all 4 Vector Service endpoints"""
    
    print("\n" + "🚀"*35)
    print("  VECTOR SERVICE - COMPREHENSIVE ENDPOINT VERIFICATION")
    print("🚀"*35)
    print(f"\n📍 Base URL: {BASE_URL}")
    print(f"📍 Qdrant: localhost:6333")
    print(f"📍 Collection: knowledge_base (384-dim vectors)")
    
    results = {}
    
    # Test 1: Health Check
    print_section("TEST 1: Health Check - GET /health")
    try:
        response = requests.get(f"{BASE_URL}/health")
        print(f"✅ Status Code: {response.status_code}")
        print(f"📄 Response: {json.dumps(response.json(), indent=2)}")
        results["Health Check"] = response.status_code == 200
    except Exception as e:
        print(f"❌ Error: {e}")
        results["Health Check"] = False
    
    # Test 2: Upsert Vectors
    print_section("TEST 2: Upsert Vectors - POST /vectors")
    id1 = str(uuid.uuid4())
    id2 = str(uuid.uuid4())
    print(f"📝 Generated UUIDs:")
    print(f"   - Point 1: {id1}")
    print(f"   - Point 2: {id2}")
    
    try:
        payload = {
            "points": [
                {
                    "id": id1,
                    "vector": [0.1] * 384,
                    "payload": {"source": "verification_test.pdf", "page": 1, "type": "test"}
                },
                {
                    "id": id2,
                    "vector": [0.9] * 384,
                    "payload": {"source": "verification_test.pdf", "page": 2, "type": "test"}
                }
            ]
        }
        response = requests.post(f"{BASE_URL}/vectors", json=payload)
        print(f"✅ Status Code: {response.status_code}")
        print(f"📄 Response: {json.dumps(response.json(), indent=2)}")
        results["Upsert Vectors"] = response.status_code == 200
    except Exception as e:
        print(f"❌ Error: {e}")
        results["Upsert Vectors"] = False
    
    # Test 3: Search Vectors
    print_section("TEST 3: Search Vectors - POST /search/vector")
    try:
        search_payload = {
            "vector": [0.1] * 384,
            "top_k": 3,
            "threshold": 0.0
        }
        response = requests.post(f"{BASE_URL}/search/vector", json=search_payload)
        print(f"✅ Status Code: {response.status_code}")
        print(f"📄 Found {len(response.json())} results:")
        for i, result in enumerate(response.json()[:3], 1):
            print(f"   {i}. ID: {result['id'][:8]}... | Score: {result['score']:.4f}")
            if result.get('payload'):
                print(f"      Payload: {json.dumps(result['payload'], indent=6)}")
        results["Search Vectors"] = response.status_code == 200
    except Exception as e:
        print(f"❌ Error: {e}")
        results["Search Vectors"] = False
    
    # Test 4: Delete Vector
    print_section("TEST 4: Delete Vector - DELETE /vectors/{id}")
    print(f"🗑️  Deleting point: {id1}")
    try:
        response = requests.delete(f"{BASE_URL}/vectors/{id1}")
        print(f"✅ Status Code: {response.status_code}")
        print(f"📄 Response: {json.dumps(response.json(), indent=2)}")
        results["Delete Vector"] = response.status_code == 200
    except Exception as e:
        print(f"❌ Error: {e}")
        results["Delete Vector"] = False
    
    # Summary
    print("\n" + "="*70)
    print("  📊 TEST SUMMARY")
    print("="*70)
    
    for test_name, passed in results.items():
        status = "✅ PASSED" if passed else "❌ FAILED"
        print(f"{status} - {test_name}")
    
    all_passed = all(results.values())
    print("\n" + "="*70)
    if all_passed:
        print("  🎉 ALL 4 ENDPOINTS VERIFIED SUCCESSFULLY!")
        print("  ✅ Vector Service is fully operational")
    else:
        print("  ⚠️  SOME TESTS FAILED - Please review errors above")
    print("="*70 + "\n")
    
    return all_passed

if __name__ == "__main__":
    test_all_endpoints()
