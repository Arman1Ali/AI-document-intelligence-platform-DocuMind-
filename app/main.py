from fastapi import FastAPI



app = FastAPI(
    title="DocuMind",
    description="AI Document Intelligence Platform",
    version="1.0.0"
)


@app.get("/")
def home():
    return {"message": "Welcome to DocuMind"}


@app.get("/health")
def health_check():
    return {"status": "ok"}

