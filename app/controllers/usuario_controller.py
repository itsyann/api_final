from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.dependencies import get_db
from app.schemas.usuario_schema import UsuarioCreate, UsuarioLogin
from app.services.usuario_service import criar_usuario, autenticar_usuario
from app.models.usuario_model import Usuario

router = APIRouter(prefix="/usuarios", tags=["Usuários"])

@router.post("/registrar")
def registrar(usuario: UsuarioCreate, db: Session = Depends(get_db)):
    
    existe = db.query(Usuario).filter(Usuario.email == usuario.email).first()
    
    if existe:
        raise HTTPException(status_code=400, detail="Email já cadastrado.")
        
    return criar_usuario(db, usuario)

@router.post("/login")
def login(dados: UsuarioLogin, db: Session = Depends(get_db)):
    
    usuario = autenticar_usuario(db, dados.email, dados.senha)
    
    if not usuario:
        raise HTTPException(status_code=400, detail="Email ou senha incorretos.")
        
    return {"mensagem": f"Bem-vindo, {usuario.nome}!"}