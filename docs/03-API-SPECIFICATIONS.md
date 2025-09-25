# AI Video Generator - API Specifications

> **🔌 API Contract Reference**: Complete API specifications for all services. Use this when implementing endpoints and client integration.

## Overview

This document provides detailed API specifications for all services in the AI Video Generator system. Each service exposes REST endpoints following consistent patterns defined by shared Pydantic models.

## Common API Patterns

### Standard Response Format

All services use the shared `ServiceResponse` model:

```python
{
  "task_id": "uuid4-string",
  "status": "pending|processing|completed|failed",
  "result_url": "string|null",
  "error_message": "string|null",
  "metadata": {},
  "created_at": "datetime",
  "updated_at": "datetime|null"
}
```

### Health Check Format

All services implement `/health` endpoint:

```python
{
  "status": "healthy|unhealthy",
  "checks": {
    "database": {"status": "healthy", "latency_ms": 10},
    "redis": {"status": "healthy", "latency_ms": 5}
  },
  "timestamp": "datetime"
}
```

### Error Response Format

Standardized error responses:

```python
{
  "detail": {
    "error_code": "string",
    "error_message": "string",
    "correlation_id": "uuid4-string",
    "timestamp": "datetime"
  }
}
```

## API Gateway Service (Port 8000)

### Base URL: `http://localhost:8000`

### Video Generation Endpoints

#### POST `/api/v1/generate`

Start complete video generation workflow.

**Request Body:**
```python
{
  "prompt": "string",                    # Required: Content prompt
  "character_type": "string",            # Optional: "baby_politician", "animal_ceo", etc.
  "voice_style": "string",               # Optional: "angry", "passionate", "calm"
  "duration": 30,                        # Optional: Target duration in seconds
  "quality": "hd|fhd|4k",               # Optional: Output quality
  "background_type": "string",           # Optional: "podcast_studio", "office", etc.
  "output_format": "mp4|webm|mov"        # Optional: Output format
}
```

**Response:**
```python
{
  "task_id": "uuid4-string",
  "status": "pending",
  "result_url": null,
  "error_message": null,
  "metadata": {
    "estimated_completion_time": "datetime",
    "pipeline_stages": ["script", "tts", "image", "animation", "video"]
  },
  "created_at": "datetime",
  "updated_at": null
}
```

#### GET `/api/v1/status/{task_id}`

Check video generation progress.

**Response:**
```python
{
  "task_id": "uuid4-string",
  "status": "processing",
  "result_url": null,
  "error_message": null,
  "metadata": {
    "current_stage": "tts",
    "completed_stages": ["script"],
    "progress_percentage": 40,
    "estimated_remaining_time": "datetime"
  },
  "created_at": "datetime",
  "updated_at": "datetime"
}
```

#### GET `/api/v1/result/{task_id}`

Retrieve completed video.

**Response:**
```python
{
  "task_id": "uuid4-string",
  "status": "completed",
  "result_url": "/downloads/videos/uuid4-string.mp4",
  "error_message": null,
  "metadata": {
    "video_url": "string",
    "thumbnail_url": "string",
    "duration": 28.5,
    "file_size": 15728640,
    "resolution": "1920x1080",
    "format": "mp4",
    "generation_time": 142.5
  },
  "created_at": "datetime",
  "updated_at": "datetime"
}
```

#### DELETE `/api/v1/cancel/{task_id}`

Cancel video generation.

**Response:**
```python
{
  "task_id": "uuid4-string",
  "status": "cancelled",
  "result_url": null,
  "error_message": null,
  "metadata": {
    "cancelled_at": "datetime",
    "cancelled_stage": "image"
  },
  "created_at": "datetime",
  "updated_at": "datetime"
}
```

### System Endpoints

#### GET `/api/v1/services/status`

Get status of all services.

**Response:**
```python
{
  "services": {
    "script_service": {"status": "healthy", "url": "http://localhost:8001"},
    "tts_service": {"status": "healthy", "url": "http://localhost:8002"},
    "image_service": {"status": "healthy", "url": "http://localhost:8003"},
    "animation_service": {"status": "healthy", "url": "http://localhost:8004"},
    "video_service": {"status": "healthy", "url": "http://localhost:8005"}
  },
  "overall_status": "healthy",
  "timestamp": "datetime"
}
```

## Script Generation Service (Port 8001)

### Base URL: `http://localhost:8001`

#### POST `/api/v1/generate`

Generate script from prompt.

**Request Body:**
```python
{
  "prompt": "string",                    # Required: Content prompt
  "character_type": "baby_politician",   # Optional: Character type
  "max_duration": 30,                    # Optional: Target duration
  "tone": "angry|passionate|calm",       # Optional: Script tone
  "template": "string|null"              # Optional: Template name
}
```

**Response:**
```python
{
  "task_id": "uuid4-string",
  "status": "completed",
  "result_url": "/api/v1/results/uuid4-string",
  "error_message": null,
  "metadata": {
    "text": "Generated script content...",
    "character_type": "baby_politician",
    "voice_style": "angry_baby",
    "estimated_duration": 28.5,
    "word_count": 145,
    "sentences": 8,
    "template_used": "political_rant"
  },
  "created_at": "datetime",
  "updated_at": "datetime"
}
```

#### GET `/api/v1/results/{task_id}`

Get script generation result.

**Response:**
```python
{
  "task_id": "uuid4-string",
  "script_data": {
    "text": "Generated script content...",
    "metadata": {
      "character_type": "baby_politician",
      "estimated_duration": 28.5,
      "word_count": 145,
      "readability_score": 8.2,
      "sentiment": "negative"
    }
  }
}
```

#### GET `/api/v1/templates`

List available script templates.

**Response:**
```python
{
  "templates": [
    {
      "name": "political_rant",
      "description": "Angry political commentary",
      "character_types": ["baby_politician"],
      "estimated_duration": "20-40 seconds"
    },
    {
      "name": "ceo_meeting",
      "description": "Corporate boardroom discussion",
      "character_types": ["animal_ceo"],
      "estimated_duration": "30-60 seconds"
    }
  ]
}
```

## Text-to-Speech Service (Port 8002)

### Base URL: `http://localhost:8002`

#### POST `/api/v1/generate`

Generate audio from text.

**Request Body:**
```python
{
  "text": "string",                       # Required: Text to synthesize
  "voice_style": "angry_baby",          # Optional: Voice profile
  "speed": 1.0,                        # Optional: Speech speed (0.5-2.0)
  "pitch": 0.0,                        # Optional: Pitch adjustment (-1.0 to 1.0)
  "emotion": "angry|happy|neutral",     # Optional: Emotional tone
  "output_format": "wav|mp3|ogg"       # Optional: Audio format
}
```

**Response:**
```python
{
  "task_id": "uuid4-string",
  "status": "completed",
  "result_url": "/api/v1/results/uuid4-string",
  "error_message": null,
  "metadata": {
    "audio_url": "/downloads/audio/uuid4-string.wav",
    "duration": 28.5,
    "sample_rate": 44100,
    "voice_profile": "angry_baby",
    "file_size": 2457600,
    "format": "wav"
  },
  "created_at": "datetime",
  "updated_at": "datetime"
}
```

#### GET `/api/v1/voices`

List available voice profiles.

**Response:**
```python
{
  "voices": [
    {
      "name": "angry_baby",
      "description": "Child-like voice with angry tone",
      "language": "en-US",
      "gender": "neutral",
      "sample_url": "/samples/angry_baby.wav"
    },
    {
      "name": "corporate_exec",
      "description": "Professional adult voice",
      "language": "en-US",
      "gender": "male",
      "sample_url": "/samples/corporate_exec.wav"
    }
  ]
}
```

#### POST `/api/v1/clone`

Create custom voice from sample (if voice cloning enabled).

**Request Body:**
```python
{
  "name": "string",                     # Voice profile name
  "sample_audio": "base64-encoded-audio", # Audio sample
  "description": "string"               # Optional description
}
```

## Image Generation Service (Port 8003)

### Base URL: `http://localhost:8003`

#### POST `/api/v1/generate`

Generate character image.

**Request Body:**
```python
{
  "character_type": "baby_politician",   # Required: Character type
  "description": "string",               # Optional: Additional description
  "style": "realistic|cartoon|anime",    # Optional: Art style
  "background": "podcast_studio",        # Optional: Background type
  "resolution": "1024x1024",            # Optional: Image resolution
  "seed": 42                            # Optional: Random seed for consistency
}
```

**Response:**
```python
{
  "task_id": "uuid4-string",
  "status": "completed",
  "result_url": "/api/v1/results/uuid4-string",
  "error_message": null,
  "metadata": {
    "image_url": "/downloads/images/uuid4-string.png",
    "dimensions": [1024, 1024],
    "character_id": "baby_politician_001",
    "background_type": "podcast_studio",
    "style": "realistic",
    "seed": 42,
    "file_size": 1048576
  },
  "created_at": "datetime",
  "updated_at": "datetime"
}
```

#### GET `/api/v1/characters`

List available character types.

**Response:**
```python
{
  "characters": [
    {
      "type": "baby_politician",
      "description": "Infant in business attire",
      "variants": ["angry", "serious", "passionate"],
      "sample_image": "/samples/baby_politician.png"
    },
    {
      "type": "animal_ceo",
      "description": "Animal in business suit",
      "variants": ["lion", "bear", "eagle"],
      "sample_image": "/samples/animal_ceo.png"
    }
  ]
}
```

## Animation Service (Port 8004)

### Base URL: `http://localhost:8004`

#### POST `/api/v1/animate`

Generate lip-sync animation.

**Request Body:**
```python
{
  "image_url": "string",                # Required: Character image URL
  "audio_url": "string",                # Required: Audio file URL
  "expression": "angry|happy|neutral",  # Optional: Facial expression
  "head_movement": "subtle|moderate|dynamic", # Optional: Head movement intensity
  "fps": 24,                           # Optional: Animation frame rate
  "resolution": "1920x1080"            # Optional: Output resolution
}
```

**Response:**
```python
{
  "task_id": "uuid4-string",
  "status": "completed",
  "result_url": "/api/v1/results/uuid4-string",
  "error_message": null,
  "metadata": {
    "video_url": "/downloads/animations/uuid4-string.mp4",
    "frame_count": 720,
    "fps": 24,
    "duration": 30.0,
    "resolution": "1920x1080",
    "expression": "angry",
    "sync_quality": 0.95,
    "file_size": 5242880
  },
  "created_at": "datetime",
  "updated_at": "datetime"
}
```

#### GET `/api/v1/expressions`

List available facial expressions.

**Response:**
```python
{
  "expressions": [
    {
      "name": "angry",
      "description": "Angry/frustrated expression",
      "intensity": "high"
    },
    {
      "name": "passionate",
      "description": "Enthusiastic speaking expression",
      "intensity": "medium"
    }
  ]
}
```

## Video Assembly Service (Port 8005)

### Base URL: `http://localhost:8005`

#### POST `/api/v1/compose`

Compose final video from components.

**Request Body:**
```python
{
  "animation_url": "string",            # Required: Animation video URL
  "audio_url": "string",                # Required: Audio file URL
  "background_music": "string|null",    # Optional: Background music URL
  "effects": ["color_grading", "noise_reduction"], # Optional: Post-processing effects
  "output_format": "mp4|webm|mov",      # Optional: Output format
  "quality": "hd|fhd|4k",              # Optional: Output quality
  "platform": "tiktok|instagram|youtube" # Optional: Platform optimization
}
```

**Response:**
```python
{
  "task_id": "uuid4-string",
  "status": "completed",
  "result_url": "/api/v1/results/uuid4-string",
  "error_message": null,
  "metadata": {
    "video_url": "/downloads/videos/uuid4-string.mp4",
    "thumbnail_url": "/downloads/thumbnails/uuid4-string.jpg",
    "duration": 30.0,
    "file_size": 15728640,
    "resolution": "1920x1080",
    "format": "mp4",
    "bitrate": 4000000,
    "platform_optimized": "tiktok",
    "effects_applied": ["color_grading", "noise_reduction"]
  },
  "created_at": "datetime",
  "updated_at": "datetime"
}
```

#### GET `/api/v1/effects`

List available post-processing effects.

**Response:**
```python
{
  "effects": [
    {
      "name": "color_grading",
      "description": "Professional color correction",
      "processing_time": "5-10 seconds"
    },
    {
      "name": "noise_reduction",
      "description": "Audio and video noise reduction",
      "processing_time": "10-15 seconds"
    }
  ]
}
```

## WebSocket APIs

### Real-time Progress Updates

All services support WebSocket connections for real-time progress updates.

#### Connect: `ws://localhost:8000/ws/progress/{task_id}`

**Message Format:**
```python
{
  "task_id": "uuid4-string",
  "stage": "tts",
  "status": "processing",
  "progress": 65,
  "message": "Generating audio with baby voice profile...",
  "timestamp": "datetime"
}
```

## Rate Limiting

All services implement rate limiting:

- **Default**: 100 requests per minute per IP
- **Video Generation**: 5 concurrent generations per user
- **Heavy Operations**: 10 requests per minute per IP

Rate limit headers:
```
X-RateLimit-Limit: 100
X-RateLimit-Remaining: 95
X-RateLimit-Reset: 1640995200
```

## Authentication

Services use JWT token authentication:

**Authorization Header:**
```
Authorization: Bearer <jwt-token>
```

**Token Response Format:**
```python
{
  "access_token": "jwt-token-string",
  "token_type": "bearer",
  "expires_in": 3600,
  "user_id": "uuid4-string"
}
```

## Error Codes

Standardized error codes across all services:

| Code | Description | HTTP Status |
|------|-------------|-------------|
| `INVALID_INPUT` | Request validation failed | 400 |
| `MISSING_RESOURCE` | Required resource not found | 404 |
| `RATE_LIMIT_EXCEEDED` | Too many requests | 429 |
| `MODEL_UNAVAILABLE` | AI model not accessible | 503 |
| `PROCESSING_FAILED` | Generation/processing error | 500 |
| `INSUFFICIENT_RESOURCES` | Not enough GPU/memory | 503 |
| `TIMEOUT` | Operation timed out | 504 |

---

**🔌 Implementation Note**: Use these specifications when implementing service endpoints. All models are defined in `src/shared/models/` and should be imported rather than redefined.
