from fastapi import FastAPI
from pydantic import BaseModel
products = []
main = FastAPI()
class Product(BaseModel):
    name: str
    price: float
    stock : bool = False
    quantity: int = 0
#Post method to add a product
@main.post("/products")
def add_product(product: Product):
    products.append(product)
    return product  
#Get method to retrieve all products
@main.get("/products")  
def get_products():
    return products
#Get method to retrieve a product by name
@main.get("/products/{name}")   
def get_product(name: str):
    for product in products:
        if product.name == name:
            return product
    return {"message": "Product not found"}
#Put method to update a product by name
@main.put("/products/{name}")
def update_product(name: str, updated_product: Product):
    for index, product in enumerate(products):
        if product.name == name:
            products[index] = updated_product
            return updated_product
    return {"message": "Product not found"}
#Delete method to remove a product by name
@main.delete("/products/{name}")
def delete_product(name: str):
    for index, product in enumerate(products):
        if product.name == name:
            del products[index]
            return {"message": "Product deleted"}
    return {"message": "Product not found"}
