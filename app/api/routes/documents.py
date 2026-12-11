from fastapi import APIRouter, Depends, status, UploadFile, File
from sqlalchemy.orm import Session
from app.database.connection import get_db
from app.models import User
from app.api.deps import get_current_user
from app.schemas.document import DocumentResponse
from app.services import document_service


router = APIRouter(prefix="/documents", tags=["documents"])

@router.post("/upload", response_model=DocumentResponse, status_code=status.HTTP_201_CREATED)
async def upload_document(file: UploadFile= File(...), db: Session= Depends(get_db), current_user: User = Depends(get_current_user)  ):
    return await document_service.create_document_service(file, current_user.id, db)

@router.get("", response_model= list[DocumentResponse])
def get_user_documents_api( db: Session= Depends(get_db), current_user: User = Depends(get_current_user)  ):
     return document_service.get_user_documents_service(db, current_user.id )
    
    
