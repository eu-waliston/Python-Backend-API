# 🚀 Python Backend API

> Um backend moderno, organizado e escalável em Python, pronto para rodar em produção com Docker, Alembic e testes automatizados.

Esse projeto segue boas práticas de arquitetura (inspirado em FastAPI + SQLAlchemy), separando responsabilidades e deixando o código fácil de evoluir sem dor de cabeça.

---

## ✨ Visão Geral

Este backend foi pensado para ser:

* 🧠 **Organizado** (camadas bem definidas)
* ⚡ **Rápido** (API moderna e performática)
* 🐳 **Containerizável** (Docker + Docker Compose)
* 🧪 **Testável** (estrutura pronta para testes)
* 🔐 **Seguro** (autenticação, dependências e segurança isoladas)

Ideal para projetos reais, SaaS, MVPs ou aquele backend bala que você quer mostrar no GitHub 😎

---

## 🗂 Estrutura do Projeto

```bash
.
├── alembic/            # Migrações do banco de dados
├── docker/             # Configurações Docker
├── scripts/            # Scripts auxiliares
├── src/
│   └── app/
│       ├── api/        # Rotas da API (versionadas)
│       ├── core/       # Configurações, segurança e dependências
│       ├── crud/       # Operações de banco (Create, Read, Update, Delete)
│       ├── db/         # Conexão, sessão e inicialização do banco
│       ├── models/     # Modelos ORM
│       ├── schemas/    # Schemas Pydantic (entrada/saída)
│       ├── services/   # Serviços externos (ex: email)
│       ├── utils/      # Utilidades gerais
│       └── main.py     # Ponto de entrada da aplicação
├── tests/              # Testes automatizados
├── alembic.ini
├── pyproject.toml
├── requirements.txt
└── README.md
```

---

## 🛠 Tecnologias Utilizadas

* **Python 3.10+**
* **FastAPI** – API moderna, rápida e tipada
* **SQLAlchemy** – ORM
* **Alembic** – Migrações de banco
* **Pydantic** – Validação de dados
* **Docker & Docker Compose** – Containers
* **Pytest** – Testes automatizados

---

## ⚙️ Configuração do Ambiente

### 1️⃣ Clonar o repositório

```bash
git clone https://github.com/seu-usuario/seu-repo.git
cd seu-repo
```

---

### 2️⃣ Criar ambiente virtual

```bash
python -m venv .venv
source .venv/bin/activate  # Linux/Mac
.venv\\Scripts\\activate     # Windows
```

---

### 3️⃣ Instalar dependências

```bash
pip install -r requirements.txt
```

---

## 🐳 Rodando com Docker (Recomendado)

```bash
cd docker
docker-compose up --build
```

A API vai estar disponível em:

👉 **[http://localhost:8000](http://localhost:8000)**

Docs automáticas:

* Swagger: [http://localhost:8000/docs](http://localhost:8000/docs)
* ReDoc: [http://localhost:8000/redoc](http://localhost:8000/redoc)

---

## ▶️ Rodando Localmente (Sem Docker)

```bash
uvicorn src.app.main:app --reload
```

---

## 🔐 Autenticação

O projeto já vem preparado para autenticação baseada em token (JWT), com:

* Endpoint de login
* Criação de usuários
* Proteção de rotas

Os fluxos estão organizados em:

```
app/api/v1/endpoints/auth.py
```

---

## 🧬 Banco de Dados & Migrações

### Criar uma nova migração

```bash
alembic revision --autogenerate -m "mensagem"
```

### Aplicar migrações

```bash
alembic upgrade head
```

---

## 🧪 Testes

Para rodar todos os testes:

```bash
pytest
```

Estrutura:

* `test_api/` → Testes de endpoints
* `test_db/` → Testes de banco de dados

---

## 📦 Versionamento da API

As rotas seguem versionamento:

```
/api/v1/
```

Isso facilita evolução futura sem quebrar clientes antigos ✨

---

## 🌱 Próximos Passos (Ideias)

* [ ] Refresh token
* [ ] Rate limiting
* [ ] Observabilidade (logs + métricas)
* [ ] CI/CD com GitHub Actions
* [ ] Deploy automático

---

## 🤝 Contribuição

Contribuições são muito bem-vindas!

1. Fork o projeto
2. Crie sua branch (`git checkout -b feature/minha-feature`)
3. Commit suas alterações
4. Push na branch
5. Abra um Pull Request 🚀

---

## 📝 Licença

Este projeto está sob a licença **MIT**.

---

## 💬 Considerações Finais

Código é poesia em movimento. Esse backend foi feito pra crescer, errar, aprender e evoluir junto com você.

Se curtiu, deixa uma ⭐ no repo. Se vai usar em produção… vai com fé 😌🔥
