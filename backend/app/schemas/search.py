from pydantic import BaseModel
from datetime import datetime


class SearchRequestCreate(BaseModel):
    query: str


class SearchRequestRead(BaseModel):
    id: int
    query: str
    created_at: datetime

    model_config = {
        "from_attributes": True,
    }


