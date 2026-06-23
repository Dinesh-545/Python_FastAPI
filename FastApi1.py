from fastapi import FastAPI, HTTPException
from pydantic import BaseModel

app = FastAPI()

class User(BaseModel):
    id: int
    name: str
    age: int
    email: str

users = []

@app.post("/users")
def create_user(user: User):
    for u in users:
        if u.id == user.id:
            raise HTTPException(status_code=400, detail="User ID already exists")

    users.append(user)
    return {"message": "User created successfully", "user": user}

@app.get("/users")
def get_users():
    return users

@app.get("/users/{user_id}")
def get_user(user_id: int):
    for user in users:
        if user.id == user_id:
            return user
    raise HTTPException(status_code=404, detail="User not found")


@app.put("/users/{user_id}")
def update_user(user_id: int, updated_user: User):
    for index, user in enumerate(users):
        if user.id == user_id:
            users[index] = updated_user
            return {"message": "User updated successfully"}

    raise HTTPException(status_code=404, detail="User not found")


@app.delete("/users/{user_id}")
def delete_user(user_id: int):
    for user in users:
        if user.id == user_id:
            users.remove(user)
            return {"message": "User deleted successfully"}

    raise HTTPException(status_code=404, detail="User not found")
    

@app.get("/users/{user_id}/{user_name}")
def update_userName(user_id: int, user_name: str):
    for index, user in enumerate(users):
        if user.id == user_id:
            users[index].name = user_name
            return {"message": "User Name Updated."}

