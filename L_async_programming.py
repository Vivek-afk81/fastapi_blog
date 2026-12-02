import time
import asyncio
from fastapi import FastAPI


#---simple function --
# def task():
#     time.sleep(3)
#     return "Done"

#---async function---
# async def task():
#     await asyncio.sleep(3)
#     return "Done"
 

app=FastAPI()

@app.get("/")
async def home():
    await asyncio.sleep(3)   #asyncio.sleep(3) 3 seconds wait karta hai, lekin event loop doosre tasks execute kar sakta hai.
    return {
        "message":"Async API"
    }