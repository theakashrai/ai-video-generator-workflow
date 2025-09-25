"""Pipeline data models for inter-service communication"""

from __future__ import annotations

from datetime import datetime
from typing import Any
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field


class PipelineData(BaseModel):
    """Base class for data passed between pipeline stages"""

    task_id: UUID = Field(description="Unique identifier for the task")
    stage: str = Field(description="Current pipeline stage")
    timestamp: datetime = Field(description="When this stage was processed")
    metadata: dict[str, Any] = Field(
        default_factory=dict, description="Stage-specific metadata"
    )

    model_config = ConfigDict(
        json_encoders={datetime: lambda v: v.isoformat(), UUID: lambda v: str(v)}
    )


class ScriptOutput(PipelineData):
    """Output from script generation service"""

    text: str = Field(description="Generated script text")
    character_type: str = Field(description="Character type used")
    voice_style: str = Field(description="Recommended voice style")
    estimated_duration: float = Field(description="Estimated audio duration in seconds")
    word_count: int | None = Field(
        default=None, description="Number of words in script"
    )
    sentences: int | None = Field(
        default=None, description="Number of sentences in script"
    )
    template_used: str | None = Field(
        default=None, description="Template used for generation"
    )


class AudioOutput(PipelineData):
    """Output from text-to-speech service"""

    audio_url: str = Field(description="URL to generated audio file")
    duration: float = Field(description="Audio duration in seconds")
    sample_rate: int = Field(description="Audio sample rate in Hz")
    voice_profile: str = Field(description="Voice profile used")
    file_size: int | None = Field(default=None, description="Audio file size in bytes")
    format: str | None = Field(
        default=None, description="Audio file format (wav, mp3, etc.)"
    )


class ImageOutput(PipelineData):
    """Output from image generation service"""

    image_url: str = Field(description="URL to generated image file")
    dimensions: tuple[int, int] = Field(description="Image dimensions (width, height)")
    character_id: str = Field(description="Character identifier for consistency")
    background_type: str = Field(description="Background type used")
    style: str | None = Field(default=None, description="Art style applied")
    seed: int | None = Field(
        default=None, description="Random seed used for generation"
    )
    file_size: int | None = Field(default=None, description="Image file size in bytes")


class AnimationOutput(PipelineData):
    """Output from lip-sync animation service"""

    video_url: str = Field(description="URL to animated video file")
    frame_count: int = Field(description="Number of frames in animation")
    fps: int = Field(description="Frames per second")
    duration: float = Field(description="Animation duration in seconds")
    resolution: str | None = Field(
        default=None, description="Video resolution (e.g., 1920x1080)"
    )
    expression: str | None = Field(default=None, description="Facial expression used")
    sync_quality: float | None = Field(
        default=None, description="Lip-sync quality score (0.0-1.0)"
    )
    file_size: int | None = Field(default=None, description="Video file size in bytes")


class FinalVideoOutput(PipelineData):
    """Output from final video assembly service"""

    video_url: str = Field(description="URL to final video file")
    thumbnail_url: str = Field(description="URL to video thumbnail")
    duration: float = Field(description="Final video duration in seconds")
    file_size: int = Field(description="Final video file size in bytes")
    resolution: str = Field(description="Video resolution")
    format: str = Field(description="Video format (mp4, webm, etc.)")
    bitrate: int | None = Field(default=None, description="Video bitrate in bps")
    platform_optimized: str | None = Field(
        default=None, description="Platform optimization applied"
    )
    effects_applied: list[str] | None = Field(
        default=None, description="List of post-processing effects applied"
    )
    generation_time: float | None = Field(
        default=None, description="Total generation time in seconds"
    )
