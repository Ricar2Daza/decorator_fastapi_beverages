from pydantic import BaseModel
from typing import List, Optional

class CreateBeverage(BaseModel):
    base: str  # "coffee" or "tea"
    decorators: Optional[List[str]] = []  # e.g. ["milk","chocolate"]

class BeverageOut(BaseModel):
    id: int
    description: str
    cost: int
    base: str
    decorators: List[str]
