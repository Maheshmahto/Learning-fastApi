# main.py
from fastapi import FastAPI ,Form,File,HTTPException
from pydantic import BaseModel
app = FastAPI()

class Item(BaseModel):
    name:str
    description:str
    price:float
    

@app.get("/getdata")
def read_root():
    return {"message": "Hello, FastAPI is working!"}

# https://fastapi.tiangolo.com/tutorial/path-params/
# path parameter
@app.get("/items/{item_id}")
def read_item(item_id:int):
    return {"item_id": item_id}

# query parameter
@app.get("/query")
def query_fun(name:str=None,roll_no :int =None):
    return{"name":name,"roll no":roll_no}

# Request body 

@app.post("/item")
def Create_item(item:Item):
    return item

# Request body + path parameters

@app.put("/items/{item_id}")
async def update_item(item_id: int, item: Item):
    return {"item_id": item_id,**item.model_dump()}  # **item.model_dump() unpacks the key/value pairs from the model into the new dictionary.


# Request body + path + query parameters

# @app.put("/items/{item_id}")
# async def update_item(item_id: int, item: Item, q: str ):
#     result = {"item_id": item_id, **item.dict()}
#     if q:
#         result.update({"q": q})
#     return result

@app.post("/form data1")
def form(username:str):
    return {"username":username}
  
#   pip install python-multipart
@app.post("/form data2")
def form(username:str=Form()): #it is used when we have to upload file or image
    return {"username":username}

@app.post("/file/upload")
def file(file:bytes=File()):
    return {file:"file uploaded succesfully"}

items=[1,2,3,4,5]
@app.get("/error_handling")
def error(item:int):
    if item not in items:
        raise HTTPException( status_code=404, detail="item not found")
    else:
        return {"item":item}




