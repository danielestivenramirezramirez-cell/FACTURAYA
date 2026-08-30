from pydantic import BaseModel, EmailStr
from typing import Optional

class ClienteBaseDTO(BaseModel):
    nombre: str
    tipo_identificacion: str
    numero_identificacion: str
    telefono: Optional[str] = None
    correo: EmailStr

class ClienteCreateDTO(ClienteBaseDTO):
    pass

class ClienteUpdateDTO(BaseModel):
    nombre: Optional[str] = None
    tipo_identificacion: Optional[str] = None
    numero_identificacion: Optional[str] = None
    telefono: Optional[str] = None
    correo: Optional[EmailStr] = None

class ClienteResponseDTO(ClienteBaseDTO):
    id: int

    class Config:
        from_attributes = True