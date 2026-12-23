
from pydantic import BaseModel, Field
from typing import List, Optional


# Invoice item schema
class InvoiceItem(BaseModel):
    item_name: str
    quantity: int = Field(ge=1)
    price: float = Field(ge=0)


# Invoice schema
class InvoiceSchema(BaseModel):
    invoice_number: Optional[str] = None
    customer_name: Optional[str] = None
    invoice_date: Optional[str] = None
    total_amount: Optional[float] = Field(default=None, ge=0)
    gst_amount: Optional[float] = Field(default=None, ge=0)
    items: List[InvoiceItem] = Field(default_factory=list)


# Resume schema
class ResumeSchema(BaseModel):
    full_name: Optional[str] = None
    email: Optional[str] = None
    phone: Optional[str] = None
    skills: List[str] = Field(default_factory=list)
    education: List[str] = Field(default_factory=list)
    experience: List[str] = Field(default_factory=list)
