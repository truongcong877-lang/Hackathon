from fastapi import FastAPI, Depends
from sqlalchemy.orm import Session
from services import get_all_books_services, get_book_by_id_services
from database import get_db

app = FastAPI()

@app.get('/books')
def get_all_books(db: Session = Depends(get_db)):
    return get_all_books_services(db)

@app.get('/books/{book_id}')
def get_book_by_id(id:int, db: Session = Depends(get_db)):
    return get_book_by_id_services(db, id)