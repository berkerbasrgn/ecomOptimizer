from pydantic import BaseModel


class Recommendation(BaseModel):
    recommendation_id: str

    asin: str

    category: str #SEO OR VISION
    priority: str

    action: str #actual thing client should do

    reason: str

    expected_impact: str #example: "Higher search visibility."

    source_agent: str #example: "SEO Agent"
    source_data: str #example: "Based on the analysis of the product title and category