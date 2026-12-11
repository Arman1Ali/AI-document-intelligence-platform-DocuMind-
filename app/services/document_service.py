import uuid
from pathlib import Path
from sqlalchemy.orm import Session
from fastapi import UploadFile, HTTPException, status
from app.core.config import settings
from app.repositories import document_repo

async def create_document_service(file: UploadFile, user_id: int, db: Session):

    CHUNK_SIZE = 1024*1024

    orginal_name =Path(file.filename or "document.pdf").name
    
     # 1. Clean the filename--
    if not orginal_name.lower().endswith(".pdf"):
         raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Only .pdf files are allowed",
        )
     # 2. Check the real file type using the first bytes
    header = await file.read(5)
    if header != b"%PDF-":
         raise HTTPException(
              status_code=status.HTTP_400_BAD_REQUEST,
              detail="File is Not A Valid Pdf"
         )
    await file.seek(0)

    suffix= Path(orginal_name).suffix.lower()
     # 3. Build a safe storage path with our own random name
    
    upload_dir = Path(settings.upload_dir) / f"User_id_{user_id}"
    upload_dir.mkdir( parents=True, exist_ok=True)
    stored_path = upload_dir / f"{uuid.uuid4().hex}{suffix}"

    max_bytes = settings.max_upload_mb * 1024*1024
    size = 0 

    try:
         with open(stored_path, "wb") as out :
              while chunk := await file.read(CHUNK_SIZE):
                   size += len(chunk)
                   if size > max_bytes:
                        raise HTTPException(
                             status_code=status.HTTP_413_CONTENT_TOO_LARGE,
                             detail=f"File larger than {settings.max_upload_mb} MB"
                        )
                   out.write(chunk)
         # 5. Save the metadata through the CRUD layer
         return  document_repo.create_document_repo(db, 
         user_id, orginal_name, str(stored_path), size)

    except Exception:
         # Don't leave half-saved files behind
         stored_path.unlink(missing_ok=True)
         raise
         
def get_user_documents_service( db: Session, user_id: str ):
     return document_repo.get_user_documents_repo(db, user_id )
    


