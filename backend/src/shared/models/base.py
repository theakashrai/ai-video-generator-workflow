"""Base models used across all services"""

from __future__ import annotations

from datetime import datetime
from enum import Enum
from typing import Any
from uuid import UUID

from pydantic import BaseModel, Field, field_serializer


class TaskStatus(str, Enum):
    """Status of an asynchronous task"""

    PENDING = "pending"
    PROCESSING = "processing"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"


class ServiceResponse(BaseModel):
    """Standard response format for all service endpoints"""

    task_id: UUID = Field(description="Unique identifier for the task")
    status: TaskStatus = Field(description="Current status of the task")
    result_url: str | None = Field(
        default=None, description="URL to retrieve the result when completed"
    )
    error_message: str | None = Field(
        default=None, description="Error message if task failed"
    )
    metadata: dict[str, Any] = Field(
        default_factory=dict, description="Additional task-specific metadata"
    )
    created_at: datetime = Field(description="When the task was created")
    updated_at: datetime | None = Field(
        default=None, description="When the task was last updated"
    )

    @field_serializer("created_at", "updated_at", when_used="json")
    def serialize_dt(self, dt: datetime | None) -> str | None:
        return dt.isoformat() if dt else None

    @field_serializer("task_id", when_used="json")
    def serialize_uuid(self, uuid: UUID) -> str:
        return str(uuid)


class HealthStatus(str, Enum):
    """Health status values"""

    HEALTHY = "healthy"
    UNHEALTHY = "unhealthy"
    DEGRADED = "degraded"


class HealthCheckResponse(BaseModel):
    """Standard health check response format"""

    status: HealthStatus = Field(description="Overall health status")
    checks: dict[str, dict[str, Any]] = Field(
        description="Individual component health checks"
    )
    timestamp: datetime = Field(description="When the health check was performed")
    service_name: str | None = Field(
        default=None, description="Name of the service being checked"
    )
    version: str | None = Field(default=None, description="Service version")

    @field_serializer("timestamp", when_used="json")
    def serialize_dt(self, dt: datetime) -> str:
        return dt.isoformat()


class ErrorResponse(BaseModel):
    """Standard error response format"""

    error_code: str = Field(description="Machine-readable error code")
    error_message: str = Field(description="Human-readable error message")
    correlation_id: str | None = Field(
        default=None, description="Request correlation ID for tracing"
    )
    timestamp: datetime = Field(description="When the error occurred")
    details: dict[str, Any] | None = Field(
        default=None, description="Additional error details"
    )

    @field_serializer("timestamp", when_used="json")
    def serialize_dt(self, dt: datetime) -> str:
        return dt.isoformat()
