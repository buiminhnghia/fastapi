from typing import Union
from fastapi import FastAPI,Body, Response,status ,HTTPException
from pydantic import BaseModel 
import random
import psycopg2
import psycopg2.extras
from connection.connect import SessionLocal
from model.models import User

# Define an Item Pydantic model here instead of the invalid import


app = FastAPI()

class Item(BaseModel):
    id: Union[int, None] = None
    name: str
    description: Union[str, None] = None
    price: float
    tax: Union[float, None] = None


my_items = [
    {"id": 1, "name": "Item 1", "description": "mmmmm", "price": 12.000, "tax": 10},
    {"id": 2, "name": "Item 2"}
]



def find_item_by_id(item_id: int):
    # Duyệt qua danh sách sản phẩm
    for item in my_items:
        if item['id'] == item_id:
            return item
    # Nếu không tìm thấy
    return None
@app.get("/")
def read_root():
    return {"data":my_items}
@app.get("/items/{item_id}") # async hàm bất đồng bộ
async def read_item(item_id: int, q: Union[str, None] = None):
    return {"item_id": item_id, "q": q}
@app.post("/dress/")
async def create_dress(payload : Item):
    data = payload.dict()
    data['id'] = random.randrange(0,10000000)
    my_items.append(data)
    return {"payload" : data }
@app.get("/find/{id}")
async def find_item(id: int ,response : Response):
    istem = find_item_by_id(id)
    if not istem:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Item not found  {id}")
        # response.status_code = status.HTTP_404_NOT_FOUND
        # return {"error": f"Item not found id = {id}"}
    return {"item": istem}
def find_id_delete(item_id: int):
    for index, item in enumerate(my_items): # duyệt qua danh sách sản phẩm với chỉ số , hàm enumerate dùng để lấy cả chỉ số và giá trị (index, item)
        if item['id'] == item_id:
            return index
    return None

@app.delete("/delete/{id}")
async def delete_item(id: int ,response : Response):
    index = find_id_delete(id)
    if index is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Item not found  {id}")
    my_items.pop(index)
    return {"message": "Item deleted successfully"}

@app.put("/update/{id}")
async def update_item(id: int, post: Item): # nhận dữ liệu từ body , post là dữ liệu mới để cập nhật
    index = find_id_delete(id)
    if index is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"post with id {id} does not exists")
   
    post_dict = post.dict()
    post_dict["id"] = id
    my_items[index]= post_dict 
    return {"message": "Item updated successfully", "item": post}


def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@app.post("/User/")
def create_user(name, email):
    db = next(get_db())
    new_user = User(name=name, email=email)
    db.add(new_user)
    db.commit()
    db.refresh(new_user)
    return {f"Thêm thành công: {new_user.name} and {new_user.email}" }

@app.delete("/User/{user_id}")
def delete_user(user_id: int):
    db = next(get_db())
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"User with id {user_id} does not exist")
    db.delete(user)
    db.commit()
    return {f"Xóa thành công user với id: {user_id}" }

@app.put("/User/{user_id}")
def update_user(user_id: int, name: str = None, email: str = None):
    db = next(get_db())
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"User with id {user_id} does not exist")
    if name:
        user.name = name
    if email:
        user.email = email
    db.commit()
    db.refresh(user)
    return {f"Cập nhật thành công user với id: {user_id}" }