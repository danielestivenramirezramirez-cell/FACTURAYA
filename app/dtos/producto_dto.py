from pydantic import BaseModel, Field
from typing import Optional

class ProductoBaseDTO(BaseModel):
    referencia: str
    nombre: str
    precio: float = Field(gt=0, description="El precio debe ser mayor a 0")
    stock: int = Field(ge=0, description="El stock debe ser mayor o igual a 0")

class ProductoCreateDTO(ProductoBaseDTO):
    pass

class ProductoUpdateDTO(BaseModel):
    referencia: Optional[str] = None
    nombre: Optional[str] = None
    precio: Optional[float] = None
    stock: Optional[int] = None

class ProductoResponseDTO(ProductoBaseDTO):
    id: int

    class Config:
        from_attributes = True