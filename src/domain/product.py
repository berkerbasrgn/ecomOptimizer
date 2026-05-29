from pydantic import BaseModel

class Product(BaseModel):
    asin: str
    title: str
    brand: str
    category: str
    price: float