# Book : id(int), title(str), author(str), price(int, 0 이상), stock(int, 기본값 0)
# BookUpdate : title, author, price, stock (수정할 때 받을 값, 모두 필수)
# /docs 에 보일 예시 데이터를 model_config 로 넣으세요

from pydantic import BaseModel,Field
from typing import Annotated

class Book(BaseModel):
    id:int
    title: str
    author: str
    price: Annotated[int, Field(ge=0)]
    stock: int = 0

    model_config = {
        "json_schema_extra":{
            "example":[
                {"id":1,
                "title":"파이썬 기초",
                "author":"홍길동",
                "price":20000,
                "stock":5}
            ]
        }
    }
    

class BookUpdate(BaseModel):
    title: str
    author: str
    price: Annotated[int, Field(ge=0)]
    stock: int

    model_config = {
        "json_schema_extra":{
            "example":[
                {
                "title":"파이썬 기초",
                "author":"홍길동",
                "price":20000,
                "stock":5}
            ]
        }
    }
    