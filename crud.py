from fastapi import FastAPI,status
from fastapi.exceptions import HTTPException
from pydantic import BaseModel


books=[
   {
    "title":"Book1",
    "author":"Author1",
    "id":1,
    "published_date":"2022-01-01"
   },
   {
    "title":"Book2",
    "author":"Author2",
    "id":2,
    "published_date":"2022-01-02"
   },
   {
    "title":"Book3",
    "author":"Author3",
    "id":3,
    "published_date":"2022-01-03"
   }
]

app=FastAPI()

@app.get("/books")
def get_books():
    return books

@app.get("/books/{id}")
def get_book(id:int):
    for book in books:
        if book["id"]==id:
            return book
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Book not found")

class Book(BaseModel):
    title:str
    author:str
    id:int
    published_date:str

@app.post("/book")
def create_book(book:Book):
    new_book=book.model_dump()   #stores as dictionary
    books.append(new_book)
    return new_book


class BookUpdate(BaseModel):
    title:str
    author:str
    published_date:str
@app.put("/book/{id}")
def update_book(id:int,book_update:BookUpdate):
    for book in books:
        if book["id"]==id:
            book["title"]=book_update.title
            book["author"]=book_update.author
            book["published_date"]=book_update.published_date
            return book
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Book not found")

@app.delete("/book/{id}")
def delete_book(id:int):
    for book in books:
        if book["id"]==id:
            books.remove(book)
            return {"message":"book removed sucessfully"}
    raise HTTPException(status_code=status.HTTP_404_NOT_FOUND,detail="Book not found")