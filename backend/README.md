# AI Video Generator Backend

This is the backend service for the AI Video Generator microservices architecture.

## Architecture

The backend consists of 6 microservices:

- **API Gateway** (port 8000): Request routing and orchestration
- **Script Service** (port 8001): LLM-based script generation
- **TTS Service** (port 8002): Text-to-speech conversion
- **Image Service** (port 8003): Character image generation
- **Animation Service** (port 8004): Lip-sync animation
- **Video Service** (port 8005): Final video assembly

## Shared Components

All services use shared components from `src/shared/`:

- **Models**: Pydantic models for data validation
- **Config**: Configuration management with environment variables
- **Health**: Health check utilities
- **Middleware**: Logging and error handling
- **App Factory**: FastAPI application factory

## Development

```bash
# Install dependencies
poetry install

# Run tests
poetry run pytest

# Format code
poetry run black src/
poetry run ruff check src/ --fix

# Type checking
poetry run mypy src/
```
