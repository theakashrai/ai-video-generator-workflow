"""AI Video Generation Shared Components."""

__version__ = "1.0.0"

from .config import get_settings
from .models import (
    AnimationOutput,
    AudioOutput,
    BaseRequest,
    BaseResponse,
    CharacterType,
    FinalVideoOutput,
    HealthResponse,
    ImageOutput,
    ScriptOutput,
    ServiceHealth,
    ServiceResponse,
    TaskStatus,
    VideoGenerationRequest,
    VideoQuality,
    VoiceStyle,
)
from .utils import ServiceClient, TimingContextManager, setup_logging
from .app_factory import create_microservice_app

# Make routers available as a submodule
from . import routers

__all__ = [
    "get_settings",
    "setup_logging",
    "ServiceClient",
    "TimingContextManager",
    "VideoGenerationRequest",
    "TaskStatus",
    "ServiceHealth",
    "CharacterType",
    "VoiceStyle", 
    "VideoQuality",
    "BaseRequest",
    "BaseResponse",
    "ServiceResponse",
    "HealthResponse",
    "ScriptOutput",
    "AudioOutput",
    "ImageOutput",
    "AnimationOutput",
    "FinalVideoOutput",
    "create_microservice_app",
    "routers",
]