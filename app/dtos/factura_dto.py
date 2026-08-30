from pydantic import BaseModel
from typing import List, Optional
from datetime import datetime
from app.dtos.cliente_dto import ClienteResponseDTO
from app.dtos.producto_dto import ProductoResponseDTO

class DetalleProductoDTO(BaseModel):
    producto_id: int
    cantidad: int

class FacturaCreateDTO(BaseModel):
    secuencia: str
    cliente_id: int
    items: List[DetalleProductoDTO]

class FacturaResponseDTO(BaseModel):
    id: int
    secuencia: str
    fecha: datetime
    valor_total: float
    cliente: ClienteResponseDTO
    productos: List[ProductoResponseDTO]

    class Config:
        from_attributes = True