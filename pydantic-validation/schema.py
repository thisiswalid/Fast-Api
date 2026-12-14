from typing import Optional
from decimal import Decimal
from pydantic import  BaseModel, Field


class Validaion(BaseModel):
    name : str = Field(min_length=3, max_length=20)
    slug : str = Field(pattern="^[a-z0-9_-]+$")
    price : Decimal = Field(max_digits=5, decimal_places=2)
    # stock : int = Field(multiple_of=5)
    # stock: int  = Field(gt = 1, lt=1000, le = 999)
    stock : Optional[int] = Field(ge=0, max_length=999, default=None)
    description : Optional[str] = None
