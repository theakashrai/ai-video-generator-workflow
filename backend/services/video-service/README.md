# video-service

video-service for the AI Video Generation microservices system.

## Features

- Health monitoring
- Basic service structure
- Ready for Phase 2+ implementation

## Development

```bash
cd backend/services/video-service
uv sync
uv run uvicorn src.main:create_app --host 0.0.0.0 --port 8005 --factory --reload
```

## API Endpoints

- `GET /health/` - Health check
- `GET /health/ready` - Readiness check
- `GET /health/live` - Liveness check

## Environment Variables

- `SERVICE_NAME` - Service name (default: video-service)
- `SERVICE_PORT` - Service port (default: 8005)
- `REDIS_URL` - Redis connection URL
