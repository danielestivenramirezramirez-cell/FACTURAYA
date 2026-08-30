from sqlalchemy.orm import Session
from app.models.cliente import Cliente
from typing import List, Optional

class ClienteRepository:
    def __init__(self, db: Session):
        self.db = db

    def obtener_todos(self) -> List[Cliente]:
        return self.db.query(Cliente).all()

    def obtener_por_id(self, cliente_id: int) -> Optional[Cliente]:
        return self.db.query(Cliente).filter(Cliente.id == cliente_id).first()

    def obtener_por_identificacion(self, tipo: str, numero: str) -> Optional[Cliente]:
        return self.db.query(Cliente).filter(
            Cliente.tipo_identificacion == tipo,
            Cliente.numero_identificacion == numero
        ).first()

    def obtener_por_correo(self, correo: str) -> Optional[Cliente]:
        return self.db.query(Cliente).filter(Cliente.correo == correo).first()

    def crear(self, cliente: Cliente) -> Cliente:
        self.db.add(cliente)
        self.db.commit()
        self.db.refresh(cliente)
        return cliente

    def actualizar(self, cliente: Cliente) -> Cliente:
        self.db.commit()
        self.db.refresh(cliente)
        return cliente