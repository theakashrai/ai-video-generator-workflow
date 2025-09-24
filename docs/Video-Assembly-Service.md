# Video Assembly Service PRD

## Service Overview

The Video Assembly Service is the final stage microservice responsible for composing all generated assets (audio, images, animations) into polished, production-ready videos. This service handles video encoding, effects application, format optimization, and final quality enhancement using professional video processing models.

## Core Responsibilities

### Primary Functions
- **Asset Composition**: Combine audio, images, and animations into final video
- **Video Encoding**: Professional-grade video encoding and compression
- **Effects Application**: Apply transitions, filters, and visual effects
- **Quality Enhancement**: AI-powered video upscaling and enhancement
- **Format Optimization**: Generate videos optimized for different platforms
- **Batch Processing**: Handle multiple video variations simultaneously

### Business Logic
- Create viral-ready videos optimized for social media platforms
- Apply platform-specific aspect ratios and quality standards
- Implement trending video effects and transitions
- Ensure optimal file sizes for fast loading and sharing
- Generate multiple format variations for different use cases

## Technical Architecture

### AI Models and Tools Used

#### Primary Video Processing
- **FFmpeg with AI Enhancement**: Professional video processing
  - Use Case: Core video composition and encoding
  - Features: Hardware acceleration, multiple codec support
  - Performance: Real-time processing on modern hardware

- **Real-ESRGAN**: AI video upscaling and enhancement
  - Model Size: ~17MB
  - Use Case: Video quality enhancement and upscaling
  - Features: 4x upscaling, noise reduction, artifact removal
  - Performance: ~2-3 seconds per second of 1080p video

- **RIFE (Real-Time Intermediate Flow Estimation)**: Frame interpolation
  - Model Size: ~9MB  
  - Use Case: Frame rate conversion and smoothing
  - Features: 60FPS interpolation, motion compensation
  - Performance: ~1-2 seconds per second of video

#### Specialized Enhancement Models
- **Video Denoising Models**: Remove noise and artifacts
- **Color Grading Models**: AI-powered color correction
- **Stabilization Models**: Video stabilization and smoothing
- **Background Replacement Models**: Dynamic background processing

### Service Architecture

#### FastAPI Application Structure
```python
# Video assembly service structure
src/
├── main.py                     # FastAPI application entry point
├── models/                     # Pydantic data models
│   ├── requests.py            # Video assembly requests
│   ├── responses.py           # Video assembly responses
│   ├── asset_config.py        # Asset configuration models
│   └── encoding_config.py     # Video encoding parameters
├── services/                   # Business logic
│   ├── video_composer.py      # Core video composition
│   ├── asset_manager.py       # Asset loading and management
│   ├── effects_processor.py   # Visual effects application
│   ├── encoder_service.py     # Video encoding and optimization
│   └── quality_enhancer.py    # AI-powered quality enhancement
├── integrations/              # External integrations
│   ├── ffmpeg_client.py       # FFmpeg integration
│   ├── esrgan_client.py       # Real-ESRGAN integration
│   ├── rife_client.py         # RIFE frame interpolation
│   └── gpu_accelerator.py     # GPU acceleration management
├── composition/               # Video composition logic
│   ├── timeline_manager.py    # Timeline and synchronization
│   ├── layer_compositor.py    # Multi-layer composition
│   ├── transition_engine.py   # Transition effects
│   └── audio_mixer.py         # Audio mixing and processing
├── effects/                   # Visual effects library
│   ├── basic_effects.py       # Basic video effects
│   ├── trending_effects.py    # Social media trending effects
│   ├── color_grading.py       # Color correction and grading
│   └── motion_effects.py      # Motion blur and dynamics
├── encoding/                  # Video encoding
│   ├── codec_manager.py       # Codec selection and management
│   ├── quality_optimizer.py   # Quality vs. size optimization
│   ├── platform_presets.py    # Platform-specific presets
│   └── streaming_encoder.py   # Streaming-optimized encoding
├── api/                       # API routes
│   ├── health.py             # Health check endpoints
│   ├── compose.py            # Video composition endpoints
│   ├── enhance.py            # Quality enhancement endpoints
│   └── batch.py              # Batch processing endpoints
└── config/                    # Configuration
    ├── settings.py           # Service configuration
    ├── encoding_presets.py   # Video encoding presets
    ├── effect_templates.py   # Effect templates
    └── platform_specs.py     # Platform specifications
```

### Data Models

#### Request Models
```python
class VideoAssemblyRequest(BaseModel):
    assets: VideoAssets
    composition_config: CompositionConfig = CompositionConfig()
    encoding_config: EncodingConfig = EncodingConfig()
    effects_config: EffectsConfig = EffectsConfig()
    output_config: OutputConfig = OutputConfig()
    enhancement_config: EnhancementConfig = EnhancementConfig()

class VideoAssets(BaseModel):
    audio_url: str = Field(..., description="Audio track URL")
    character_animation_url: str = Field(..., description="Character animation URL")
    background_image_url: Optional[str] = None
    background_video_url: Optional[str] = None
    overlay_assets: List[OverlayAsset] = []
    subtitle_data: Optional[SubtitleData] = None

class CompositionConfig(BaseModel):
    duration: Optional[float] = None  # Auto-detect from audio if None
    resolution: Resolution = Resolution.HD_1080
    aspect_ratio: AspectRatio = AspectRatio.VERTICAL_9_16
    fps: int = Field(30, ge=24, le=60)
    background_mode: BackgroundMode = BackgroundMode.IMAGE
    character_positioning: PositionConfig = PositionConfig()

class EncodingConfig(BaseModel):
    codec: VideoCodec = VideoCodec.H264
    bitrate: Optional[int] = None  # Auto-calculate if None
    quality_preset: QualityPreset = QualityPreset.BALANCED
    hardware_acceleration: bool = True
    two_pass_encoding: bool = False
    target_file_size: Optional[int] = None  # MB

class EffectsConfig(BaseModel):
    apply_trending_effects: bool = True
    color_grading: ColorGradingPreset = ColorGradingPreset.VIBRANT
    transitions: List[TransitionEffect] = []
    filters: List[VideoFilter] = []
    text_overlays: List[TextOverlay] = []
    background_music: Optional[BackgroundMusic] = None

class EnhancementConfig(BaseModel):
    upscaling: bool = False
    upscaling_factor: float = Field(2.0, ge=1.0, le=4.0)
    denoising: bool = True
    frame_interpolation: bool = False
    target_fps: Optional[int] = None  # For frame interpolation
    stabilization: bool = False
    color_enhancement: bool = True

# Enums
class Resolution(str, Enum):
    SD_480 = "480p"
    HD_720 = "720p" 
    HD_1080 = "1080p"
    UHD_4K = "4k"

class AspectRatio(str, Enum):
    SQUARE_1_1 = "1:1"      # Instagram square
    HORIZONTAL_16_9 = "16:9" # YouTube landscape
    VERTICAL_9_16 = "9:16"   # TikTok/Instagram Stories
    VERTICAL_4_5 = "4:5"     # Instagram portrait

class VideoCodec(str, Enum):
    H264 = "h264"
    H265_HEVC = "h265"
    VP9 = "vp9"
    AV1 = "av1"

class QualityPreset(str, Enum):
    FAST = "fast"         # Quick encoding, larger files
    BALANCED = "balanced" # Good balance of quality/size/speed
    HIGH = "high"         # High quality, slower encoding
    MAXIMUM = "maximum"   # Best quality, slowest encoding

class BackgroundMode(str, Enum):
    NONE = "none"
    IMAGE = "image"
    VIDEO = "video"
    SOLID_COLOR = "solid_color"
    GRADIENT = "gradient"
    BLUR_CHARACTER = "blur_character"
```

#### Response Models
```python
class VideoAssemblyResponse(BaseModel):
    task_id: UUID
    status: TaskStatus
    video_url: Optional[str] = None
    thumbnail_url: Optional[str] = None
    video_metadata: Optional[VideoMetadata] = None
    processing_metadata: Optional[ProcessingMetadata] = None
    error_message: Optional[str] = None

class VideoMetadata(BaseModel):
    duration: float  # seconds
    resolution: Tuple[int, int]
    fps: int
    codec: str
    bitrate: int  # kbps
    file_size: int  # bytes
    aspect_ratio: str
    color_space: str
    audio_codec: str
    audio_bitrate: int  # kbps

class ProcessingMetadata(BaseModel):
    composition_time: float
    encoding_time: float
    enhancement_time: Optional[float] = None
    total_processing_time: float
    models_used: List[str]
    effects_applied: List[str]
    quality_score: float  # 0-1
    compression_ratio: float
    hardware_acceleration_used: bool

class BatchVideoResponse(BaseModel):
    batch_id: UUID
    status: TaskStatus
    videos: List[VideoVariation] = []
    batch_metadata: Optional[BatchMetadata] = None

class VideoVariation(BaseModel):
    variation_id: str
    video_url: str
    platform: Platform
    video_metadata: VideoMetadata
    optimization_score: float  # How well optimized for platform
```

## API Endpoints

### Core Composition Endpoints
```python
# Primary video assembly
POST /compose
Request: VideoAssemblyRequest
Response: VideoAssemblyResponse

# Quick composition (lower quality, faster)
POST /compose/quick
Request: VideoAssemblyRequest
Response: VideoAssemblyResponse

# Platform-optimized composition
POST /compose/platform/{platform}
Request: PlatformOptimizedRequest
Response: VideoAssemblyResponse

# Batch composition with variations
POST /compose/batch
Request: BatchCompositionRequest
Response: BatchVideoResponse
```

### Enhancement Endpoints
```python
# Enhance existing video quality
POST /enhance/quality
Request: VideoEnhancementRequest
Response: VideoAssemblyResponse

# Upscale video resolution
POST /enhance/upscale
Request: VideoUpscaleRequest
Response: VideoAssemblyResponse

# Apply video effects to existing video
POST /enhance/effects
Request: EffectsApplicationRequest
Response: VideoAssemblyResponse

# Re-encode video with different settings
POST /enhance/re-encode
Request: ReEncodingRequest
Response: VideoAssemblyResponse
```

### Utility Endpoints
```python
# Analyze video composition requirements
POST /analyze/requirements
Request: AssemblyAnalysisRequest
Response: CompositionRequirements

# Preview composition (low quality, fast)
POST /preview/composition
Request: VideoAssemblyRequest
Response: PreviewResponse

# Get platform optimization recommendations
POST /optimize/platform-recommendations
Request: PlatformOptimizationRequest
Response: PlatformRecommendations

# Estimate processing time and resources
POST /estimate/processing
Request: ProcessingEstimateRequest
Response: ProcessingEstimate
```

## Video Composition Pipeline

### Asset Loading and Validation
```python
class AssetManager:
    def __init__(self):
        self.downloader = AssetDownloader()
        self.validator = AssetValidator()
        
    async def load_assets(self, assets: VideoAssets) -> LoadedAssets:
        """Download and validate all required assets"""
        
    async def validate_asset_compatibility(
        self, 
        assets: LoadedAssets
    ) -> ValidationReport:
        """Ensure all assets are compatible for composition"""
        
    async def prepare_assets_for_composition(
        self, 
        assets: LoadedAssets,
        composition_config: CompositionConfig
    ) -> PreparedAssets:
        """Prepare assets with proper formats and timing"""

class LoadedAssets(BaseModel):
    audio: AudioAsset
    character_animation: VideoAsset
    background: Optional[Union[ImageAsset, VideoAsset]] = None
    overlays: List[OverlayAsset] = []
    subtitles: Optional[SubtitleAsset] = None
    
class AssetValidator:
    def validate_audio_quality(self, audio: AudioAsset) -> ValidationResult:
        """Validate audio meets quality requirements"""
        
    def validate_video_compatibility(
        self, 
        video1: VideoAsset, 
        video2: VideoAsset
    ) -> CompatibilityReport:
        """Check if videos can be composed together"""
```

### Timeline and Composition
```python
class TimelineManager:
    def create_composition_timeline(
        self,
        assets: PreparedAssets,
        config: CompositionConfig
    ) -> CompositionTimeline:
        """Create detailed timeline for video composition"""
        
    def synchronize_audio_video(
        self,
        audio: AudioAsset,
        video: VideoAsset
    ) -> SynchronizationResult:
        """Ensure perfect audio-video synchronization"""
        
    def calculate_layer_composition(
        self,
        timeline: CompositionTimeline
    ) -> LayerComposition:
        """Calculate how layers should be composed"""

class LayerCompositor:
    def compose_video_layers(
        self,
        layer_composition: LayerComposition
    ) -> ComposedVideo:
        """Compose all video layers into final video"""
        
    def apply_blending_modes(
        self,
        layers: List[VideoLayer]
    ) -> ComposedLayer:
        """Apply proper blending between layers"""
        
    def handle_transparency_and_masks(
        self,
        layers: List[VideoLayer]
    ) -> ProcessedLayers:
        """Handle transparency and masking effects"""
```

### Effects Processing
```python
class EffectsProcessor:
    def __init__(self):
        self.color_grader = ColorGrader()
        self.transition_engine = TransitionEngine()
        self.filter_engine = FilterEngine()
        
    async def apply_trending_effects(
        self,
        video: ComposedVideo,
        character_type: CharacterType
    ) -> EnhancedVideo:
        """Apply current trending social media effects"""
        
    async def apply_color_grading(
        self,
        video: ComposedVideo,
        grading_preset: ColorGradingPreset
    ) -> ColorGradedVideo:
        """Apply professional color grading"""
        
    async def add_text_overlays(
        self,
        video: ComposedVideo,
        text_overlays: List[TextOverlay]
    ) -> VideoWithText:
        """Add animated text overlays"""

class TrendingEffects:
    """Library of current trending video effects"""
    
    def apply_zoom_effect(self, video: np.ndarray) -> np.ndarray:
        """Apply viral zoom-in effect"""
        
    def apply_glitch_effect(self, video: np.ndarray) -> np.ndarray:
        """Apply glitch transition effect"""
        
    def apply_shake_effect(self, video: np.ndarray) -> np.ndarray:
        """Apply camera shake effect for emphasis"""
```

## Video Enhancement Pipeline

### AI-Powered Quality Enhancement
```python
class QualityEnhancer:
    def __init__(self):
        self.upscaler = RealESRGANClient()
        self.denoiser = VideoDenoiser()
        self.color_enhancer = ColorEnhancer()
        
    async def enhance_video_quality(
        self,
        video: np.ndarray,
        enhancement_config: EnhancementConfig
    ) -> EnhancedVideo:
        """Comprehensive video quality enhancement"""
        
    async def upscale_video(
        self,
        video: np.ndarray,
        upscale_factor: float
    ) -> np.ndarray:
        """AI-powered video upscaling"""
        
    async def denoise_video(
        self,
        video: np.ndarray,
        noise_level: float
    ) -> np.ndarray:
        """Remove noise and compression artifacts"""

class RealESRGANClient:
    def __init__(self, model_path: str):
        self.model = RealESRGANModel.load(model_path)
        
    async def upscale_frames(
        self,
        frames: List[np.ndarray],
        scale_factor: float = 2.0
    ) -> List[np.ndarray]:
        """Upscale video frames using Real-ESRGAN"""
        
    async def batch_process_video(
        self,
        video_path: str,
        output_path: str,
        scale_factor: float
    ) -> str:
        """Batch process entire video file"""
```

### Frame Interpolation
```python
class RIFEClient:
    def __init__(self, model_path: str):
        self.model = RIFEModel.load(model_path)
        
    async def interpolate_frames(
        self,
        video: np.ndarray,
        target_fps: int
    ) -> np.ndarray:
        """Interpolate frames to increase FPS"""
        
    async def smooth_motion(
        self,
        video: np.ndarray,
        smoothing_strength: float = 0.5
    ) -> np.ndarray:
        """Smooth motion between frames"""
```

## Video Encoding Pipeline

### Codec Management
```python
class CodecManager:
    def select_optimal_codec(
        self,
        video_metadata: VideoMetadata,
        target_platform: Platform,
        quality_requirements: QualityRequirements
    ) -> CodecConfig:
        """Select best codec for specific requirements"""
        
    def get_platform_requirements(
        self,
        platform: Platform
    ) -> PlatformRequirements:
        """Get encoding requirements for platform"""
        
    def calculate_optimal_bitrate(
        self,
        resolution: Tuple[int, int],
        fps: int,
        content_complexity: float
    ) -> int:
        """Calculate optimal bitrate for quality/size balance"""

class EncoderService:
    def __init__(self):
        self.ffmpeg = FFmpegClient()
        self.gpu_encoder = GPUEncoder()
        
    async def encode_video(
        self,
        input_video: str,
        encoding_config: EncodingConfig,
        output_path: str
    ) -> EncodingResult:
        """Encode video with specified configuration"""
        
    async def optimize_for_streaming(
        self,
        video_path: str,
        platform: Platform
    ) -> OptimizedVideo:
        """Optimize video for streaming platforms"""
```

### Platform Optimization
```python
PLATFORM_SPECIFICATIONS = {
    "tiktok": {
        "aspect_ratio": "9:16",
        "max_duration": 180,  # seconds
        "recommended_fps": 30,
        "max_file_size": 500,  # MB
        "codec": "h264",
        "audio_codec": "aac"
    },
    
    "instagram_reels": {
        "aspect_ratio": "9:16",
        "max_duration": 90,
        "recommended_fps": 30,
        "max_file_size": 100,  # MB
        "codec": "h264",
        "audio_codec": "aac"
    },
    
    "youtube_shorts": {
        "aspect_ratio": "9:16",
        "max_duration": 60,
        "recommended_fps": 30,
        "max_file_size": 256,  # MB
        "codec": "h264",
        "audio_codec": "aac"
    },
    
    "twitter": {
        "aspect_ratio": ["16:9", "1:1", "9:16"],
        "max_duration": 140,
        "recommended_fps": 30,
        "max_file_size": 512,  # MB
        "codec": "h264",
        "audio_codec": "aac"
    }
}

class PlatformOptimizer:
    def optimize_for_platform(
        self,
        video: ComposedVideo,
        platform: Platform
    ) -> OptimizedVideo:
        """Optimize video for specific platform requirements"""
        
    def generate_platform_variations(
        self,
        source_video: ComposedVideo,
        target_platforms: List[Platform]
    ) -> List[OptimizedVideo]:
        """Generate optimized versions for multiple platforms"""
```

## Performance Requirements

### Processing Speed Targets
- **30-second Video Composition**: < 60 seconds processing
- **Quality Enhancement**: < 30 seconds for 30-second video
- **4K Upscaling**: < 120 seconds for 30-second video
- **Batch Processing** (5 variations): < 180 seconds total
- **Platform Optimization**: < 15 seconds per variation

### Quality Standards
- **Video Quality**: High definition with minimal compression artifacts
- **Audio Sync**: Perfect synchronization (±1 frame tolerance)
- **Color Accuracy**: Professional color reproduction
- **Compression Efficiency**: Optimal file size vs. quality ratio
- **Platform Compliance**: 100% compliance with platform specifications

### Resource Requirements
- **GPU Memory**: 8-16GB VRAM for 4K processing
- **System RAM**: 32-64GB for large video processing
- **CPU**: 12+ cores for multi-threaded encoding
- **Storage**: 500GB+ for temporary processing files
- **Network**: High bandwidth for asset downloading/uploading

## Error Handling & Quality Control

### Quality Validation
```python
class VideoQualityValidator:
    def validate_final_video(
        self,
        video_path: str,
        quality_requirements: QualityRequirements
    ) -> QualityReport:
        """Comprehensive video quality validation"""
        
    def check_audio_sync(
        self,
        video_path: str,
        original_audio_path: str
    ) -> SyncReport:
        """Validate audio-video synchronization"""
        
    def measure_compression_artifacts(
        self,
        video_path: str
    ) -> ArtifactReport:
        """Detect and measure compression artifacts"""

class QualityReport(BaseModel):
    overall_score: float  # 0-1
    resolution_quality: float
    color_accuracy: float
    audio_sync_score: float
    compression_efficiency: float
    artifact_level: float
    platform_compliance: Dict[str, bool]
```

### Recovery Strategies
```python
class ProcessingErrorHandler:
    def handle_composition_failure(
        self,
        request: VideoAssemblyRequest,
        error: Exception
    ) -> VideoAssemblyResponse:
        """Handle composition failures with fallback strategies"""
        
    def retry_with_lower_quality(
        self,
        request: VideoAssemblyRequest
    ) -> VideoAssemblyResponse:
        """Retry with reduced quality settings"""
        
    def partial_composition_recovery(
        self,
        failed_assets: List[str],
        successful_assets: LoadedAssets
    ) -> ComposedVideo:
        """Compose video with available assets only"""
```

## Security & Content Safety

### Content Validation
- **Final Video Screening**: Automated content appropriateness checking
- **Copyright Compliance**: Ensure no copyrighted content in final video
- **Platform Guidelines**: Validate compliance with platform community guidelines
- **Quality Standards**: Ensure professional quality output

### Data Protection
- **Asset Security**: Secure handling of all input assets
- **Temporary File Management**: Secure cleanup of processing files
- **Output Protection**: Secure delivery of final videos
- **Processing Isolation**: Isolated processing environments

## Testing Strategy

### Quality Testing
- **Visual Quality Metrics**: PSNR, SSIM, LPIPS measurements
- **Audio Quality Testing**: Audio sync and quality validation
- **Platform Compliance Testing**: Automated platform requirement validation
- **Compression Testing**: Quality vs. file size optimization testing

### Performance Testing
- **Processing Speed Benchmarks**: Performance across different hardware
- **Memory Usage Profiling**: GPU and system memory monitoring
- **Concurrent Processing**: Multiple simultaneous composition requests
- **Large File Handling**: Performance with high-resolution inputs

### Integration Testing
- **End-to-End Pipeline**: Full composition pipeline testing
- **Asset Integration**: Various asset type and format testing
- **Platform Integration**: Output validation for all target platforms
- **Error Recovery**: Failure scenario and recovery testing

## MVP Implementation Scope

### Core MVP Features
1. **Basic Video Composition**: Combine audio, character animation, and background
2. **Standard Encoding**: H.264 encoding with quality presets
3. **Platform Presets**: TikTok, Instagram Reels, YouTube Shorts optimization
4. **Simple Effects**: Basic color grading and trending effects
5. **REST API**: Core composition and enhancement endpoints

### MVP Exclusions (Future Phases)
- Advanced AI upscaling and enhancement
- Complex multi-layer compositions
- Real-time video processing
- Advanced color grading and effects
- Batch processing optimization
- Custom codec support

### Success Criteria
- Compose 30-second video in < 90 seconds
- Generate platform-optimized variations
- Maintain >95% audio-video sync accuracy
- Support 1080p output quality
- Platform compliance for major social media platforms