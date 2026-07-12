from fastapi import FastAPI
from service.products import get_all_products

app = FastAPI()

@app.get('/')
def root():
    return {"message": "Welcome to FastAPI! "}

@app.get('/products')
def get_product():
    return get_all_products()
