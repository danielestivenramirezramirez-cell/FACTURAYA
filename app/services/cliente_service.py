from fastapi import HTTPException
from app.repositories.cliente_repository import ClienteRepository
from app.dtos.cliente_dto import ClienteCreateDTO, ClienteUpdateDTO
from app.models.cliente import Cliente

class ClienteService:
    def __init__(self, repo: ClienteRepository):
        self.repo = repo

    def listar_clientes(self):
        return self.repo.obtener_todos()

    def obtener_por_identificacion(self, tipo: str, numero: str):
        cliente = self.repo.obtener_por_identificacion(tipo, numero)
        if not cliente:
            raise HTTPException(status_code=404, detail="Cliente no encontrado")
        return cliente

    def obtener_por_correo(self, correo: str):
        cliente = self.repo.obtener_por_correo(correo)
        if not cliente:
            raise HTTPException(status_code=404, detail="Cliente no encontrado con este correo")
        return cliente

    def crear_cliente(self, dto: ClienteCreateDTO):
        if self.repo.obtener_por_identificacion(dto.tipo_identificacion, dto.numero_identificacion):
            raise HTTPException(status_code=409, detail="Ya existe un cliente con esta identificación")
        if self.repo.obtener_por_correo(dto.correo):
            raise HTTPException(status_code=409, detail="Ya existe un cliente con este correo")

        nuevo = Cliente(**dto.model_dump())
        return self.repo.crear(nuevo)

    def actualizar_cliente(self, cliente_id: int, dto: ClienteUpdateDTO):
        cliente = self.repo.obtener_por_id(cliente_id)
        if not cliente:
            raise HTTPException(status_code=404, detail="Cliente no encontrado")

        for key, value in dto.model_dump(exclude_unset=True).items():
            setattr(cliente, key, value)

        return self.repo.actualizar(cliente)