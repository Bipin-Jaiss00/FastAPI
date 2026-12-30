""" 
Products API with CRUD operations using FastAPI framework.
This API allows users to create, read, update, and delete products. Each product has an ID, name, price, and cost price.
The API also includes error handling for cases where a product is not found or when attempting to delete a bestselling item.
"""
from fastapi import FastAPI, HTTPException,status, Response
from fastapi.responses import JSONResponse
from pydantic import BaseModel
app=FastAPI()
products = {}
#Pydantic models for request and response validation
class ProductIn(BaseModel):
    id : int 
    name : str
    price : int
    cost_price : int

class ProductOut(BaseModel):
    id : int
    name : str
    price : int 
#Get product by ID endpoint
@app.get("/products/{id}",response_model=ProductOut)
def get_item(id:int):
    if id not in products.keys():
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="item not found!",
        )
    return products[id]
#Create product endpoint

@app.post("/products", status_code=201 , response_model=ProductOut)
def create(product:ProductIn):
    products[product.id] = product.model_dump()
    return product
#Update product endpoint
@app.put("/products/{id}",response_model=ProductOut)
def put_product(id:int ,response: Response,item:ProductIn):
    if id not in products.keys():
       response.status_code = 201
       products[item.id]= item.model_dump()
       return item
    response.status_code= 200
    products[id]= item.model_dump()
    return item
#Delete product endpoint with error handling for bestselling item
@app.delete("/products/{id}")
def del_product(id: int , response : Response):
    if id not in products.keys():
        raise HTTPException ( status_code=404 ,
                            detail="Item not found")
# Checking bestselling item (let, id =1)
    if id ==1:
       response.status_code=409
       return JSONResponse(
           status_code=409,
           content={"message": "Bestselleing item can't be deleted"},
        )
    
    del products[id]
    return JSONResponse(
        status_code=204,
        content={"message": "Successfully deleted!"}
    )
#Get all products endpoint
@app.get("/products", status_code=200, response_model=list[ProductOut])
def get_all():
    return list(products.values())
