import requests
import json

BASE_URL = "http://localhost:8005"
OUTPUT_FILE = "endpoint_test_results.txt"

def log_and_print(message):
    """Print and log to file"""
    print(message)
    with open(OUTPUT_FILE, 'a', encoding='utf-8') as f:
        f.write(message + '\n')

def test_health():
    """Test 1: Health Check"""
    log_and_print("\n" + "="*60)
    log_and_print("TEST 1: Health Check")
    log_and_print("="*60)
    
    try:
        response = requests.get(f"{BASE_URL}/health")
        log_and_print(f"Status Code: {response.status_code}")
        log_and_print(f"Response: {json.dumps(response.json(), indent=2)}")
        return response.status_code == 200
    except Exception as e:
        log_and_print(f"ERROR: {str(e)}")
        return False

def test_upsert():
    """Test 2: Upsert Vectors"""
    log_and_print("\n" + "="*60)
    log_and_print("TEST 2: Upsert Vectors")
    log_and_print("="*60)
    
    try:
        # Create sample 384-dimensional vectors
        sample_vector = [0.1] * 384
        
        payload = {
            "points": [
                {
                    "id": "test-001",
                    "vector": sample_vector,
                    "payload": {
                        "text": "This is a test document about machine learning",
                        "source": "test",
                        "chunk_index": 0
                    }
                },
                {
                    "id": "test-002",
                    "vector": [0.2] * 384,
                    "payload": {
                        "text": "Another test document about artificial intelligence",
                        "source": "test",
                        "chunk_index": 1
                    }
                }
            ]
        }
        
        response = requests.post(f"{BASE_URL}/vectors", json=payload)
        log_and_print(f"Status Code: {response.status_code}")
        log_and_print(f"Response: {json.dumps(response.json(), indent=2)}")
        return response.status_code == 200
    except Exception as e:
        log_and_print(f"ERROR: {str(e)}")
        return False

def test_search():
    """Test 3: Search Vectors"""
    log_and_print("\n" + "="*60)
    log_and_print("TEST 3: Search Vectors")
    log_and_print("="*60)
    
    try:
        # Search with a similar vector
        payload = {
            "vector": [0.1] * 384,
            "top_k": 5,
            "threshold": 0.0
        }
        
        response = requests.post(f"{BASE_URL}/search/vector", json=payload)
        log_and_print(f"Status Code: {response.status_code}")
        log_and_print(f"Response: {json.dumps(response.json(), indent=2)}")
        return response.status_code == 200
    except Exception as e:
        log_and_print(f"ERROR: {str(e)}")
        return False

def test_delete():
    """Test 4: Delete Vector"""
    log_and_print("\n" + "="*60)
    log_and_print("TEST 4: Delete Vector")
    log_and_print("="*60)
    
    try:
        response = requests.delete(f"{BASE_URL}/vectors/test-002")
        log_and_print(f"Status Code: {response.status_code}")
        log_and_print(f"Response: {json.dumps(response.json(), indent=2)}")
        return response.status_code == 200
    except Exception as e:
        log_and_print(f"ERROR: {str(e)}")
        return False

def main():
    # Clear previous results
    with open(OUTPUT_FILE, 'w', encoding='utf-8') as f:
        f.write("")
    
    log_and_print("\n" + "🚀 " + "="*56)
    log_and_print("🚀  VECTOR SERVICE - ENDPOINT TESTING")
    log_and_print("🚀 " + "="*56)
    log_and_print(f"📍 Base URL: {BASE_URL}")
    
    results = {
        "Health Check": test_health(),
        "Upsert Vectors": test_upsert(),
        "Search Vectors": test_search(),
        "Delete Vector": test_delete()
    }
    
    log_and_print("\n" + "="*60)
    log_and_print("📊 TEST SUMMARY")
    log_and_print("="*60)
    
    for test_name, passed in results.items():
        status = "✅ PASSED" if passed else "❌ FAILED"
        log_and_print(f"{status} - {test_name}")
    
    all_passed = all(results.values())
    log_and_print("\n" + "="*60)
    if all_passed:
        log_and_print("🎉 ALL TESTS PASSED!")
    else:
        log_and_print("⚠️  SOME TESTS FAILED")
    log_and_print("="*60 + "\n")
    
    print(f"\n📄 Full results saved to: {OUTPUT_FILE}")

if __name__ == "__main__":
    main()
