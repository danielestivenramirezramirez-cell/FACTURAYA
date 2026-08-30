from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List

from app.config.database import get_db
from app.repositories.factura_repository import FacturaRepository
from app.repositories.cliente_repository import ClienteRepository
from app.repositories.producto_repository import ProductoRepository
from app.services.factura_service import FacturaService
from app.dtos.factura_dto import FacturaCreateDTO, FacturaResponseDTO

router = APIRouter(prefix="/facturas", tags=["Facturas"])

def get_service(db: Session = Depends(get_db)) -> FacturaService:
    return FacturaService(
        FacturaRepository(db),
        ClienteRepository(db),
        ProductoRepository(db)
    )

@router.get("/", response_model=List[FacturaResponseDTO])
def listar_facturas(service: FacturaService = Depends(get_service)):
    return service.listar_facturas()

@router.get("/secuencia/{secuencia}", response_model=FacturaResponseDTO)
def obtener_por_secuencia(secuencia: str, service: FacturaService = Depends(get_service)):
    return service.obtener_por_secuencia(secuencia)

@router.post("/", response_model=FacturaResponseDTO, status_code=status.HTTP_201_CREATED)
def crear_factura(dto: FacturaCreateDTO, service: FacturaService = Depends(get_service)):
    return service.crear_factura(dto)