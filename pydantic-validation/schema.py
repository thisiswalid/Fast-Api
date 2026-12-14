
from typing import Optional
from decimal import Decimal
from pydantic import BaseModel, Field, EmailStr, HttpUrl, AnyUrl, IPvAnyAddress, FilePath, DirectoryPath, \
    field_validator
from sqlalchemy import Enum


class Unit(str, Enum):
    KG = "kg"
    PCS = "pcs"

class Validaion(BaseModel):
    name : str = Field(min_length=3, max_length=20)
    slug : str = Field(pattern="^[a-z0-9_-]+$")
    price : Decimal = Field(max_digits=5, decimal_places=2)
    # stock : int = Field(multiple_of=5)
    # stock: int  = Field(gt = 1, lt=1000, le = 999)
    # stock : Optional[int] = Field(ge=0, max_length=999, default=None)
    stock : int
    description : Optional[str] = None
    # unit : Unit
    # email : EmailStr
    # website : HttpUrl
    # portfolio_url : AnyUrl
    # server : IPvAnyAddress
    # resume_file : FilePath
    # upload_directory : DirectoryPath

    # Custom validation
    @field_validator("stock")
    def stock_validator(cls, value):

        if value < 0:
            raise ValueError("stock must be positive")
        return value