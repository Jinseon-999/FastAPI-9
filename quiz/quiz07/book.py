# 문제2) book.py - APIRouter (book_router)
# 메서드	경로	기능
# POST	/books	도서 추가 (같은 id 가 있으면 추가하지 않고 메시지)
# GET	/books	전체 조회. 쿼리 매개변수 author(생략 가능)가 있으면 저자가 같은 책만
# GET	/books/{book_id}	단건 조회
# PUT	/books/{book_id}	수정
# DELETE	/books/{book_id}	삭제

from fastapi import APIRouter, Path, Query
from model import Book, BookUpdate
from typing import Annotated

book_router = APIRouter()

book_list: list[Book] =[]

# POST	/books	도서 추가 (같은 id 가 있으면 추가하지 않고 메시지)
@book_router.post("/books")
def add_book(book:Book) -> dict:
    for b in book_list:
        if b.id == book.id:
            return {"message": "Book 등록불가, id 중복."}

    book_list.append(book)
    return {"message":"book 저장 성공"}


# GET	/books	전체 조회. 쿼리 매개변수 author(생략 가능)가 있으면 저자가 같은 책만
@book_router.get("/books")
def search_books(author:str | None = Query(default = None)) -> dict:

    if author is not None:
        result=[]

        for book in book_list:
            if book.author == author:
                result.append(book)

        return {"books": result}
    
    return {"books": book_list }


# GET	/books/{book_id}	단건 조회
@book_router.get("/books/{book_id}")
def get_book( book_id: Annotated[int, Path(title="book 조회시 식별자 id")] ) -> dict:
    
    for book in book_list:
        if book.id == book_id:
            return {"book":book}
    
    return {"message":"일치하는 book은 없습니다"}

# PUT	/books/{book_id}	수정
@book_router.put("/books/{book_id}")
def update_book(book_id:int, book:BookUpdate )-> dict:

    for i, b in enumerate(book_list):
        if b.id == book_id:
            book_list[i] = Book(
                id= book_id,
                title= book.title,
                author= book.author,
                price= book.price,
                stock= book.stock
            )
            return {"message":"Book 업데이트 성공"}

    return {"message":"업데이트실패. 일치하지않는 Book 이 없습니다."}

# DELETE	/books/{book_id}	삭제
@book_router.delete("/books/{book_id}")
def delete_book(book_id:int)->dict:

    for book in book_list:
        if book.id == book_id:
            book_list.remove(book)
            return {"message":"삭제되었습니다."}

    return {"message":"삭제 실패. 존재하지 않는 Book 입니다."}