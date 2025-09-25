"""Main application entry point for the AI Video Generator backend."""

from __future__ import annotations

from fastapi import FastAPI

from src.shared.app_factory import create_app as create_fastapi_app
from src.shared.config.base import BaseServiceConfig


def create_app() -> FastAPI:
    """Create the main FastAPI application instance."""
    config = BaseServiceConfig()

    app = create_fastapi_app(
        title="AI Video Generator Backend",
        description="Main backend service for AI video generation with microservices architecture",
        version="0.1.0",
        config=config,
        debug=config.debug,
    )

    # TODO: Add service routers when implemented
    # app.include_router(api_gateway_router, prefix="/api/v1")

    return app


# For development with uvicorn
if __name__ == "__main__":
    import uvicorn

    config = BaseServiceConfig()
    app = create_app()

    uvicorn.run(
        app,
        host=config.api_host,
        port=config.api_port,
        reload=config.api_reload,
        workers=config.api_workers,
    )
