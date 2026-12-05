# from fastapi import FastAPI
# import time
# import asyncio

# app = FastAPI()

# async def openai_chat() :
#     print("OPENAI CHAT STARTED")
#     await asyncio.sleep(7)
#     print("OPENAI CHAT ENDED")

# async def gemini_chat() :
#     print("GEMINI CHAT STARTED")
#     await asyncio.sleep(7)
#     print("GEMINI CHAT ENDED")

# async def claude_chat() :
#     print("CLAUDE CHAT STARTED")
#     await asyncio.sleep(7)
#     print("CLAUDE CHAT ENDED")

# @app.get("/chat")
# async def chat_to_all():
#     start_time = time.time()
#     await asyncio.gather(
#         openai_chat(),
#         gemini_chat(),
#         claude_chat()
#     )
#     end_time = time.time()
#     time_taken = end_time - start_time
#     return time_taken

#--------------------------------------------------------------------------------------------------------------------------------------------------------
 
# import asyncio
# from fastapi import FastAPI, BackgroundTasks
# import time

# app=FastAPI()
# async def maintain_load(message:str) :
#     print(f"MESSAGE LOAD STARTED: {message}")
#     with open("jello.txt",'a',encoding='utf-8') as file:
#         file.write(message+"\n\n")
#     print(f"MAINTAIN LOAD ENDED: {message}")
# @app.post("/chat")
# async def main_task(message:str , background_tasks: BackgroundTasks):
#     print("MAIN TASK STARTED")
#     background_tasks.add_task(maintain_load,message)
#     print("MAIN TASK ENDED")
#     return {"message":message , "background": "task started."}

#---------------------------------------------------------------------------------------------------------------------------------------------------------

# import asyncio
# from fastapi import FastAPI
# from fastapi.responses import StreamingResponse
# import json

# app=FastAPI()

# async def stream():
#     loading = [
#         "thinking..",
#         "loading..",
#         "processing..",
#         "almost done..",
#     ]
#     for i in loading:
#         await asyncio.sleep(2)
#         yield f"{i}\n"

#     yield json.dumps({"message": "task completed."})

# @app.get("/chat")
# async def main_task():
#     return StreamingResponse(stream(), media_type="text/event-stream")

#---------------------------------------------------------------------------------------------------------------------------------------------------------

# from pydantic import BaseModel,Field
# from fastapi import FastAPI

# app=FastAPI()

# class chatRequest(BaseModel):
#     message:str = Field(
#         min_length=10,
#         max_length=20
#     )
#     temperature:float = Field(
#         default=0.5,
#         ge=0.4,
#         le=0.8
#     )

# class responseModel(BaseModel):
#     message:str
#     temperature:float

# @app.post("/chat",response_model=responseModel)
# async def main(request:chatRequest):
#     print(f"Message: {request.message}")
#     print(f"Temperature: {request.temperature}")
#     return responseModel(message=request.message,temperature=request.temperature)

#---------------------------------------------------------------------------------------------------------------------------------------------------------

from fastapi import FastAPI,Depends,HTTPException
from fastapi.security import APIKeyHeader
app=FastAPI()

api_key_header = APIKeyHeader(name="X-API-Key")

api_key = "zenoo"

def verify_api_key(api:str=Depends(api_key_header)):
    if api!= api_key:
        raise HTTPException(status_code=403,detail="Invalid API Key")
    return api

@app.get("/main")
def main(api:str=Depends(verify_api_key)):
    return "API Key Verified"