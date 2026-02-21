# Kabushiki Demo Trade MVP (moomoo)

moomoo OpenAPI (OpenD) with a minimal architecture:

- React frontend
- FastAPI backend
- Celery worker + Redis queue
- MySQL persistence
- Nginx reverse proxy
- OpenD gateway

## Services

- `frontend`: `http://localhost:5173`
- `api`: `http://localhost:8000`
- `nginx`: `http://localhost`
- `mysql`: `localhost:3306`
- `redis`: `localhost:6379`
- `opend`: `localhost:11111`

## Quickstart

1. Create env file:

```bash
cp .env.example .env
```

2. Run stack:

```bash
docker compose -f infra/docker-compose.yml --env-file .env up --build
```

3. Open app:

- `http://localhost`

## Implemented MVP endpoints

- `POST /auth/login`
- `GET /trade/accounts`
- `POST /strategies`
- `GET /strategies`
- `POST /strategies/{id}/start`
- `POST /strategies/{id}/stop`
- `POST /trade/orders`
- `GET /trade/orders`
- `GET /trade/positions`
- `GET /ws/live` (WebSocket heartbeat)

## Notes

- Current `MoomooClient` is a safe stub for local development.
- Replace `app/api/services/moomoo_client.py` internals with official OpenD/futu-api integration.
- Risk controls are minimal (`quantity > 0`, max quantity cap). Extend before real money use.
