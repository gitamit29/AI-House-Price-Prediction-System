from pydantic import BaseModel

class PriceRange(BaseModel):
    min: float
    max: float

class PredictionResponse(BaseModel):
    predicted_price: float
    price_range: PriceRange
    category: str