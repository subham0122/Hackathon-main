# 🚀 Vector Service - Public Access via ngrok

## ✅ Setup Complete!

Your Vector Service is now publicly accessible via ngrok!

---

## 📡 Access URLs

### Public URL (ngrok)
```
https://unechoed-hemipodan-colleen.ngrok-free.dev
```

### Local URL
```
http://localhost:8005
```

### ngrok Web Interface (Request Inspector)
```
http://127.0.0.1:4040
```

---

## 🔌 All 4 Endpoints

### 1. Health Check
**GET** `/health`

**Public URL:**
```bash
curl -H "ngrok-skip-browser-warning: true" \
  https://unechoed-hemipodan-colleen.ngrok-free.dev/health
```

**Response:**
```json
{
  "status": "healthy",
  "service": "Vector Service"
}
```

---

### 2. Upsert Vectors
**POST** `/vectors`

**Public URL:**
```bash
curl -X POST https://unechoed-hemipodan-colleen.ngrok-free.dev/vectors \
  -H "Content-Type: application/json" \
  -H "ngrok-skip-browser-warning: true" \
  -d '{
    "points": [
      {
        "id": "550e8400-e29b-41d4-a716-446655440000",
        "vector": [0.1, 0.2, ...],
        "payload": {
          "text": "Sample document",
          "source": "test.pdf"
        }
      }
    ]
  }'
```

**Important:** Point IDs must be UUIDs or unsigned integers!

---

### 3. Search Vectors
**POST** `/search/vector`

**Public URL:**
```bash
curl -X POST https://unechoed-hemipodan-colleen.ngrok-free.dev/search/vector \
  -H "Content-Type: application/json" \
  -H "ngrok-skip-browser-warning: true" \
  -d '{
    "vector": [0.1, 0.2, ...],
    "top_k": 5,
    "threshold": 0.0
  }'
```

---

### 4. Delete Vector
**DELETE** `/vectors/{point_id}`

**Public URL:**
```bash
curl -X DELETE https://unechoed-hemipodan-colleen.ngrok-free.dev/vectors/550e8400-e29b-41d4-a716-446655440000 \
  -H "ngrok-skip-browser-warning: true"
```

---

## 📊 Current Services Status

| Service | Status | Port | Access |
|---------|--------|------|--------|
| Qdrant Database | 🟢 Running | 6333 | localhost only |
| Vector Service | 🟢 Running | 8005 | localhost + ngrok |
| ngrok Tunnel | 🟢 Running | 4040 (web UI) | Public access enabled |

---

## 🧪 Testing with Postman

### Setup Steps:

1. **Base URL:** `https://unechoed-hemipodan-colleen.ngrok-free.dev`

2. **Required Header (for all requests):**
   ```
   ngrok-skip-browser-warning: true
   ```

3. **Import Collection:** Use [Vector_Service.postman_collection.json](file:///d:/Downloads/Hackathon-main/Hackathon-main/vector_service/Vector_Service.postman_collection.json)

### Sample Test Request (Postman):

**Endpoint:** POST `/vectors`

**Headers:**
- `Content-Type: application/json`
- `ngrok-skip-browser-warning: true`

**Body (JSON):**
```json
{
  "points": [
    {
      "id": "f47ac10b-58cc-4372-a567-0e02b2c3d479",
      "vector": [0.1, 0.2, 0.3, ..., 0.384],
      "payload": {
        "text": "Machine learning is a subset of AI",
        "source": "ml_basics.pdf",
        "page": 1
      }
    }
  ]
}
```

---

## 🔑 Important Notes

> [!IMPORTANT]
> **ngrok Header Required**: All requests to the ngrok URL must include the header `ngrok-skip-browser-warning: true` to bypass the ngrok browser warning page.

> [!WARNING]
> **UUID Format**: Point IDs must be valid UUIDs (e.g., `550e8400-e29b-41d4-a716-446655440000`) or unsigned integers. String IDs like "test-001" will be rejected.

> [!TIP]
> **Monitor Requests**: Visit http://127.0.0.1:4040 to see real-time request logs and inspect all traffic going through ngrok.

---

## 🌐 Sharing with Others

Share this URL with your team:
```
https://unechoed-hemipodan-colleen.ngrok-free.dev
```

They can access all 4 endpoints from anywhere! Just remind them to include the `ngrok-skip-browser-warning: true` header.

---

## 🛑 Stopping Services

To stop ngrok:
- Press `Ctrl+C` in the terminal running ngrok

To stop Vector Service:
- Press `Ctrl+C` in the terminal running uvicorn

To stop Qdrant:
```bash
docker stop qdrant_db
```

---

## ✅ Verification Results

All endpoints tested and verified:
- ✅ Health Check - Working
- ✅ Upsert Vectors - Working (with UUID IDs)
- ✅ Search Vectors - Working
- ✅ Delete Vector - Working

**Public access confirmed via ngrok!** 🎉
