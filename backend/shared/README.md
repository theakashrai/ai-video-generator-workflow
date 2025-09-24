# AI Video Generation - Shared Components

This package contains shared utilities, models, and configuration used across all microservices in the AI Video Generation system.

## Components

- **Models**: Pydantic models for requests, responses, and data structures
- **Utils**: Common utility functions and helpers
- **Config**: Shared configuration and settings

## Installation

```bash
uv sync
```

## Usage

```python
from ai_video_shared.models import VideoGenerationRequest, TaskStatus
from ai_video_shared.utils import setup_logging
from ai_video_shared.config import get_settings
```