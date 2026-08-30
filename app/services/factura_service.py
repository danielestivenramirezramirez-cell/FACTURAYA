from fastapi import HTTPException
from app.repositories.factura_repository import FacturaRepository
from app.repositories.cliente_repository import ClienteRepository
from app.repositories.producto_repository import ProductoRepository
from app.dtos.factura_dto import FacturaCreateDTO
from app.models.factura import Factura

class FacturaService:
    def __init__(self, factura_repo: FacturaRepository, cliente_repo: ClienteRepository, producto_repo: ProductoRepository):
        self.factura_repo = factura_repo
        self.cliente_repo = cliente_repo
        self.producto_repo = producto_repo

    def listar_facturas(self):
        return self.factura_repo.obtener_todas()

    def obtener_por_secuencia(self, secuencia: str):
        factura = self.factura_repo.obtener_por_secuencia(secuencia)
        if not factura:
            raise HTTPException(status_code=404, detail="Factura no encontrada")
        return factura

    def crear_factura(self, dto: FacturaCreateDTO):
        # 1. Validar secuencia única
        if self.factura_repo.obtener_por_secuencia(dto.secuencia):
            raise HTTPException(status_code=409, detail="La secuencia de factura ya existe")

        # 2. Validar que el cliente exista
        cliente = self.cliente_repo.obtener_por_id(dto.cliente_id)
        if not cliente:
            raise HTTPException(status_code=404, detail="El cliente especificado no existe")

        # 3. Validar productos y STOCK
        productos_factura = []
        valor_total = 0.0

        for item in dto.items:
            producto = self.producto_repo.obtener_por_id(item.producto_id)
            if not producto:
                raise HTTPException(status_code=404, detail=f"Producto con ID {item.producto_id} no existe")
            
            # REGLA DE NEGOCIO FACTURAYA: Verificar stock
            if producto.stock < item.cantidad:
                raise HTTPException(
                    status_code=400, 
                    detail=f"Stock insuficiente para '{producto.nombre}'. Disponible: {producto.stock}, solicitado: {item.cantidad}"
                )

            # Descontar stock
            producto.stock -= item.cantidad
            self.producto_repo.actualizar(producto)

            productos_factura.append(producto)
            valor_total += producto.precio * item.cantidad

        # 4. Crear factura
        nueva_factura = Factura(
            secuencia=dto.secuencia,
            cliente_id=dto.cliente_id,
            valor_total=valor_total,
            productos=productos_factura
        )

        return self.factura_repo.crear(nueva_factura)