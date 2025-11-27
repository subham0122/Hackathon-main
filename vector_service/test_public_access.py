import requests
import json

# Your public ngrok URL
PUBLIC_URL = "https://unechoed-hemipodan-colleen.ngrok-free.dev"
HEADERS = {"ngrok-skip-browser-warning": "true"}

print("="*70)
print("🌐 TESTING PUBLIC VECTOR SERVICE VIA NGROK")
print("="*70)
print(f"\n📡 Public URL: {PUBLIC_URL}")
print(f"🔑 Required Header: ngrok-skip-browser-warning: true\n")

# Test Health Endpoint
print("-"*70)
print("Testing: GET /health")
print("-"*70)

try:
    response = requests.get(f"{PUBLIC_URL}/health", headers=HEADERS)
    print(f"✅ Status Code: {response.status_code}")
    print(f"📄 Response: {json.dumps(response.json(), indent=2)}")
    
    if response.status_code == 200:
        print("\n🎉 SUCCESS! Your Vector Service is publicly accessible!")
        print(f"\n📋 Share this URL with others:")
        print(f"   {PUBLIC_URL}")
        print(f"\n⚠️  Remind them to include the header:")
        print(f"   ngrok-skip-browser-warning: true")
    else:
        print("\n⚠️  Unexpected status code")
        
except Exception as e:
    print(f"❌ Error: {e}")

print("\n" + "="*70)
print("✅ Public endpoint verification complete!")
print("="*70)
