# FastAPI 퀴즈7 - 도서 관리 API 만들기


todos 폴더와 같은 구조(api.py / book.py / model.py)로 도서 관리 API 를 만드세요.


실행 : `cd quiz/quiz07` → `uvicorn api:app --reload`


## 문제1) model.py
- `Book` : id(int), title(str), author(str), price(int, 0 이상), stock(int, 기본값 0)
- `BookUpdate` : title, author, price, stock (수정할 때 받을 값, 모두 필수)
- /docs 에 보일 예시 데이터를 model_config 로 넣으세요


## 문제2) book.py - APIRouter (book_router)
| 메서드 | 경로 | 기능 |
|---|---|---|
| POST | /books | 도서 추가 (같은 id 가 있으면 추가하지 않고 메시지) |
| GET | /books | 전체 조회. 쿼리 매개변수 author(생략 가능)가 있으면 저자가 같은 책만 |
| GET | /books/{book_id} | 단건 조회 |
| PUT | /books/{book_id} | 수정 |
| DELETE | /books/{book_id} | 삭제 |


## 문제3)
GET /books/search?keyword=파이썬 : 제목에 keyword 가 들어간 책 목록 (keyword 는 1글자 이상 필수)
※ /books/{book_id} 보다 먼저 등록해야 하는 이유를 주석으로 적으세요

<!-- 라우트는 위에서 작성된것부터 순서대로 확인하기 때문에 
/books/{book_id} 경로가 위에 있다면 
search < 를 book_id 값으로 인식하고 search는 문자열이기 때문에
int 타입인 book_id 가 search를 정수로 변환할수없기 때문에 422 오류 발생 -->

## 문제4)
GET /books/stats : 전체 책 권수, 재고 합계, 평균 가격을 응답하세요.
`{"count": 3, "total_stock": 12, "avg_price": 27000.0}`  (책이 없으면 avg_price 는 0)

<!-- 
@book_router.get("/books/stats")
def get_book_stats()->dict:

    count = len(book_list)

    total_stock = 0
    total_price = 0

    for book in book_list:
        total_stock += book.stock
        total_price += book.price   

    avg_price = total_price * count

    return {"count": , count, "total_stock": , total_stock, "avg_price":  avg_price}

 -->

## 문제5)
api.py 에서 book_router 를 `prefix="/api"`, `tags=["도서"]` 로 등록하고 /docs 에서 경로가 어떻게 바뀌는지 확인하세요.