"""Shared utilities for AI Video Generation services."""
from __future__ import annotations

import asyncio
import logging
import time
from contextlib import asynccontextmanager
from typing import Any, AsyncGenerator, Dict, Optional

import httpx
import structlog
from redis import Redis
from sqlalchemy import create_engine
from sqlalchemy.ext.asyncio import AsyncSession, create_async_engine
from sqlalchemy.orm import sessionmaker


def setup_logging(service_name: str, level: str = "INFO") -> None:
    """Set up structured logging for a service."""
    structlog.configure(
        processors=[
            structlog.stdlib.filter_by_level,
            structlog.stdlib.add_logger_name,
            structlog.stdlib.add_log_level,
            structlog.stdlib.PositionalArgumentsFormatter(),
            structlog.processors.TimeStamper(fmt="iso"),
            structlog.processors.StackInfoRenderer(),
            structlog.dev.ConsoleRenderer()
        ],
        context_class=dict,
        logger_factory=structlog.stdlib.LoggerFactory(),
        wrapper_class=structlog.stdlib.BoundLogger,
        cache_logger_on_first_use=True,
    )
    
    logging.basicConfig(
        format="%(message)s",
        level=getattr(logging, level.upper()),
    )
    
    logger = structlog.get_logger()
    logger.info("Logging configured", service=service_name, level=level)


class TimingContextManager:
    """Context manager for timing operations."""
    
    def __init__(self, operation_name: str, logger: Optional[Any] = None):
        self.operation_name = operation_name
        self.logger = logger or structlog.get_logger()
        self.start_time: Optional[float] = None
        self.duration: Optional[float] = None
    
    def __enter__(self) -> TimingContextManager:
        self.start_time = time.time()
        self.logger.info(f"Starting {self.operation_name}")
        return self
    
    def __exit__(self, exc_type, exc_val, exc_tb) -> None:
        end_time = time.time()
        self.duration = end_time - (self.start_time or 0)
        
        if exc_type is None:
            self.logger.info(
                f"Completed {self.operation_name}",
                duration_seconds=self.duration
            )
        else:
            self.logger.error(
                f"Failed {self.operation_name}",
                duration_seconds=self.duration,
                error=str(exc_val)
            )


@asynccontextmanager
async def async_timing(operation_name: str, logger: Optional[Any] = None) -> AsyncGenerator[TimingContextManager, None]:
    """Async context manager for timing operations."""
    logger = logger or structlog.get_logger()
    start_time = time.time()
    logger.info(f"Starting {operation_name}")
    
    try:
        timer = TimingContextManager(operation_name, logger)
        timer.start_time = start_time
        yield timer
    finally:
        end_time = time.time()
        duration = end_time - start_time
        logger.info(f"Completed {operation_name}", duration_seconds=duration)


class ServiceClient:
    """HTTP client for inter-service communication."""
    
    def __init__(self, base_url: str, timeout: float = 30.0):
        self.base_url = base_url.rstrip('/')
        self.timeout = timeout
        self.logger = structlog.get_logger()
    
    async def get(self, endpoint: str, params: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Make GET request to service endpoint."""
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            response = await client.get(url, params=params)
            response.raise_for_status()
            return response.json()
    
    async def post(self, endpoint: str, data: Optional[Dict[str, Any]] = None) -> Dict[str, Any]:
        """Make POST request to service endpoint."""
        url = f"{self.base_url}/{endpoint.lstrip('/')}"
        
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            response = await client.post(url, json=data)
            response.raise_for_status()
            return response.json()
    
    async def health_check(self) -> bool:
        """Check if service is healthy."""
        try:
            await self.get("/health")
            return True
        except Exception as e:
            self.logger.warning("Service health check failed", service=self.base_url, error=str(e))
            return False


class RedisClient:
    """Redis client wrapper with common operations."""
    
    def __init__(self, redis_url: str):
        self.redis = Redis.from_url(redis_url, decode_responses=True)
        self.logger = structlog.get_logger()
    
    async def set_with_expiry(self, key: str, value: str, expiry_seconds: int = 3600) -> bool:
        """Set key with expiry time."""
        try:
            result = self.redis.setex(key, expiry_seconds, value)
            return bool(result)
        except Exception as e:
            self.logger.error("Redis set failed", key=key, error=str(e))
            return False
    
    async def get(self, key: str) -> Optional[str]:
        """Get value by key."""
        try:
            return self.redis.get(key)
        except Exception as e:
            self.logger.error("Redis get failed", key=key, error=str(e))
            return None
    
    async def delete(self, key: str) -> bool:
        """Delete key."""
        try:
            result = self.redis.delete(key)
            return bool(result)
        except Exception as e:
            self.logger.error("Redis delete failed", key=key, error=str(e))
            return False
    
    async def health_check(self) -> bool:
        """Check Redis connection health."""
        try:
            self.redis.ping()
            return True
        except Exception as e:
            self.logger.error("Redis health check failed", error=str(e))
            return False


def retry_with_backoff(max_retries: int = 3, backoff_factor: float = 1.0):
    """Decorator for retrying functions with exponential backoff."""
    def decorator(func):
        async def wrapper(*args, **kwargs):
            logger = structlog.get_logger()
            
            for attempt in range(max_retries):
                try:
                    if asyncio.iscoroutinefunction(func):
                        return await func(*args, **kwargs)
                    else:
                        return func(*args, **kwargs)
                except Exception as e:
                    if attempt == max_retries - 1:
                        logger.error(
                            "Function failed after max retries",
                            function=func.__name__,
                            attempts=max_retries,
                            error=str(e)
                        )
                        raise
                    
                    wait_time = backoff_factor * (2 ** attempt)
                    logger.warning(
                        "Function failed, retrying",
                        function=func.__name__,
                        attempt=attempt + 1,
                        max_retries=max_retries,
                        wait_seconds=wait_time,
                        error=str(e)
                    )
                    
                    await asyncio.sleep(wait_time)
            
        return wrapper
    return decorator


def validate_file_size(file_size: int, max_size_mb: int = 100) -> bool:
    """Validate file size is within limits."""
    max_bytes = max_size_mb * 1024 * 1024
    return file_size <= max_bytes


def validate_url(url: str) -> bool:
    """Basic URL validation."""
    return url.startswith(('http://', 'https://')) and len(url) > 8


def safe_filename(filename: str) -> str:
    """Generate safe filename by removing/replacing unsafe characters."""
    import re

    # Remove or replace unsafe characters
    safe_name = re.sub(r'[<>:"/\\|?*]', '_', filename)
    safe_name = re.sub(r'[\s]+', '_', safe_name)
    safe_name = safe_name.strip('._')
    
    # Limit length
    if len(safe_name) > 100:
        name, ext = safe_name.rsplit('.', 1) if '.' in safe_name else (safe_name, '')
        safe_name = f"{name[:95]}.{ext}" if ext else name[:100]
    
    return safe_name or "unnamed_file"