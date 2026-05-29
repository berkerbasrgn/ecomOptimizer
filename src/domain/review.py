from pydantic import BaseModel
from datetime import datetime

class Review(BaseModel):
    review_id: str
    asin: str
    review_text: str
    rating: int
    review_date: datetime
    review_title: str
    verified_purchase: bool