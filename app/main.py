from fastapi import FastAPI, Depends
from app.database.connection import get_db
from sqlalchemy import text
from sqlalchemy.orm import Session
from app.api.routes.auth import router as auth_router
from app.api.routes.documents import router as document_router 


app = FastAPI(
    title="DocuMind",
    description="AI Document Intelligence Platform",
    version="1.0.0"
)


app.include_router(auth_router)
app.include_router(document_router)


@app.get("/")
def home():
    return {"message": "Welcome to DocuMind"}


@app.get("/health")
def health_check():
    return {"status": "ok"}

@app.get("/db_health")
def db_health( db: Session = Depends(get_db)):
    db.execute(text("SELECT 1"))

    return {"Message": "Database Connected Succesfully"}

