from fastapi import FastAPI
from pydantic import BaseModel

app= FastAPI()

class User(BaseModel):
    name:str
    age:int
    email:str
    password:str

#user response contains only those fields that we want to show to the user  s
class UserResponse(BaseModel):
    name:str
    age:int
    email:str

@app.get("/user",response_model=UserResponse)
def get_user():
    return{
        "name":"Vivek",
        "age":21,
        "email":"notmyday@gmail.com",
        "password":"qwertyuiop"
    }    