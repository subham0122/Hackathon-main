import requests
import json
import uuid
import time

BASE_URL = "http://localhost:8005"

def print_section(title):
    print("\n" + "="*70)
    print(f"  {title}")
    print("="*70)

def test_filtering():
    """Test Metadata Filtering"""
    
    print("\n" + "🚀"*35)
    print("  VECTOR SERVICE - FILTERING VERIFICATION")
    print("🚀"*35)
    
    # 1. Setup Data
    print_section("1. Setting up Test Data")
    
    id_dessert = str(uuid.uuid4())
    id_main = str(uuid.uuid4())
    
    payload = {
        "points": [
            {
                "id": id_dessert,
                "vector": [0.1] * 384,
                "payload": {"category": "dessert", "type": "pie", "name": "Apple Pie"}
            },
            {
                "id": id_main,
                "vector": [0.1] * 384,  # Same vector to ensure similarity isn't the differentiator
                "payload": {"category": "main_course", "type": "pie", "name": "Shepherd's Pie"}
            }
        ]
    }
    
    try:
        response = requests.post(f"{BASE_URL}/vectors", json=payload)
        if response.status_code == 200:
            print("✅ Test data upserted successfully")
        else:
            print(f"❌ Failed to upsert data: {response.text}")
            return False
            
        # Wait a moment for indexing
        time.sleep(1)
        
    except Exception as e:
        print(f"❌ Error during setup: {e}")
        return False

    # 2. Test Filter: Category = dessert
    print_section("2. Testing Filter: {'category': 'dessert'}")
    try:
        search_payload = {
            "vector": [0.1] * 384,
            "top_k": 5,
            "filter": {"category": "dessert"}
        }
        
        response = requests.post(f"{BASE_URL}/search/vector", json=search_payload)
        results = response.json()
        
        print(f"Found {len(results)} results")
        
        # Verify only dessert is returned
        dessert_found = any(r['payload'].get('name') == "Apple Pie" for r in results)
        main_found = any(r['payload'].get('name') == "Shepherd's Pie" for r in results)
        
        if dessert_found and not main_found:
            print("✅ SUCCESS: Only 'Apple Pie' returned")
        else:
            print("❌ FAILED: Filtering incorrect")
            print(json.dumps(results, indent=2))
            return False
            
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

    # 3. Test Filter: Type = pie (Should return both)
    print_section("3. Testing Filter: {'type': 'pie'}")
    try:
        search_payload = {
            "vector": [0.1] * 384,
            "top_k": 5,
            "filter": {"type": "pie"}
        }
        
        response = requests.post(f"{BASE_URL}/search/vector", json=search_payload)
        results = response.json()
        
        print(f"Found {len(results)} results")
        
        # Verify both are returned
        dessert_found = any(r['payload'].get('name') == "Apple Pie" for r in results)
        main_found = any(r['payload'].get('name') == "Shepherd's Pie" for r in results)
        
        if dessert_found and main_found:
            print("✅ SUCCESS: Both pies returned")
        else:
            print("❌ FAILED: Should have returned both")
            print(json.dumps(results, indent=2))
            return False
            
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

    # 4. Test Filter: Non-existent category
    print_section("4. Testing Filter: {'category': 'space_food'}")
    try:
        search_payload = {
            "vector": [0.1] * 384,
            "top_k": 5,
            "filter": {"category": "space_food"}
        }
        
        response = requests.post(f"{BASE_URL}/search/vector", json=search_payload)
        results = response.json()
        
        print(f"Found {len(results)} results")
        
        if len(results) == 0:
            print("✅ SUCCESS: No results returned")
        else:
            print("❌ FAILED: Should return nothing")
            print(json.dumps(results, indent=2))
            return False
            
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

    # Cleanup
    print_section("Cleanup")
    requests.delete(f"{BASE_URL}/vectors/{id_dessert}")
    requests.delete(f"{BASE_URL}/vectors/{id_main}")
    print("✅ Test data deleted")
    
    print("\n" + "="*70)
    print("🎉 ALL FILTERING TESTS PASSED!")
    print("="*70 + "\n")
    return True

if __name__ == "__main__":
    test_filtering()
