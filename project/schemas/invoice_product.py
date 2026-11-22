from pydantic import BaseModel

class InvoicesProductCreate(BaseModel):
    product_id: int
    invoice_id: int
    qty: float
    sale_price: float

class InvoicesProductUpdate(BaseModel):
    product_id: int
    invoice_id: int
    qty: float
    sale_price: float