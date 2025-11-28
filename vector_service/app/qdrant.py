import os
from typing import List, Dict, Any, Optional
from qdrant_client import QdrantClient
from qdrant_client.http import models
from qdrant_client.http.models import Distance, VectorParams, PointStruct, Filter, FieldCondition, MatchValue

class QdrantWrapper:
    def __init__(self, host: str = "qdrant", port: int = 6333, collection_name: str = "knowledge_base"):
        self.client = QdrantClient(host=host, port=port)
        self.collection_name = collection_name
        self.vector_size = 384  # Fixed as per design for all-MiniLM-L6-v2

    def create_collection_if_not_exists(self):
        """Ensures the collection exists with the correct configuration."""
        collections = self.client.get_collections()
        exists = any(c.name == self.collection_name for c in collections.collections)

        if not exists:
            print(f"Creating collection '{self.collection_name}' with size {self.vector_size}...")
            self.client.create_collection(
                collection_name=self.collection_name,
                vectors_config=VectorParams(size=self.vector_size, distance=Distance.COSINE),
            )
        else:
            print(f"Collection '{self.collection_name}' already exists.")

    def upsert_vectors(self, points: List[Dict[str, Any]]) -> bool:
        """
        Upserts a batch of vectors.
        points format: [{"id": str, "vector": list, "payload": dict}]
        """
        try:
            points_structs = [
                PointStruct(
                    id=p["id"],
                    vector=p["vector"],
                    payload=p.get("payload", {})
                ) for p in points
            ]
            
            self.client.upsert(
                collection_name=self.collection_name,
                points=points_structs
            )
            return True
        except Exception as e:
            import traceback
            traceback.print_exc()
            print(f"Error upserting vectors: {e}")
            return str(e)

    def search_vectors(self, vector: List[float], top_k: int = 10, threshold: float = 0.0, filter_criteria: Optional[Dict[str, Any]] = None) -> List[Dict[str, Any]]:
        """
        Searches for similar vectors.
        Returns list of {"id": str, "score": float, "payload": dict}
        """
        try:
            query_filter = None
            if filter_criteria:
                conditions = [
                    FieldCondition(
                        key=key,
                        match=MatchValue(value=value)
                    ) for key, value in filter_criteria.items()
                ]
                query_filter = Filter(must=conditions)

            results = self.client.search(
                collection_name=self.collection_name,
                query_vector=vector,
                limit=top_k,
                score_threshold=threshold,
                query_filter=query_filter
            )
            
            return [
                {
                    "id": hit.id,
                    "score": hit.score,
                    "payload": hit.payload
                } for hit in results
            ]
        except Exception as e:
            print(f"Error searching vectors: {e}")
            return []

    def delete_vector(self, point_id: str) -> bool:
        """Deletes a single vector by ID."""
        try:
            self.client.delete(
                collection_name=self.collection_name,
                points_selector=models.PointIdsList(points=[point_id])
            )
            return True
        except Exception as e:
            print(f"Error deleting vector {point_id}: {e}")
            return False
