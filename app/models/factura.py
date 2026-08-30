from sqlalchemy import Column, Integer, String, Float, DateTime, ForeignKey, Table
from sqlalchemy.orm import relationship
from datetime import datetime
from app.config.database import Base

factura_producto = Table(
    "factura_producto",
    Base.metadata,
    Column("factura_id", Integer, ForeignKey("facturas.id"), primary_key=True),
    Column("producto_id", Integer, ForeignKey("productos.id"), primary_key=True),
    Column("cantidad", Integer, nullable=False, default=1)
)

class Factura(Base):
    __tablename__ = "facturas"

    id = Column(Integer, primary_key=True, index=True)
    secuencia = Column(String(50), unique=True, nullable=False, index=True)
    fecha = Column(DateTime, default=datetime.utcnow, nullable=False)
    valor_total = Column(Float, nullable=False, default=0.0)

    cliente_id = Column(Integer, ForeignKey("clientes.id"), nullable=False)

    cliente = relationship("Cliente", back_populates="facturas")
    productos = relationship("Producto", secondary=factura_producto)