from sqlalchemy.orm import Session
from app.models import Document


def create_document_repo(
    db: Session, user_id: int, filename: str, file_path: str, file_size: int
) -> Document:
    document = Document(
        user_id=user_id,
        filename=filename,
        file_path=file_path,
        file_size=file_size,
    )
    db.add(document)
    db.commit()
    db.refresh(document)

    return document

def get_user_documents_repo( db:Session, user_id: int) -> list[Document]:
    documents= db.query(Document).filter( Document.user_id == user_id).order_by(Document.created_at.desc()).all()
    return documents



