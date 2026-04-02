from fastapi import APIRouter, Depends, HTTPException
from qdrant_client.models import PointStruct
from sqlalchemy.orm import Session
from uuid import uuid4

from app.db.deps import get_db
from app.models.document import Document
from app.rag.utils import clean_text, extractive_answer, clean_answer
from app.utils.dependencies import get_current_user

from app.rag.qdrant_client import client, COLLECTION_NAME
from app.rag.embeddings import get_embedding
from app.rag.pdf_loader import extract_text
from app.rag.chunker import chunk_text
from app.rag.reranker import rerank
from app.rag.utils import extractive_answer


router = APIRouter(prefix="/rag", tags=["RAG"])

@router.post("/init")
def init_collection():
    client.recreate_collection(
        collection_name=COLLECTION_NAME,
        vectors_config={"size": 384, "distance": "Cosine"},
    )
    return {"message": "Collection created"}


@router.post("/index/{doc_id}")
def index_document(
    doc_id: int,
    db: Session = Depends(get_db),
    current_user=Depends(get_current_user)
):
    doc = db.query(Document).filter(Document.id == doc_id).first()

    if not doc:
        raise HTTPException(status_code=404, detail="Document not found")

    # Extract
    text = extract_text(doc.file_path)

    # Chunk
    chunks = chunk_text(text)

    # Store Qdrant
    points = []
    for chunk in chunks:
        vector = get_embedding(chunk)

        points.append(
            PointStruct(
                id=str(uuid4()),
                vector=vector,
                payload={
                    "document_id": doc_id,
                    "text": chunk
                }
            )
        )

    client.upsert(
        collection_name=COLLECTION_NAME,
        points=points
    )

    return {"message": f"Indexed {len(points)} chunks"}
    
@router.post("/search")
def search(query: dict):
    query_text = query.get("query")

    if not query_text:
        raise HTTPException(status_code=400, detail="Query is required")

    query_vector = get_embedding(query_text)

    # RETRIEVE
    results = client.query_points(
        collection_name=COLLECTION_NAME,
        query=query_vector,
        limit=30
    ).points

    # NORMALIZE RESULTS
    docs = []

    for r in results:
        try:
            if isinstance(r, tuple):
                point, score = r
                docs.append({
                    "score": score,
                    "text": point.payload.get("text"),
                    "document_id": point.payload.get("document_id")
                })

            elif hasattr(r, "payload"):
                docs.append({
                    "score": getattr(r, "score", None),
                    "text": r.payload.get("text"),
                    "document_id": r.payload.get("document_id")
                })

        except:
            continue

    # RERANK
    reranked = rerank(query_text, docs)

    filtered = [d for d in reranked if d["rerank_score"] > 2.0]

    if not filtered:
        filtered = reranked[:3]

    # TOP K
    final_results = filtered[:5]


    # MERGE CHUNKS
    def merge_chunks(results):
        texts = [clean_text(r["text"]) for r in results]
        return " ".join(texts)


    merged_text = merge_chunks(final_results)


    answer = extractive_answer(query_text, merged_text)

    answer = clean_answer(answer)

    return {
        "answer": answer,
        "sources": final_results
    }