# crypto-portfolio

Track cryptocurrency portfolio

## Stack

- **Backend:** FastAPI (Python)
- **Frontend:** React
- **Deps:** fastapi, uvicorn, httpx, pydantic

## Setup

```bash
# Backend
cd backend
pip install -r requirements.txt
uvicorn main:app --reload --port 8000

# Frontend
cd frontend
npm install
npm start
```

## Docker

```bash
docker build -t crypto-portfolio .
docker run -p 8000:8000 crypto-portfolio
```
