from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import os
import io
import pdfplumber
from dotenv import load_dotenv
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from openai import OpenAI

# Load environment variables
load_dotenv()
OPENROUTER_API_KEY = os.getenv("OPENROUTER_API_KEY")
CHROMA_DIR = os.getenv("CHROMA_DB_DIR", "./chroma_db")
EMBED_MODEL = "sentence-transformers/all-MiniLM-L6-v2"

# Initialize FastAPI
app = FastAPI(title="PDF Chat API")

# CORS middleware for React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Initialize OpenRouter client
client = OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=OPENROUTER_API_KEY
)

# Pydantic models
class QueryRequest(BaseModel):
    query: str

class UploadResponse(BaseModel):
    status: str
    chunks_count: int
    message: str

class ChatResponse(BaseModel):
    answer: str
    sources: list

# Helper functions
def extract_text(file_bytes):
    text = ""
    try:
        with pdfplumber.open(io.BytesIO(file_bytes)) as pdf:
            for page in pdf.pages:
                page_text = page.extract_text()
                if page_text:
                    text += page_text + "\n"
    except Exception as e:
        raise HTTPException(status_code=400, detail=f"Error extracting PDF: {str(e)}")
    return text

def chunk_text(text):
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    return splitter.split_text(text)

def store_in_chroma(chunks):
    embeddings = HuggingFaceEmbeddings(model_name=EMBED_MODEL)
    vectordb = Chroma.from_texts(chunks, embedding=embeddings, persist_directory=CHROMA_DIR)
    vectordb.persist()
    return vectordb

def load_chroma():
    embeddings = HuggingFaceEmbeddings(model_name=EMBED_MODEL)
    return Chroma(persist_directory=CHROMA_DIR, embedding_function=embeddings)

# API Routes
@app.get("/health")
async def health():
    return {"status": "ok", "message": "API is running"}

@app.post("/upload", response_model=UploadResponse)
async def upload_pdf(file: UploadFile = File(...)):
    if file.content_type != "application/pdf":
        raise HTTPException(status_code=400, detail="Only PDF files are allowed")
    
    file_bytes = await file.read()
    text = extract_text(file_bytes)
    
    if not text.strip():
        raise HTTPException(status_code=400, detail="Could not extract text from PDF")
    
    chunks = chunk_text(text)
    store_in_chroma(chunks)
    
    return UploadResponse(
        status="success",
        chunks_count=len(chunks),
        message=f"Successfully stored {len(chunks)} chunks in ChromaDB"
    )

@app.post("/query", response_model=ChatResponse)
async def query_documents(request: QueryRequest):
    if not os.path.exists(CHROMA_DIR) or not os.listdir(CHROMA_DIR):
        raise HTTPException(status_code=400, detail="No embedded PDFs found. Please upload a PDF first.")
    
    try:
        vectordb = load_chroma()
        retriever = vectordb.as_retriever()
        docs = retriever.invoke(request.query)
        
        context = "\n".join([doc.page_content for doc in docs])
        prompt = f"""Answer the question based on the following context:

Context:
{context}

Question: {request.query}

Answer:"""
        
        response = client.chat.completions.create(
            model="openai/gpt-3.5-turbo",
            messages=[
                {"role": "user", "content": prompt}
            ],
            extra_body={"reasoning": {"enabled": False}}
        )
        
        answer_text = response.choices[0].message.content
        sources = [{"content": doc.page_content[:300], "metadata": doc.metadata} for doc in docs]
        
        return ChatResponse(answer=answer_text, sources=sources)
    
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Error processing query: {str(e)}")

@app.get("/status")
async def check_status():
    has_data = os.path.exists(CHROMA_DIR) and bool(os.listdir(CHROMA_DIR))
    return {"has_embedded_pdfs": has_data}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
