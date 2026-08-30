from sqlalchemy import Column, Integer, String
from sqlalchemy.orm import relationship
from app.config.database import Base

class Cliente(Base):
    __tablename__ = "clientes"

    id = Column(Integer, primary_key=True, index=True)
    nombre = Column(String(100), nullable=False)
    tipo_identificacion = Column(String(20), nullable=False)
    numero_identificacion = Column(String(50), unique=True, nullable=False, index=True)
    telefono = Column(String(20), nullable=True)
    correo = Column(String(100), unique=True, nullable=False, index=True)

    facturas = relationship("Factura", back_populates="cliente")