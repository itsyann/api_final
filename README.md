# Guia Rápido: API de Produtos e Cadastro

## 1. Sobre Este Projeto

Esta é uma API feita em Python usando o **FastAPI** para gerenciar usuários e produtos.

O projeto está organizado para ser fácil de entender e manter, separando as funções principais em pastas.

### O que você pode fazer com esta API:

| Ação | Rota (Endereço) |
| :--- | :--- |
| **Criar Novo Usuário** | `POST /usuarios/registrar` |
| **Fazer Login** | `POST /usuarios/login` |
| **Ver Todos os Produtos** | `GET /api/produtos/` |
| **Adicionar Produto** | `POST /api/produtos/` |
| **Ver Produto Específico** | `GET /api/produtos/{id}` |
| **Atualizar Produto** | `PUT /api/produtos/{id}` |
| **Deletar Produto** | `DELETE /api/produtos/{id}` |

## 2. Como Rodar a API no Seu Computador

Siga estes passos simples para ter a API funcionando localmente:

### 2.1. Preparação

1.  **Abra o Terminal** e navegue até a pasta principal do projeto (`API_FINAL`).
2.  **Crie e Ative um Ambiente Virtual** (para organizar as dependências):
    ```bash
    python -m venv venv
    .\venv\Scripts\activate  # No Windows
    # ou source venv/bin/activate  # No Mac/Linux
    ```

### 2.2. Instalação

Instale todas as bibliotecas que o projeto precisa:

```bash
pip install -r requirements.txt

### Ligue o servidor. O comando irá monitorar mudanças no código

## Acesse a Documentação (Swagger UI)

### infelizmente não consegui criptografar a senha pois estava dando algum erro de versão no meu python