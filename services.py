from sqlalchemy.orm import Session
from fastapi import Request, HTTPException, status

from models import Bookmodel
from schemas import create_response

def get_all_books_services(db: Session):
    books = db.query(Bookmodel).all()

    data = [
        {
            "id": book.id,
            "title": book.title,
            "author": book.author,
            "category": book.category,
            "quantity": book.points
        }
        for book in books
    ]

    return create_response(
        status.HTTP_200_OK,
        "Lấy danh sách thành công",
        data
    )


def get_book_by_id_services(db: Session, id: int):
    book = db.query(Bookmodel).filter(Bookmodel.id == id).first()

    if not book:
        raise HTTPException(
            status_code=404,
            detail="Không tìm thấy sách"
        )

    data = [
        {
            "id": book.id,
            "title": book.title,
            "author": book.author,
            "category": book.category,
            "quantity": book.points
        }
    ]

    return create_response(
        status.HTTP_200_OK,
        "Lấy danh sách thành công",
        data
    )