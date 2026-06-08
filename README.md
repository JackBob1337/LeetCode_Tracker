# LeetCode Tracker API

A small FastAPI project that syncs your LeetCode problem data into a local PostgreSQL database and exposes simple API endpoints.

## Features

- Fetches your LeetCode problems via GraphQL.
- Parses and stores problem data in PostgreSQL.
- Returns all synced problems.
- Returns aggregated stats (total, solved, attempted, difficulty split).

## Tech Stack

- Python
- FastAPI
- SQLAlchemy
- PostgreSQL (`psycopg2-binary`)
- httpx
- python-dotenv

## Project Structure

- `main.py` - FastAPI app entry point and router registration.
- `routers.py` - API endpoints.
- `db.py` - SQLAlchemy model, DB connection, and save logic.
- `leetcode.py` - LeetCode request and parsing logic.
- `sync.py` - Sync workflow.
- `models.py` - Pydantic response model.

## Requirements

- Python 3.10+
- PostgreSQL

## Installation

1. Clone the repository.
2. Create and activate a virtual environment.
3. Install dependencies:

```bash
pip install -r requirements.txt
```

## Environment Variables

Create a `.env` file in the project root:

```env
DATABASE_URL=postgresql://user:password@localhost:5432/leetcode_tracker
LEETCODE_SESSION=your_leetcode_session
csrftoken=your_csrf_token
```

Notes:

- `DATABASE_URL`: PostgreSQL connection string.
- `LEETCODE_SESSION` and `csrftoken`: cookies from your authenticated LeetCode session.

## Run the Server

```bash
uvicorn main:app --reload
```

Default URL: `http://127.0.0.1:8000`

Swagger UI: `http://127.0.0.1:8000/docs`

## API Endpoints

### `GET /questions/`

Returns all problems from the local database.

### `POST /questions/sync`

Runs LeetCode sync and saves data into the database.

Example response:

```json
{
  "message": "synced"
}
```

### `GET /questions/stats`

Returns aggregated statistics.

Example response:

```json
{
  "total": 120,
  "solved": 80,
  "attempted": 20,
  "easy": 40,
  "medium": 55,
  "hard": 25
}
```

## Implementation Notes

- The `questions` table is created automatically on startup via `Base.metadata.create_all`.
- Database writes use `merge`, so existing rows are updated.
- Current sync fetches the first 50 problems (`limit: 50`).

## Possible Improvements

- Add pagination for problem list.
- Add filtering by status and difficulty.
- Add robust error handling for LeetCode API failures.
- Add tests (`pytest`).
