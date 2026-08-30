from fastapi import FastAPI
from app.config.database import engine, Base
from app.controllers.cliente_controller import router as cliente_router
from app.controllers.producto_controller import router as producto_router
from app.controllers.factura_controller import router as factura_router

# Crear las tablas automáticamente en la base de datos SQLite
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="API FACTURAYA",
    description="Sistema de gestión de clientes, productos y facturación con validación de Stock",
    version="1.0.0"
)

# Endpoint de comprobación
@app.get("/health", tags=["Salud"])
def health_check():
    return {"status": "ok", "message": "Servicio FacturaYa operando correctamente"}

# Registrar los controladores
app.include_router(cliente_router)
app.include_router(producto_router)
app.include_router(factura_router)