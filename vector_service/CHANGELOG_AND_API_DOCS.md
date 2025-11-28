# Vector Service - Changelog & API Reference

## 📝 Changelog: Metadata Filtering Implementation

**Date**: 2025-11-28
**Feature**: Added Metadata Filtering to `POST /search/vector`

### 1. `app/main.py` Changes
- **Updated `SearchRequest` Model**:
  - Added optional `filter` field: `filter: Optional[Dict[str, Any]] = None`
- **Updated `search_vectors` Endpoint**:
  - Passed the `filter` dictionary from the request to the Qdrant wrapper.

### 2. `app/qdrant.py` Changes
- **Imports**:
  - Added `Filter`, `FieldCondition`, `MatchValue` from `qdrant_client.http.models`.
- **Updated `search_vectors` Method**:
  - Added `filter_criteria` argument.
  - Implemented logic to convert the dictionary filter into a Qdrant `Filter` object using `FieldCondition` and `MatchValue`.
  - Passed `query_filter` to the `self.client.search()` call.

---

## 📚 API Reference

### 1. Health Check
**Endpoint**: `GET /health`
**Description**: Checks if the service is running.

- **Input**: None
- **Output**:
  ```json
  {
    "status": "healthy",
    "service": "Vector Service"
  }
  ```

---

### 2. Upsert Vectors
**Endpoint**: `POST /vectors`
**Description**: Stores or updates vectors in the database.

- **Input**:
  ```json
  {
    "points": [
      {
        "id": "550e8400-e29b-41d4-a716-446655440000",  // UUID or Unsigned Int
        "vector": [0.1, 0.2, ...],                    // 384 floats
        "payload": {                                  // Optional Metadata
          "category": "dessert",
          "type": "pie"
        }
      }
    ]
  }
  ```
- **Output**:
  ```json
  {
    "status": "success",
    "count": 1
  }
  ```

---

### 3. Search Vectors (Updated)
**Endpoint**: `POST /search/vector`
**Description**: Finds similar vectors, optionally filtered by metadata.

- **Input**:
  ```json
  {
    "vector": [0.1, 0.2, ...],        // Query vector (384 floats)
    "top_k": 5,                       // Optional: Number of results (default: 10)
    "threshold": 0.0,                 // Optional: Min similarity score (default: 0.0)
    "filter": {                       // Optional: Exact match filters
      "category": "dessert",
      "type": "pie"
    }
  }
  ```
- **Output**:
  ```json
  [
    {
      "id": "550e8400-e29b-41d4-a716-446655440000",
      "score": 0.98,
      "payload": {
        "category": "dessert",
        "type": "pie"
      }
    }
  ]
  ```

---

### 4. Delete Vector
**Endpoint**: `DELETE /vectors/{point_id}`
**Description**: Deletes a specific vector by ID.

- **Input**: Path parameter `point_id` (UUID or Unsigned Int)
- **Output**:
  ```json
  {
    "status": "success",
    "deleted_id": "550e8400-e29b-41d4-a716-446655440000"
  }
  ```
