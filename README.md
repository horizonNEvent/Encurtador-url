# 🔗 Encurtador de URL

Um serviço de encurtamento de URLs simples e eficiente construído com FastAPI e SQLAlchemy.

## 📋 Características

- ✅ Encurtamento de URLs com códigos únicos de 6 caracteres
- ✅ Redirecionamento automático para URLs originais
- ✅ Contador de cliques para cada URL encurtada
- ✅ API RESTful com documentação automática
- ✅ Banco de dados SQLite para persistência
- ✅ Interface web interativa com Swagger UI

## 🚀 Tecnologias Utilizadas

- **FastAPI** - Framework web moderno e rápido para APIs
- **SQLAlchemy** - ORM para Python
- **SQLite** - Banco de dados leve e local
- **Pydantic** - Validação de dados
- **Uvicorn** - Servidor ASGI

## 📦 Instalação

1. Clone o repositório:
```bash
git clone https://github.com/horizonNEvent/Encurtador-url.git
cd Encurtador-url
```

2. Crie um ambiente virtual:
```bash
python -m venv venv
```

3. Ative o ambiente virtual:
```bash
# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate
```

4. Instale as dependências:
```bash
pip install -r requirements.txt
```

## 🎯 Como Usar

1. Inicie o servidor:
```bash
uvicorn app.main:app --reload
```

2. Acesse a aplicação:
   - **API**: http://localhost:8000
   - **Documentação**: http://localhost:8000/docs
   - **Redoc**: http://localhost:8000/redoc

## 📚 Endpoints da API

### Encurtar URL
```http
POST /api/shorten
Content-Type: application/json

{
    "url": "https://exemplo.com"
}
```

**Resposta:**
```json
{
    "original_url": "https://exemplo.com",
    "short_code": "abc123",
    "short_url": "http://localhost:8000/abc123"
}
```

### Redirecionar URL
```http
GET /{short_code}
```

Redireciona automaticamente para a URL original e incrementa o contador de cliques.

### Página Inicial
```http
GET /
```

Retorna uma mensagem de boas-vindas.

## 🏗️ Estrutura do Projeto

```
app/
├── __init__.py
├── main.py              # Aplicação principal FastAPI
├── database.py          # Configuração do banco de dados
├── models.py            # Modelos SQLAlchemy
└── routers/
    ├── __init__.py
    └── urls.py          # Rotas para URLs
requirements.txt         # Dependências do projeto
url_shortener.db        # Banco de dados SQLite (criado automaticamente)
```

## 🗄️ Modelo de Dados

A aplicação utiliza um modelo simples para armazenar URLs encurtadas:

- **id**: Identificador único
- **original_url**: URL original fornecida pelo usuário
- **short_code**: Código único de 6 caracteres
- **clicks**: Contador de acessos à URL
- **created_at**: Data e hora de criação

## 🔧 Configuração

A aplicação utiliza SQLite como banco de dados padrão. O arquivo `url_shortener.db` é criado automaticamente na primeira execução.

Para alterar a configuração do banco de dados, edite a variável `SQLALCHEMY_DATABASE_URL` em [`app/database.py`](app/database.py).

## 🤝 Contribuição

1. Faça um fork do projeto
2. Crie uma branch para sua feature (`git checkout -b feature/AmazingFeature`)
3. Commit suas mudanças (`git commit -m 'Add some AmazingFeature'`)
4. Push para a branch (`git push origin feature/AmazingFeature`)
5. Abra um Pull Request

## 📝 Licença

Este projeto está sob a licença MIT. Veja o arquivo `LICENSE` para mais detalhes.

## 📞 Contato

- GitHub: [@horizonNEvent](https://github.com/horizonNEvent)
- Projeto: [Encurtador-url](https://github.com/horizonNEvent/Encurtador-url)

---

⭐ Se este projeto foi útil para você, considere dar uma estrela no repositório!