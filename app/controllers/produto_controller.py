from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.db.dependencies import get_db
from app.schemas.produto_schema import ProdutoCreate, ProdutoUpdate
from app.services.produto_service import (
    listar_produtos,
    buscar_produto_por_id,
    criar_produto,
    atualizar_produto,
    deletar_produto
)

router = APIRouter(prefix="/api/produtos", tags=["Produtos"])

@router.get("/")
def listar(db: Session = Depends(get_db)):
    return listar_produtos(db)

@router.get("/{id}")
def buscar(id: int, db: Session = Depends(get_db)):
    produto = buscar_produto_por_id(db, id)
    if not produto:
        raise HTTPException(status_code=404, detail="Produto não encontrado")
    return produto

@router.post("/")
def criar(produto: ProdutoCreate, db: Session = Depends(get_db)):
    return criar_produto(db, produto)

@router.put("/{id}")
def atualizar(id: int, produto: ProdutoUpdate, db: Session = Depends(get_db)):
    atualizado = atualizar_produto(db, id, produto)
    if not atualizado:
        raise HTTPException(status_code=404, detail="Produto não encontrado")
    return atualizado

@router.delete("/{id}")
def deletar(id: int, db: Session = Depends(get_db)):
    removido = deletar_produto(db, id)
    if not removido:
        raise HTTPException(status_code=404, detail="Produto não encontrado")
    return {"mensagem": "Produto deletado com sucesso"}

