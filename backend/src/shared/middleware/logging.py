"""Logging middleware for request/response tracking and correlation IDs"""

from __future__ import annotations

import json
import logging
import time
import uuid
from collections.abc import Callable

from fastapi import Request, Response
from starlette.middleware.base import BaseHTTPMiddleware
from starlette.types import ASGIApp

logger = logging.getLogger(__name__)


class LoggingMiddleware(BaseHTTPMiddleware):
    """Middleware for structured logging with correlation IDs"""

    def __init__(
        self,
        app: ASGIApp,
        logger_name: str = __name__,
        log_requests: bool = True,
        log_responses: bool = True,
        log_body: bool = False,
        exclude_paths: list[str] | None = None,
    ) -> None:
        super().__init__(app)
        self.logger = logging.getLogger(logger_name)
        self.log_requests = log_requests
        self.log_responses = log_responses
        self.log_body = log_body
        self.exclude_paths = exclude_paths or ["/health", "/metrics", "/favicon.ico"]

    async def dispatch(self, request: Request, call_next: Callable) -> Response:
        """Process request with logging and correlation ID"""

        # Skip logging for excluded paths
        if request.url.path in self.exclude_paths:
            return await call_next(request)

        # Generate or extract correlation ID
        correlation_id = self._get_correlation_id(request)
        request.state.correlation_id = correlation_id

        # Start timing
        start_time = time.time()

        # Log request
        if self.log_requests:
            await self._log_request(request, correlation_id)

        # Process request
        try:
            response = await call_next(request)
        except Exception as e:
            # Log exception
            process_time = time.time() - start_time
            await self._log_exception(request, e, correlation_id, process_time)
            raise

        # Calculate processing time
        process_time = time.time() - start_time

        # Add correlation ID to response headers
        response.headers["X-Correlation-ID"] = correlation_id
        response.headers["X-Process-Time"] = f"{process_time:.4f}"

        # Log response
        if self.log_responses:
            await self._log_response(request, response, correlation_id, process_time)

        return response

    def _get_correlation_id(self, request: Request) -> str:
        """Extract or generate correlation ID"""
        # Try to get from headers
        correlation_id = request.headers.get("X-Correlation-ID")
        if correlation_id:
            return correlation_id

        # Try to get from query parameters
        correlation_id = request.query_params.get("correlation_id")
        if correlation_id:
            return correlation_id

        # Generate new one
        return str(uuid.uuid4())

    async def _log_request(self, request: Request, correlation_id: str) -> None:
        """Log incoming request details"""

        # Get client info
        client_host = "unknown"
        if request.client:
            client_host = request.client.host

        # Build log data
        log_data = {
            "event": "request_started",
            "correlation_id": correlation_id,
            "method": request.method,
            "url": str(request.url),
            "path": request.url.path,
            "query_params": dict(request.query_params),
            "headers": dict(request.headers),
            "client_host": client_host,
            "user_agent": request.headers.get("user-agent", "unknown"),
        }

        # Log request body if enabled (be careful with sensitive data)
        if self.log_body and request.method in ["POST", "PUT", "PATCH"]:
            try:
                # This consumes the stream, need to be careful
                body = await request.body()
                if body:
                    # Try to parse as JSON, fallback to string
                    try:
                        log_data["body"] = json.loads(body.decode("utf-8"))
                    except (json.JSONDecodeError, UnicodeDecodeError):
                        log_data["body"] = body.decode("utf-8", errors="replace")
            except Exception as e:
                log_data["body_error"] = str(e)

        self.logger.info("Request started", extra=log_data)

    async def _log_response(
        self,
        request: Request,
        response: Response,
        correlation_id: str,
        process_time: float,
    ) -> None:
        """Log response details"""

        log_data = {
            "event": "request_completed",
            "correlation_id": correlation_id,
            "method": request.method,
            "path": request.url.path,
            "status_code": response.status_code,
            "process_time": process_time,
            "response_headers": dict(response.headers),
        }

        # Determine log level based on status code
        if response.status_code >= 500:
            self.logger.error("Request completed with server error", extra=log_data)
        elif response.status_code >= 400:
            self.logger.warning("Request completed with client error", extra=log_data)
        else:
            self.logger.info("Request completed successfully", extra=log_data)

    async def _log_exception(
        self,
        request: Request,
        exception: Exception,
        correlation_id: str,
        process_time: float,
    ) -> None:
        """Log unhandled exceptions"""

        log_data = {
            "event": "request_failed",
            "correlation_id": correlation_id,
            "method": request.method,
            "path": request.url.path,
            "process_time": process_time,
            "exception_type": type(exception).__name__,
            "exception_message": str(exception),
        }

        self.logger.exception("Request failed with unhandled exception", extra=log_data)


def setup_structured_logging(
    log_level: str = "INFO", log_format: str = "json", service_name: str = "unknown"
) -> None:
    """Configure structured logging for the application"""

    # Create root logger
    root_logger = logging.getLogger()
    root_logger.setLevel(getattr(logging, log_level.upper()))

    # Remove existing handlers
    for handler in root_logger.handlers[:]:
        root_logger.removeHandler(handler)

    # Create console handler
    console_handler = logging.StreamHandler()

    if log_format.lower() == "json":
        # JSON formatter for structured logging
        formatter = StructuredFormatter(service_name=service_name)
    else:
        # Standard formatter
        formatter = logging.Formatter(
            "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
        )

    console_handler.setFormatter(formatter)
    root_logger.addHandler(console_handler)

    # Set specific logger levels
    logging.getLogger("uvicorn").setLevel(logging.WARNING)
    logging.getLogger("uvicorn.access").setLevel(logging.WARNING)
    logging.getLogger("fastapi").setLevel(logging.INFO)


class StructuredFormatter(logging.Formatter):
    """JSON formatter for structured logging"""

    def __init__(self, service_name: str = "unknown") -> None:
        super().__init__()
        self.service_name = service_name

    def format(self, record: logging.LogRecord) -> str:
        """Format log record as JSON"""

        # Base log data
        log_data = {
            "timestamp": self.formatTime(record, "%Y-%m-%dT%H:%M:%S.%fZ"),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
            "service": self.service_name,
        }

        # Add extra fields if present
        if hasattr(record, "__dict__"):
            for key, value in record.__dict__.items():
                if key not in [
                    "name",
                    "msg",
                    "args",
                    "levelname",
                    "levelno",
                    "pathname",
                    "filename",
                    "module",
                    "exc_info",
                    "exc_text",
                    "stack_info",
                    "lineno",
                    "funcName",
                    "created",
                    "msecs",
                    "relativeCreated",
                    "thread",
                    "threadName",
                    "processName",
                    "process",
                    "getMessage",
                ]:
                    log_data[key] = value

        # Add exception info if present
        if record.exc_info:
            log_data["exception"] = self.formatException(record.exc_info)

        return json.dumps(log_data, default=str)
