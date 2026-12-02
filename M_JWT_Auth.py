from fastapi import FastAPI,HTTPException,Depends,Header
from jose import jwt
from datetime import datetime, timedelta,timezone


app=FastAPI()

SECRET_KEY="mysecret" #Token ko digitally sign aur verify karne ke liye secret key.
ALGORITHM="HS256"

#Create Token
def create_token(data:dict):
    to_encode=data.copy()

    expire=datetime.now(timezone.utc)+timedelta(minutes=30)
    
    to_encode.update({
        "exp":expire
    })
    token=jwt.encode(to_encode,SECRET_KEY,algorithm=ALGORITHM)
    return token

#Login API (Token Generate)
@app.post("/login")
def login(user_name:str,password:str):
    if user_name!="admin" or password!="1234":
        raise HTTPException(
            status_code=401,
            detail="Invalid Username and Password"
        )
    token=create_token({
        "sub":user_name
    })
    return {
        "access_token":token
    }

#token verification

def verify_token(token:str=Header(None)):
    try:
        payload=jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
        return payload
    except:
        raise HTTPException(
            status_code=401,
            detail="Invalid or expired token"

        )

#protected route
@app.get("/secure")
def secure_data(user=Depends(verify_token)):
    return{
        "message":"Secure Data Accessed",
        "user":user
    }

"""
                 COMPLETE JWT AUTHENTICATION FLOW
                 =================================

                         CLIENT
                           |
                           |
                    POST /login
                  (Username + Password)
                           |
                           v
                    AUTHENTICATION
                           |
                           v
                 Verify Credentials
                           |
                    +------+------+
                    |             |
                 Invalid        Valid
                    |             |
                    v             v
              Return 401      Generate JWT
              Unauthorized        |
                                  v
                           Create Access Token
                                  |
                                  v
                         Return access_token
                                  |
                                  v
                          CLIENT STORES TOKEN
                                  |
                                  |
                                  v
                          GET /secure
                                  |
                                  v
                       Send Request Header
                    Authorization: Bearer <token>
                                  |
                                  v
                           verify_token()
                                  |
                                  v
                      Decode and Verify JWT
                                  |
                         +--------+--------+
                         |                 |
                      Invalid            Valid
                         |                 |
                         v                 v
                   Return 401        Extract User
                   Unauthorized          Data
                                           |
                                           v
                                    Access Protected
                                         Resource
                                           |
                                           v
                                      Return 200
                                     Secure Response
"""