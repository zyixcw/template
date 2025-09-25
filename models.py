from pydantic import BaseModel

class Supplier(BaseModel):
    name: str
    address: str
    email: str
    phone: str