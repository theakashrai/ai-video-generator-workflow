"""FastAPI application factory with shared configuration and middleware"""

from __future__ import annotations

import logging
from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager
from datetime import UTC, datetime
from typing import Any

from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException as StarletteHTTPException

from src.shared.config.base import BaseServiceConfig
from src.shared.health.checks import setup_health_checks
from src.shared.middleware.logging import LoggingMiddleware, setup_structured_logging
from src.shared.models.base import ErrorResponse

logger = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
    """Shared application lifespan management"""

    # Startup logic
    service_name = getattr(app.state, "service_name", "unknown")
    logger.info(f"Starting {service_name} service...")

    # Initialize any shared resources here
    # - Database connections
    # - Redis connections
    # - Model loading
    # - Background tasks

    yield

    # Shutdown logic
    logger.info(f"Shutting down {service_name} service...")

    # Cleanup shared resources here
    # - Close database connections
    # - Close Redis connections
    # - Stop background tasks


def create_app(
    title: str,
    description: str,
    version: str = "1.0.0",
    config: BaseServiceConfig | None = None,
    additional_middleware: list[Any] | None = None,
    debug: bool | None = None,
) -> FastAPI:
    """
    Factory function to create FastAPI applications with common configuration

    Args:
        title: Application title
        description: Application description
        version: Application version
        config: Service configuration (uses BaseServiceConfig if None)
        additional_middleware: List of additional middleware classes to add
        debug: Override debug mode (uses config.debug if None)

    Returns:
        Configured FastAPI application
    """

    # Use default config if none provided
    if config is None:
        config = BaseServiceConfig()

    # Determine debug mode
    if debug is None:
        debug = config.debug

    # Setup structured logging
    setup_structured_logging(
        log_level=config.log_level,
        log_format=config.log_format,
        service_name=title.lower().replace(" ", "_"),
    )

    # Create FastAPI app
    app = FastAPI(
        title=title,
        description=description,
        version=version,
        lifespan=lifespan,
        debug=debug,
        docs_url="/docs" if debug else None,
        redoc_url="/redoc" if debug else None,
        openapi_url="/openapi.json" if debug else None,
    )

    # Store service info in app state
    app.state.service_name = title
    app.state.service_version = version
    app.state.config = config

    # Add CORS middleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=config.cors_origins,
        allow_credentials=config.cors_allow_credentials,
        allow_methods=config.cors_allow_methods,
        allow_headers=config.cors_allow_headers,
    )

    # Add logging middleware
    app.add_middleware(
        LoggingMiddleware,
        logger_name=f"{title.lower().replace(' ', '_')}.requests",
        log_requests=True,
        log_responses=True,
        log_body=debug,  # Only log body in debug mode
        exclude_paths=[
            "/health",
            "/health/ready",
            "/health/live",
            "/metrics",
            "/favicon.ico",
        ],
    )

    # Add any service-specific middleware
    if additional_middleware:
        for middleware_class in additional_middleware:
            if isinstance(middleware_class, tuple):
                # Middleware with arguments: (class, *args, **kwargs)
                middleware_cls, *args = middleware_class
                if args and isinstance(args[-1], dict):
                    kwargs = args[-1]
                    args = args[:-1]
                else:
                    kwargs = {}
                app.add_middleware(middleware_cls, *args, **kwargs)
            else:
                # Simple middleware class
                app.add_middleware(middleware_class)

    # Setup health checks
    setup_health_checks(app, config)

    # Add global exception handlers
    setup_exception_handlers(app)

    logger.info(f"Created FastAPI app: {title} v{version}")

    return app


def setup_exception_handlers(app: FastAPI) -> None:
    """Setup global exception handlers"""

    @app.exception_handler(StarletteHTTPException)
    async def http_exception_handler(
        request: Request, exc: StarletteHTTPException
    ) -> JSONResponse:
        """Handle HTTP exceptions with consistent error format"""

        correlation_id = getattr(request.state, "correlation_id", None)

        error_message = (
            str(exc.detail) if not isinstance(exc.detail, str) else exc.detail
        )

        error_response = ErrorResponse(
            error_code=f"HTTP_{exc.status_code}",
            error_message=error_message,
            correlation_id=correlation_id,
            timestamp=datetime.now(UTC),
            details={
                "status_code": exc.status_code,
                "path": request.url.path,
                "method": request.method,
            },
        )

        return JSONResponse(
            status_code=exc.status_code, content=error_response.model_dump(mode="json")
        )

    @app.exception_handler(Exception)
    async def general_exception_handler(
        request: Request, exc: Exception
    ) -> JSONResponse:
        """Handle general exceptions with consistent error format"""

        correlation_id = getattr(request.state, "correlation_id", None)

        logger.exception(
            "Unhandled exception occurred",
            extra={
                "correlation_id": correlation_id,
                "path": request.url.path,
                "method": request.method,
                "exception_type": type(exc).__name__,
            },
        )

        error_response = ErrorResponse(
            error_code="INTERNAL_SERVER_ERROR",
            error_message="An internal server error occurred",
            correlation_id=correlation_id,
            timestamp=datetime.now(UTC),
            details={
                "exception_type": type(exc).__name__,
                "path": request.url.path,
                "method": request.method,
            },
        )

        return JSONResponse(
            status_code=500, content=error_response.model_dump(mode="json")
        )
