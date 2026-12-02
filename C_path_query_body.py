from fastapi import FastAPI,HTTPException
from pydantic import BaseModel

app=FastAPI()

# path and query params are both used with request body
#example url =  put/users/101?notify=true

users=[]

class User(BaseModel):
    name:str
    age:int

#create user
@app.post("/users")
def create_user(user:User):
    users.append(user) 

    return {
        "message":"User created",
        "data":user
    }

#view users
@app.get("/users")
def get_users():
    return users


@app.put("/users/{user_id}")
def update_user(user_id:int,user:User,notify:bool=False): #combination of path parameter query parameter and request body
    if user_id < len(users):
        users[user_id]=user

        return {
            "message":"User Updated",
            "notify":notify,
            "data":user
        }
    return {
        "error":"user not found"
    }

@app.delete("/users/{user_id}")
def delete_user(user_id:int):
    if user_id<len(users):
        users.pop(user_id)
        return {
            "message":"user deleted"
        }
    else:
        raise HTTPException(status_code=404,detail="User not found")
    
