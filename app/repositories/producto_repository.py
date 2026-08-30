from sqlalchemy.orm import Session
from app.models.producto import Producto
from typing import List, Optional

class ProductoRepository:
    def __init__(self, db: Session):
        self.db = db

    def obtener_todos(self) -> List[Producto]:
        return self.db.query(Producto).all()

    def obtener_por_id(self, producto_id: int) -> Optional[Producto]:
        return self.db.query(Producto).filter(Producto.id == producto_id).first()

    def obtener_por_referencia(self, referencia: str) -> Optional[Producto]:
        return self.db.query(Producto).filter(Producto.referencia == referencia).first()

    def crear(self, producto: Producto) -> Producto:
        self.db.add(producto)
        self.db.commit()
        self.db.refresh(producto)
        return producto

    def actualizar(self, producto: Producto) -> Producto:
        self.db.commit()
        self.db.refresh(producto)
        return producto