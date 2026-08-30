from fastapi import HTTPException
from app.repositories.producto_repository import ProductoRepository
from app.dtos.producto_dto import ProductoCreateDTO, ProductoUpdateDTO
from app.models.producto import Producto

class ProductoService:
    def __init__(self, repo: ProductoRepository):
        self.repo = repo

    def listar_productos(self):
        return self.repo.obtener_todos()

    def obtener_por_referencia(self, referencia: str):
        prod = self.repo.obtener_por_referencia(referencia)
        if not prod:
            raise HTTPException(status_code=404, detail="Producto no encontrado")
        return prod

    def crear_producto(self, dto: ProductoCreateDTO):
        if self.repo.obtener_por_referencia(dto.referencia):
            raise HTTPException(status_code=409, detail="Ya existe un producto con esta referencia")
        
        nuevo = Producto(**dto.model_dump())
        return self.repo.crear(nuevo)

    def actualizar_producto(self, producto_id: int, dto: ProductoUpdateDTO):
        prod = self.repo.obtener_por_id(producto_id)
        if not prod:
            raise HTTPException(status_code=404, detail="Producto no encontrado")

        for key, value in dto.model_dump(exclude_unset=True).items():
            setattr(prod, key, value)

        return self.repo.actualizar(prod)