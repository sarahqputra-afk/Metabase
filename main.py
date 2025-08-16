from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from src.rag_pipeline import create_rag_chain
from config import config

app = FastAPI(
    title="RAG AI System for Hotel Performance Data",
    description="A RAG AI system that answers questions about hotel performance data from a knowledge base.",
    version="1.0.0",
)

# Load the RAG chain on startup
try:
    rag_chain = create_rag_chain()
except Exception as e:
    rag_chain = None
    print(f"Error loading RAG chain: {e}")


class AskRequest(BaseModel):
    question: str


class AskResponse(BaseModel):
    answer: str
    source_documents: list


@app.on_event("startup")
async def startup_event():
    global rag_chain
    if rag_chain is None:
        print("RAG chain not loaded. The /ask endpoint will not be available.")


@app.get("/", tags=["Health Check"])
def read_root():
    return {"status": "ok"}


@app.post("/ask", response_model=AskResponse, tags=["Question Answering"])
def ask(request: AskRequest):
    if rag_chain is None:
        raise HTTPException(
            status_code=503,
            detail="RAG chain is not available. Please check the server logs."
        )

    try:
        result = rag_chain({"query": request.question})
        return {
            "answer": result["result"],
            "source_documents": [doc.dict() for doc in result["source_documents"]]
        }
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host=config.API_HOST, port=config.API_PORT)
