from fastapi import FastAPI
from app.core.config import Base, engine
from app.controllers.usuario_controller import router as usuario_router
from app.controllers.produto_controller import router as produto_router

Base.metadata.create_all(bind=engine)

app = FastAPI(title="API de Produtos com Login")

app.include_router(usuario_router)
app.include_router(produto_router)
