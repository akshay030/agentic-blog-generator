# Agentic Blog Generator

An AI-powered blog generation application built with React, FastAPI, LangGraph, PostgreSQL, Groq, and Tavily. It provides authentication, AI-assisted research and writing, saved blog management, and a responsive browser interface.

## Features

- Register and sign in with JWT-based authentication
- Generate research-backed blogs from a topic
- Generate structured plans, research queries, citations, and final Markdown content
- View, create, and delete blogs
- Keep blogs private to the signed-in user
- Run the frontend and backend as separate development servers

## Tech Stack

### Frontend

- React 19
- Vite
- React Router
- Tailwind CSS
- Lucide React

### Backend

- Python 3.12+
- FastAPI
- SQLAlchemy with async PostgreSQL support
- Alembic
- LangGraph and LangChain
- Groq
- Tavily
- JWT authentication with Argon2 password hashing

## Project Structure

```text
Blog_agent/
|-- backend/
|   |-- src/backend/
|   |   |-- ai/          # LangGraph workflow, prompts, LLM, and research tools
|   |   |-- blog/        # Blog models, routes, schemas, and controllers
|   |   |-- user/        # Authentication models, routes, and security
|   |   |-- database.py
|   |   `-- main.py
|   |-- alembic/
|   `-- pyproject.toml
`-- frontend/
    |-- src/
    |   |-- components/
    |   |-- context/
    |   |-- pages/
    |   `-- services/
    `-- package.json
```

## Prerequisites

- Python 3.12 or newer
- [uv](https://docs.astral.sh/uv/)
- PostgreSQL
- Node.js 20 or newer
- Bun or npm
- A Groq API key
- A Tavily API key

## Environment Variables

Create `backend/.env` with the following variables:

```dotenv
DATABASE_URL=postgresql+asyncpg://postgres:password@localhost:5432/blog_agent
SECRET_KEY=replace-with-a-long-random-secret
GROQ_API_KEY=your-groq-api-key
TAVILY_API_KEY=your-tavily-api-key
CORS_ORIGINS=http://localhost:5173
```

Create `frontend/.env` only if the API runs somewhere other than `http://localhost:8000`:

```dotenv
VITE_API_URL=http://localhost:8000
```

## Setup

### 1. Configure PostgreSQL

Create a PostgreSQL database, for example `blog_agent`, and use it in `DATABASE_URL`.

Example URL format:

```text
postgresql+asyncpg://USERNAME:PASSWORD@HOST:PORT/DATABASE_NAME
```

### 2. Start the Backend

```powershell
cd backend
uv sync
uv run uvicorn backend.main:app --reload
```

The API will be available at:

- API: `http://localhost:8000`
- Swagger UI: `http://localhost:8000/docs`
- ReDoc: `http://localhost:8000/redoc`

### 3. Start the Frontend

Using Bun:

```powershell
cd frontend
bun install
bun run dev
```

Using npm:

```powershell
cd frontend
npm install
npm run dev
```

Open `http://localhost:5173`.

## Database Migrations

The application creates tables at startup for development. To manage the schema explicitly with Alembic:

```powershell
cd backend
uv run alembic upgrade head
```

Create a new migration after changing SQLAlchemy models:

```powershell
cd backend
uv run alembic revision --autogenerate -m "describe the change"
```

## API Routes

| Method | Endpoint | Description |
| --- | --- | --- |
| `POST` | `/auth/register` | Register a user |
| `POST` | `/auth/login` | Sign in and receive a JWT |
| `GET` | `/auth/me` | Get the authenticated user |
| `POST` | `/blogs` | Create a blog |
| `POST` | `/blogs/generate` | Generate a blog for the authenticated user |
| `GET` | `/blogs` | List the user's blogs |
| `GET` | `/blogs/{blog_id}` | Get one of the user's blogs |
| `DELETE` | `/blogs/{blog_id}` | Delete one of the user's blogs |

## Frontend Commands

Run these commands from `frontend/`:

```powershell
bun run dev       # Start the Vite development server
bun run build     # Create a production build
bun run lint      # Run the Oxlint linter
bun run preview   # Preview the production build
```

The same scripts are available with npm:

```powershell
npm run dev
npm run build
npm run lint
npm run preview
```
