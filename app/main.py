from fastapi import FastAPI

app = FastAPI(title="Financial Document RAG API")

@app.get("/")
def root():
    return {"message": "API is running 🚀"}