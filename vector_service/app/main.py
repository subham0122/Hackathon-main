from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Dict, Any, Optional
import os
from app.qdrant import QdrantWrapper

# Initialize App
app = FastAPI(title="Vector Service (Person C)", version="1.0.0")

# Configuration
QDRANT_HOST = os.getenv("QDRANT_HOST", "qdrant")
QDRANT_PORT = int(os.getenv("QDRANT_PORT", 6333))

# Initialize Qdrant Wrapper
qdrant = QdrantWrapper(host=QDRANT_HOST, port=QDRANT_PORT)

# --- Pydantic Models ---

class VectorPoint(BaseModel):
    id: str
    vector: List[float]
    payload: Optional[Dict[str, Any]] = {}

class UpsertRequest(BaseModel):
    points: List[VectorPoint]

class SearchRequest(BaseModel):
    vector: List[float]
    top_k: int = 10
    threshold: float = 0.0
    filter: Optional[Dict[str, Any]] = None

class SearchResponseItem(BaseModel):
    id: str
    score: float
    payload: Optional[Dict[str, Any]] = None

# --- Events ---

@app.on_event("startup")
async def startup_event():
    """Initialize the database connection on startup."""
    try:
        qdrant.create_collection_if_not_exists()
    except Exception as e:
        print(f"Warning: Could not connect to Qdrant at startup: {e}")

# --- Endpoints ---

@app.get("/health")
async def health_check():
    return {"status": "healthy", "service": "Vector Service"}

@app.post("/vectors")
async def upsert_vectors(request: UpsertRequest):
    """Store or update vectors."""
    # Convert Pydantic models to dicts
    points_data = [p.model_dump() for p in request.points]
    
    # Call wrapper
    result = qdrant.upsert_vectors(points_data)
    
    # Check result (True = success, String = error message)
    if result is not True:
        # It returned an error string
        raise HTTPException(status_code=500, detail=f"Failed to upsert vectors: {result}")
    
    return {"status": "success", "count": len(request.points)}

@app.post("/search/vector", response_model=List[SearchResponseItem])
async def search_vectors(request: SearchRequest):
    """Find similar vectors."""
    results = qdrant.search_vectors(
        vector=request.vector,
        top_k=request.top_k,
        threshold=request.threshold,
        filter_criteria=request.filter
    )
    return results

@app.delete("/vectors/{point_id}")
async def delete_vector(point_id: str):
    """Delete a specific vector."""
    success = qdrant.delete_vector(point_id)
    if not success:
        raise HTTPException(status_code=500, detail="Failed to delete vector")
    return {"status": "success", "deleted_id": point_id}
