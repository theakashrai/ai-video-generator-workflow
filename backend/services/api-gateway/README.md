# API Gateway Service

API Gateway for the AI Video Generation microservices system.

## Features

- Request routing to microservices
- Health monitoring
- Rate limiting via Nginx
- Service discovery
- Authentication (future phases)

## Development

```bash
cd backend/services/api-gateway
uv sync
uv run uvicorn src.main:create_app --host 0.0.0.0 --port 8000 --factory --reload
```

## API Endpoints

- `GET /health/` - Health check
- `GET /services/status` - All services status
- `POST /api/v1/generate/video` - Start video generation (Phase 1 placeholder)
- `GET /api/v1/generate/video/{task_id}/status` - Check generation status

## Environment Variables

- `SERVICE_NAME` - Service name (default: api-gateway)
- `SERVICE_PORT` - Service port (default: 8000)
- `REDIS_URL` - Redis connection URL
- `DB_URL` - PostgreSQL connection URL