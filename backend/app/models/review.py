from pydantic import BaseModel
from typing import List, Optional

class ReviewField(BaseModel):
    name: str
    value: Optional[str]
    confidence: Optional[float]

class ReviewResponse(BaseModel):
    form_id: str
    image_url: str
    fields: List[ReviewField]