from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
import os
from typing import List, Optional

app = FastAPI(title="NGO Student Data Chatbot")

class ChatRequest(BaseModel):
    query: str

class ChatResponse(BaseModel):
    answer: str
    sources: Optional[List[str]] = None

@app.get("/")
def read_root():
    return {"message": "Welcome to the NGO Student Data Chatbot API"}

from rag_pipeline import query_rag

@app.post("/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    try:
        result = query_rag(request.query)
        
        answer = result.get("result", "I couldn't find an answer.")
        source_docs = result.get("source_documents", [])
        sources = [doc.metadata.get("source", "Unknown") for doc in source_docs]
        
        return ChatResponse(
            answer=answer,
            sources=list(set(sources)) # Unique sources
        )
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
