from pydantic import BaseModel

class Image(BaseModel):
    image_id: str
    asin: str

    image_url: str

    width: int
    height: int

    image_format: str

    image_order: int