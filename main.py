from fastapi import FastAPI
from app.config.database import engine, Base
from app.controllers import cliente_controller, producto_controller, factura_controller

# Crear las tablas en la base de datos
Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="FACTURAYA - API",
    description="Sistema de Gestión de Facturación y Stock",
    version="1.0.0"
)

# Incluir los routers
app.include_router(cliente_controller.router)
app.include_router(producto_controller.router)
app.include_router(factura_controller.router)

@app.get("/")
def read_root():
    return {"message": "Bienvenido a FACTURAYA API"} 