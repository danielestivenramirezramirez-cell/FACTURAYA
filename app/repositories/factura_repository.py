from sqlalchemy.orm import Session
from app.models.factura import Factura
from typing import List, Optional

class FacturaRepository:
    def __init__(self, db: Session):
        self.db = db

    def obtener_todas(self) -> List[Factura]:
        return self.db.query(Factura).all()

    def obtener_por_id(self, factura_id: int) -> Optional[Factura]:
        return self.db.query(Factura).filter(Factura.id == factura_id).first()

    def obtener_por_secuencia(self, secuencia: str) -> Optional[Factura]:
        return self.db.query(Factura).filter(Factura.secuencia == secuencia).first()

    def crear(self, factura: Factura) -> Factura:
        self.db.add(factura)
        self.db.commit()
        self.db.refresh(factura)
        return factura