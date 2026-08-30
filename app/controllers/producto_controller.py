from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
from typing import List

from app.config.database import get_db
from app.repositories.producto_repository import ProductoRepository
from app.services.producto_service import ProductoService
from app.dtos.producto_dto import ProductoCreateDTO, ProductoUpdateDTO, ProductoResponseDTO

router = APIRouter(prefix="/productos", tags=["Productos"])

def get_service(db: Session = Depends(get_db)) -> ProductoService:
    return ProductoService(ProductoRepository(db))

@router.get("/", response_model=List[ProductoResponseDTO])
def listar_productos(service: ProductoService = Depends(get_service)):
    return service.listar_productos()

@router.get("/referencia/{referencia}", response_model=ProductoResponseDTO)
def obtener_por_referencia(referencia: str, service: ProductoService = Depends(get_service)):
    return service.obtener_por_referencia(referencia)

@router.post("/", response_model=ProductoResponseDTO, status_code=status.HTTP_201_CREATED)
def crear_producto(dto: ProductoCreateDTO, service: ProductoService = Depends(get_service)):
    return service.crear_producto(dto)

@router.put("/{producto_id}", response_model=ProductoResponseDTO)
def actualizar_producto(producto_id: int, dto: ProductoUpdateDTO, service: ProductoService = Depends(get_service)):
    return service.actualizar_producto(producto_id, dto)