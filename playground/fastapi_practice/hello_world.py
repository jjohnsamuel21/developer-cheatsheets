# from fastapi import FastAPI

# app = FastAPI(title="Fast api hello world")

# @app.get("/")
# def root():
#   return {"success": "200"}

# @app.get("/items/{item_id}")
# def get_items(item_id: int, q: str):
#   return {"item_id": item_id, "q": q}


## -----------------------------------------------------


# from typing import Annotated
# from fastapi import FastAPI, Path, Query

# app = FastAPI()

# @app.get("/items/{item_id}")
# def read_items(
#   item_id: Annotated[int, Path(gt=0, description="Item id")],
#   tags: Annotated[list[str] | None, Query()],  # ?tags=a&tags=5
#   limit: Annotated[int, Query(ge=1)] = 10,
# ):
#   return {"item_id": item_id,"limit": limit, "tags": tags}

## -----------------------------------------------------

# from fastapi import FastAPI, Depends, Request

# app = FastAPI()


# def get_request_details(request: Request):
#     return {
#         "method": request.method,
#         "path": request.url.path,
#         "user_agent": request.headers.get("user-agent")
#     }


# @app.get("/details")
# def get_details(
#     details: dict = Depends(get_request_details)
# ):
#     return details

#-----------------------------------------------------

from fastapi import status, FastAPI
from pydantic import BaseModel

app = FastAPI()

class UserOut(BaseModel):
    id: int
    username: str
    email: str
    # password NOT included - response model filters it

class UserIn(UserOut):
    password: str

class Item(BaseModel):
    name: str
    description: str | None = None
    price: float
    tax: float | None = None

@app.post("/users/", response_model=UserOut, status_code=status.HTTP_201_CREATED)
def create_user(user: UserIn):
    return user  # password is stripped from response automatically

# Multiple response types
from typing import Union
@app.get("/items/{id}", response_model=Union[Item, dict])
def get_item(id: int):
    return {
        "name": "Foo",
        "description": "A very nice Item",
        "price": 35.4,
        "tax": 3.2,
        "id": id
    }
