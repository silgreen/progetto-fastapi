# 🚀 FastAPI User Management API

A RESTful API built with **FastAPI** and **Python**, demonstrating clean layered architecture, input validation with Pydantic, and a full test suite with pytest.

This project was built as part of an AI-augmented development learning path, using local LLMs (Ollama) and Continue.dev to assist with code generation, refactoring, and test writing.

---

## 🛠️ Tech Stack

| Layer | Technology |
|---|---|
| Framework | FastAPI |
| Validation | Pydantic v2 |
| Testing | pytest + httpx |
| Server | Uvicorn |
| Language | Python 3.12 |

---

## 📁 Project Structure

```
progetto-fastapi/
├── main.py          # Endpoints (equivalent to @RestController in Spring)
├── service.py       # Business logic (equivalent to @Service)
├── repository.py    # In-memory data layer (equivalent to @Repository)
├── models.py        # Pydantic request/response models
├── test_main.py     # Full test suite
└── requirements.txt
```

---

## ⚙️ Prerequisites

- Python 3.10+
- pip

---

## 📦 Installation

```bash
# Clone the repository
git clone https://github.com/silgreen/progetto-fastapi.git
cd progetto-fastapi

# Create and activate virtual environment
python3 -m venv .venv
source .venv/bin/activate  # On Windows: .venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

---

## ▶️ Running the Server

```bash
uvicorn main:app --reload
```

The API will be available at `http://localhost:8000`.

Interactive Swagger documentation: `http://localhost:8000/docs`

---

## 📡 API Endpoints

### `GET /`
Health check.

```bash
curl http://localhost:8000/
```
```json
{"messaggio": "API funzionante"}
```

---

### `POST /utenti`
Create a new user.

```bash
curl -X POST http://localhost:8000/utenti \
  -H "Content-Type: application/json" \
  -d '{"nome": "Mario", "età": 30, "email": "mario@example.com"}'
```
```json
{
  "id": 1,
  "nome": "Mario",
  "età": 30,
  "email": "mario@example.com",
  "messaggio": "Utente Mario inserito correttamente!"
}
```

---

### `GET /utenti/{id}`
Retrieve a user by ID.

```bash
curl http://localhost:8000/utenti/1
```
```json
{
  "id": 1,
  "nome": "Mario",
  "età": 30,
  "email": "mario@example.com",
  "messaggio": "OK!"
}
```

---

### `DELETE /utenti/{id}`
Delete a user by ID.

```bash
curl -X DELETE http://localhost:8000/utenti/1
```
```json
{"messaggio": "Utente eliminato correttamente!"}
```

---

## ✅ Running Tests

```bash
pytest test_main.py -v
```

The test suite covers:
- Happy path for all endpoints
- Pydantic validation (missing required fields → 422)
- Not found cases (→ 404)

---

## 🤖 AI-Augmented Development

This project was developed using an AI-assisted workflow:

- **Continue.dev** inside VSCode for inline code suggestions and refactoring
- **Ollama** (local LLM) for code generation and test scaffolding
- Prompts were used to generate the initial test suite and drive the layered refactoring

The goal was to demonstrate how AI tools integrate into a real development workflow — not as a replacement for understanding, but as a productivity multiplier.

---

## 📄 License

MIT
