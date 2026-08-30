from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List

from app.config.database import get_db
from app.repositories.cliente_repository import ClienteRepository
from app.services.cliente_service import ClienteService
from app.dtos.cliente_dto import ClienteCreateDTO, ClienteUpdateDTO, ClienteResponseDTO

router = APIRouter(prefix="/clientes", tags=["Clientes"])

def get_service(db: Session = Depends(get_db)) -> ClienteService:
    return ClienteService(ClienteRepository(db))

@router.get("/", response_model=List[ClienteResponseDTO])
def listar_clientes(service: ClienteService = Depends(get_service)):
    return service.listar_clientes()

@router.get("/identificacion/{tipo}/{numero}", response_model=ClienteResponseDTO)
def obtener_por_identificacion(tipo: str, numero: str, service: ClienteService = Depends(get_service)):
    return service.obtener_por_identificacion(tipo, numero)

@router.get("/correo/{correo}", response_model=ClienteResponseDTO)
def obtener_por_correo(correo: str, service: ClienteService = Depends(get_service)):
    return service.obtener_por_correo(correo)

@router.post("/", response_model=ClienteResponseDTO, status_code=status.HTTP_201_CREATED)
def crear_cliente(dto: ClienteCreateDTO, service: ClienteService = Depends(get_service)):
    return service.crear_cliente(dto)

@router.put("/{cliente_id}", response_model=ClienteResponseDTO)
def actualizar_cliente(cliente_id: int, dto: ClienteUpdateDTO, service: ClienteService = Depends(get_service)):
    return service.actualizar_cliente(cliente_id, dto)