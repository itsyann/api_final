from sqlalchemy.orm import Session
from app.models.produto_model import Produto
from app.schemas.produto_schema import ProdutoCreate, ProdutoUpdate

def listar_produtos(db: Session):
    return db.query(Produto).all()

def buscar_produto_por_id(db: Session, id: int):
    return db.query(Produto).filter(Produto.id == id).first()

def criar_produto(db: Session, produto: ProdutoCreate):
    novo = Produto(**produto.dict())
    db.add(novo)
    db.commit()
    db.refresh(novo)
    return novo

def atualizar_produto(db: Session, id: int, dados: ProdutoUpdate):
    produto = buscar_produto_por_id(db, id)
    if produto:
        for key, value in dados.dict().items():
            setattr(produto, key, value)
        db.commit()
        db.refresh(produto)
    return produto

def deletar_produto(db: Session, id: int):
    produto = buscar_produto_por_id(db, id)
    if produto:
        db.delete(produto)
        db.commit()
    return produto
