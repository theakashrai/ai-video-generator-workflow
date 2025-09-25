"""Health check utilities for service monitoring"""

from __future__ import annotations

import asyncio
import logging
import os
import tempfile
from datetime import UTC, datetime
from pathlib import Path
from typing import Any

import asyncpg  # type: ignore
import redis.asyncio as redis
from fastapi import FastAPI, HTTPException

from src.shared.models.base import HealthCheckResponse, HealthStatus

logger = logging.getLogger(__name__)


def _create_health_result(
    status: HealthStatus,
    latency_ms: int | None = None,
    error: str | None = None,
    **extra_data: Any,
) -> dict[str, Any]:
    """Create standardized health check result"""
    result: dict[str, Any] = {
        "status": status.value,
        "timestamp": datetime.now(UTC).isoformat(),
    }

    if latency_ms is not None:
        result["latency_ms"] = latency_ms

    if error is not None:
        result["error"] = error

    result.update(extra_data)
    return result


async def check_database_health(database_url: str, timeout: int = 5) -> dict[str, Any]:
    """Check database connectivity and performance"""
    start_time = asyncio.get_event_loop().time()

    try:
        conn = await asyncio.wait_for(asyncpg.connect(database_url), timeout=timeout)

        # Test basic query
        await conn.fetchval("SELECT 1")

        # Calculate latency
        latency_ms = int((asyncio.get_event_loop().time() - start_time) * 1000)

        await conn.close()

        return _create_health_result(HealthStatus.HEALTHY, latency_ms=latency_ms)

    except asyncio.TimeoutError:
        return _create_health_result(
            HealthStatus.UNHEALTHY, error="Database connection timeout"
        )
    except Exception as e:
        logger.exception("Database health check failed")
        return _create_health_result(HealthStatus.UNHEALTHY, error=str(e))


async def check_redis_health(redis_url: str, timeout: int = 5) -> dict[str, Any]:
    """Check Redis connectivity and performance"""
    start_time = asyncio.get_event_loop().time()

    try:
        r = redis.from_url(redis_url, socket_timeout=timeout)

        # Test ping
        await asyncio.wait_for(r.ping(), timeout=timeout)

        # Test basic operations
        test_key = "health_check_test"
        await r.set(test_key, "test_value", ex=10)
        await r.get(test_key)
        await r.delete(test_key)

        # Calculate latency
        latency_ms = int((asyncio.get_event_loop().time() - start_time) * 1000)

        await r.close()

        return _create_health_result(HealthStatus.HEALTHY, latency_ms=latency_ms)

    except asyncio.TimeoutError:
        return _create_health_result(
            HealthStatus.UNHEALTHY, error="Redis connection timeout"
        )
    except Exception as e:
        logger.exception("Redis health check failed")
        return _create_health_result(HealthStatus.UNHEALTHY, error=str(e))


async def check_storage_health(storage_path: str) -> dict[str, Any]:
    """Check storage system availability"""

    try:
        storage_dir = Path(storage_path)
        storage_dir.mkdir(parents=True, exist_ok=True)

        # Test write/read operations
        with tempfile.NamedTemporaryFile(dir=storage_dir, delete=False) as tmp_file:
            test_data = b"health_check_test"
            tmp_file.write(test_data)
            tmp_file.flush()

            # Read back
            with open(tmp_file.name, "rb") as read_file:
                if read_file.read() != test_data:
                    raise Exception("Storage read/write verification failed")

            # Clean up
            os.unlink(tmp_file.name)

        # Check available space
        stat = os.statvfs(storage_dir)
        available_bytes = stat.f_bavail * stat.f_frsize

        return _create_health_result(
            HealthStatus.HEALTHY, available_space_mb=available_bytes // (1024 * 1024)
        )

    except Exception as e:
        logger.exception("Storage health check failed")
        return _create_health_result(HealthStatus.UNHEALTHY, error=str(e))


def setup_health_checks(app: FastAPI, config: Any) -> None:
    """Add health check endpoints to FastAPI app"""

    @app.get("/health", response_model=HealthCheckResponse)
    async def health_check() -> HealthCheckResponse:
        """Complete health check with all components"""

        # Run all health checks concurrently
        tasks = []

        if hasattr(config, "database_url"):
            tasks.append(check_database_health(config.database_url))

        if hasattr(config, "redis_url"):
            tasks.append(check_redis_health(config.redis_url))

        if hasattr(config, "storage_path"):
            tasks.append(check_storage_health(config.storage_path))

        # Execute all checks
        results = await asyncio.gather(*tasks, return_exceptions=True)

        # Build response
        checks: dict[str, dict[str, Any]] = {}
        overall_status = HealthStatus.HEALTHY

        if len(results) > 0 and hasattr(config, "database_url"):
            if isinstance(results[0], Exception):
                checks["database"] = {
                    "status": HealthStatus.UNHEALTHY.value,
                    "error": str(results[0]),
                    "timestamp": datetime.now(UTC).isoformat(),
                }
            else:
                checks["database"] = results[0]  # type: ignore

        if len(results) > 1 and hasattr(config, "redis_url"):
            if isinstance(results[1], Exception):
                checks["redis"] = {
                    "status": HealthStatus.UNHEALTHY.value,
                    "error": str(results[1]),
                    "timestamp": datetime.now(UTC).isoformat(),
                }
            else:
                checks["redis"] = results[1]  # type: ignore

        if len(results) > 2 and hasattr(config, "storage_path"):
            if isinstance(results[2], Exception):
                checks["storage"] = {
                    "status": HealthStatus.UNHEALTHY.value,
                    "error": str(results[2]),
                    "timestamp": datetime.now(UTC).isoformat(),
                }
            else:
                checks["storage"] = results[2]  # type: ignore

        # Determine overall status
        for check in checks.values():
            if (
                isinstance(check, dict)
                and check.get("status") == HealthStatus.UNHEALTHY.value
            ):
                overall_status = HealthStatus.UNHEALTHY
                break
            elif (
                isinstance(check, dict)
                and check.get("status") == HealthStatus.DEGRADED.value
            ):
                overall_status = HealthStatus.DEGRADED

        response = HealthCheckResponse(
            status=overall_status,
            checks=checks,
            timestamp=datetime.now(UTC),
            service_name=getattr(config, "service_name", "unknown"),
            version=getattr(config, "service_version", "0.1.0"),
        )

        # Return 503 if unhealthy
        if overall_status == HealthStatus.UNHEALTHY:
            raise HTTPException(status_code=503, detail=response.model_dump())

        return response

    @app.get("/health/ready")
    async def readiness_probe() -> dict[str, str]:
        """Kubernetes readiness probe endpoint"""
        return {"status": "ready"}

    @app.get("/health/live")
    async def liveness_probe() -> dict[str, str]:
        """Kubernetes liveness probe endpoint"""
        return {"status": "alive"}
