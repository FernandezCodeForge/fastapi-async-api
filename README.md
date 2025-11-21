# FastAPI Async API - DIO

API RESTful assíncrona construída com **FastAPI**, utilizando **encode/databases** para acesso ao banco de dados, JWT para autenticação e uma suíte básica de testes com **pytest-asyncio** e **httpx**.

Este projeto foi pensado para servir como entrega da experiência prática de *APIs Assíncronas com FastAPI* da DIO, mas organizado de forma mais próxima a um projeto real de produção.

## Visão geral

A aplicação expõe uma API simples de cadastro de itens (CRUD) protegida por autenticação via token JWT.

Principais pontos:

- FastAPI com rotas assíncronas (`async def`)
- Acesso a banco de dados usando [`encode/databases`](https://www.encode.io/databases/)
- Modelagem com SQLAlchemy Core
- Autenticação com JWT (algoritmo **HS256**)
- Tratamento de erros com *exception handler* personalizado
- Suporte a CORS configurado
- Configurações centralizadas com **pydantic-settings**
- Migrações de banco com **Alembic**
- Testes assíncronos com **pytest-asyncio** + **httpx.AsyncClient**
- Dockerfile pronto para deploy usando **Poetry**

---

## Estrutura de pastas

```text
fastapi-async-api-dio/
├── alembic/
│   ├── env.py
│   ├── script.py.mako
│   └── versions/
│       └── 202511210001_create_items_table.py
├── src/
│   ├── api/
│   │   └── routes/
│   │       ├── auth.py
│   │       └── items.py
│   ├── core/
│   │   ├── config.py
│   │   ├── db.py
│   │   ├── exceptions.py
│   │   └── security.py
│   ├── schemas/
│   │   ├── auth.py
│   │   └── item.py
│   └── main.py
├── tests/
│   ├── conftest.py
│   ├── test_auth.py
│   └── test_items.py
├── .env.example
├── alembic.ini
├── Dockerfile
└── pyproject.toml
```

---

## Requisitos

- Python 3.11+
- Poetry
- Banco de dados:
  - Desenvolvimento: SQLite (padrão)
  - Produção: recomendado PostgreSQL

---

## Configuração do ambiente

1. Copie o arquivo de exemplo de variáveis de ambiente:

   ```bash
   cp .env.example .env
   ```

2. Edite o `.env` com os valores do seu ambiente:

   ```env
   APP_ENV=dev
   DATABASE_URL=sqlite+aiosqlite:///./dev.db
   JWT_SECRET=troque-por-uma-chave-bem-segura
   JWT_EXPIRES_IN=3600
   ```

   Para usar PostgreSQL (como no conteúdo da DIO), você pode trocar o `DATABASE_URL` para algo como:

   ```env
   DATABASE_URL=postgresql+asyncpg://usuario:senha@localhost:5432/minha_base
   ```

---

## Instalação com Poetry

```bash
poetry install
```

Ative o ambiente virtual:

```bash
poetry shell
```

---

## Executando as migrações (Alembic)

```bash
alembic upgrade head
```

---

## Subindo a API em modo desenvolvimento

```bash
uvicorn src.main:app --reload
```

A documentação interativa (Swagger UI) ficará disponível em:

- http://localhost:8000/docs

---

## Autenticação

A API utiliza autenticação via **Bearer Token (JWT)**.

1. Faça login na rota:

   ```http
   POST /auth/login
   ```

   Corpo da requisição:

   ```json
   {
     "username": "admin",
     "password": "admin"
   }
   ```

   > Obs.: no exemplo, existe um único usuário em memória (`admin` / `admin`).

2. Use o campo `access_token` retornado como *Bearer Token* no header `Authorization` para acessar as rotas protegidas (como as rotas de itens).

---

## Rotas principais

- `POST /auth/login` – autenticação e geração de token JWT
- `GET /health` – verificação simples da aplicação
- `GET /items/` – lista todos os itens (protegida)
- `POST /items/` – cria um novo item (protegida)
- `GET /items/{item_id}` – busca um item pelo ID (protegida)
- `PUT /items/{item_id}` – atualiza um item (protegida)
- `DELETE /items/{item_id}` – remove um item (protegida)

---

## Rodando os testes

```bash
pytest
```

Os testes utilizam:

- `pytest-asyncio` para lidar com funções assíncronas
- `httpx.AsyncClient` para testes de integração chamando a aplicação FastAPI

---

## Docker

Build da imagem:

```bash
docker build -t fastapi-async-api-dio .
```

Execução da imagem:

```bash
docker run -p 8000:8000 --env-file .env fastapi-async-api-dio
```

O comando de inicialização usado no container é:

```bash
uvicorn src.main:app --host 0.0.0.0 --port $PORT
```

(Sem `--reload`, como em um ambiente de produção.)

---

## Nome sugerido para o repositório

Recomendações de nomes que combinam bem com o projeto:

- `fastapi-async-api-dio` (nome usado aqui – direto e descritivo)
- `apis-assincronas-fastapi-dio`
- `fastapi-async-crud-example`

O mais equilibrado para GitHub, na minha opinião, é **`fastapi-async-api-dio`**, pois deixa claro o framework, o foco em chamadas assíncronas e a referência à DIO.
