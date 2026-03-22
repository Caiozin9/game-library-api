# 🎮 Game Library API

A RESTful API built with **FastAPI**, **SQLAlchemy**, and **SQLite** to manage a personal game library. Developed as a portfolio project while preparing for a Software Development Engineer Internship.

## 🚀 Tech Stack

- **Python** — main language
- **FastAPI** — web framework with automatic Swagger UI documentation
- **SQLAlchemy** — ORM for database interaction
- **SQLite** — lightweight local database (`games.db`)
- **Pydantic** — data validation and serialization
- **Uvicorn** — ASGI server

## 📁 Project Structure

```
game_library_api/
├── main.py              # App entry point, router registration
├── database.py          # Database engine and session setup
├── models.py            # SQLAlchemy models (Game table)
├── routes/
│   └── games.py         # API route handlers
├── schemas/
│   └── game.py          # Pydantic schemas for request/response
├── games.db             # SQLite database (auto-created on first run)
└── requirements.txt     # Project dependencies
```

## ⚙️ Setup & Installation

**1. Clone the repository**
```bash
git clone https://github.com/Caiozin9/game-library-api.git
cd game-library-api
```

**2. Create and activate a virtual environment**
```bash
python -m venv .venv

# Windows
.venv\Scripts\activate

# macOS / Linux
source .venv/bin/activate
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```

**4. Run the server**
```bash
uvicorn main:app --reload
```

The API will be available at `http://127.0.0.1:8000`.

## 📖 Interactive Documentation

FastAPI generates automatic documentation — no extra setup needed:

| Interface | URL |
|-----------|-----|
| Swagger UI | `http://127.0.0.1:8000/docs` |
| ReDoc | `http://127.0.0.1:8000/redoc` |

## 🗂️ Game Model

| Field | Type | Required | Default | Description |
|-------|------|----------|---------|-------------|
| `id` | integer | auto | — | Primary key |
| `name` | string | ✅ | — | Game title |
| `genre` | string | ✅ | — | e.g. RPG, FPS, Strategy |
| `platform` | string | ✅ | — | e.g. PC, PS5, Switch |
| `year` | integer | ❌ | null | Release year |
| `rating` | float | ❌ | null | Your rating (e.g. 8.5) |
| `status` | string | ❌ | `"want to play"` | Playing status |

## 🔌 API Endpoints

| Method | Endpoint | Description |
|--------|----------|-------------|
| `GET` | `/` | Health check |
| `POST` | `/games/` | Add a new game |

> More endpoints (GET, PUT, DELETE) are planned for future releases.

### Example Request — Add a game

```bash
curl -X POST "http://127.0.0.1:8000/games/" \
  -H "Content-Type: application/json" \
  -d '{
    "name": "Elden Ring",
    "genre": "RPG",
    "platform": "PC",
    "year": 2022,
    "rating": 9.5,
    "status": "completed"
  }'
```

### Example Response

```json
{
  "id": 1,
  "name": "Elden Ring",
  "genre": "RPG",
  "platform": "PC",
  "year": 2022,
  "rating": 9.5,
  "status": "completed"
}
```

## 🗺️ Roadmap

- [x] Project structure with FastAPI + SQLAlchemy + SQLite
- [x] POST `/games/` — create a game
- [ ] GET `/games/` — list all games
- [ ] GET `/games/{id}` — get a specific game
- [ ] PUT `/games/{id}` — update a game
- [ ] DELETE `/games/{id}` — delete a game
- [ ] Filter by genre, platform, or status

## 👤 Author

**Caio de Oliveira Martins**  
Software Engineering student | Back-end & Full Stack Developer  
[GitHub](https://github.com/Caiozin9) · [LinkedIn](www.linkedin.com/in/caio-oliveira-036b1725b) · caioo.oliver4@gmail.com
