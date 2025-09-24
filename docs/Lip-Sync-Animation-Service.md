# Lip-Sync Animation Service PRD

## Service Overview

The Lip-Sync Animation Service is a specialized microservice responsible for creating realistic facial animations synchronized with audio input. This service uses advanced AI models to generate natural lip movements, facial expressions, and head gestures that match the provided audio track and character images.

## Core Responsibilities

### Primary Functions
- **Audio-Visual Synchronization**: Perfect lip-sync between audio and character images
- **Facial Expression Generation**: Natural facial expressions matching emotional content
- **Head Movement Animation**: Realistic head gestures and movements during speech
- **Multi-character Support**: Handle conversations and interactions between characters
- **Temporal Consistency**: Maintain smooth animation flow across video frames
- **Quality Enhancement**: Optimize animations for final video composition

### Business Logic
- Generate engaging facial animations for viral video content
- Apply character-specific animation styles and mannerisms
- Synchronize multiple characters in conversation scenarios
- Enhance emotional expression to match script sentiment
- Optimize animation quality for target video resolution

## Technical Architecture

### AI Models Used

#### Primary Animation Models
- **ComfyUI-LatentSync**: Advanced lip-sync animation generation
  - Model Size: ~3.2GB
  - Use Case: Primary lip-sync and facial animation
  - Features: High-precision lip movement, expression control
  - Performance: ~2-3 seconds per second of video

- **HunyuanVideo-Avatar**: Full-body avatar animation
  - Model Size: ~13GB
  - Use Case: Complete character animation with body movements
  - Features: Full-body sync, gesture generation, scene interaction
  - Performance: ~5-8 seconds per second of video

- **FaceSwap-LivePortrait**: Real-time facial reenactment
  - Model Size: ~2.5GB
  - Use Case: Real-time animation and expression transfer
  - Features: Expression transfer, pose control, real-time inference
  - Performance: Real-time (30+ FPS)

#### Supporting Models
- **Audio Feature Extractors**: Extract phoneme and timing information
- **Expression Classifiers**: Detect and classify emotional expressions
- **Pose Estimation Models**: Analyze and generate head poses
- **Temporal Smoothing Models**: Ensure animation continuity

### Service Architecture

#### FastAPI Application Structure
```python
# Lip-sync animation service structure
src/
├── main.py                     # FastAPI application entry point
├── models/                     # Pydantic data models
│   ├── requests.py            # Animation generation requests
│   ├── responses.py           # Animation generation responses
│   ├── audio_config.py        # Audio processing configuration
│   └── animation_config.py    # Animation parameters
├── services/                   # Business logic
│   ├── animation_engine.py    # Core animation generation
│   ├── audio_analyzer.py      # Audio feature extraction
│   ├── expression_controller.py # Facial expression management
│   ├── sync_optimizer.py      # Audio-visual synchronization
│   └── multi_character.py     # Multi-character scene handling
├── integrations/              # Model integrations
│   ├── comfyui_client.py     # ComfyUI animation workflows
│   ├── hunyuan_client.py     # HunyuanVideo integration
│   ├── liveportrait_client.py # LivePortrait integration
│   └── phoneme_extractor.py   # Phoneme analysis integration
├── animation/                 # Animation processing
│   ├── lip_sync.py           # Lip synchronization algorithms
│   ├── expression_mapping.py  # Expression to animation mapping
│   ├── temporal_smoothing.py  # Animation smoothing
│   └── quality_enhancement.py # Animation quality improvement
├── api/                       # API routes
│   ├── health.py             # Health check endpoints
│   ├── animate.py            # Animation generation endpoints
│   ├── preview.py            # Animation preview endpoints
│   └── multi_character.py    # Multi-character endpoints
├── audio_processing/          # Audio analysis utilities
│   ├── phoneme_analysis.py   # Phoneme extraction and timing
│   ├── emotion_detection.py  # Audio emotion analysis
│   ├── pitch_analysis.py     # Pitch and intonation analysis
│   └── timing_extraction.py  # Speech timing analysis
└── config/                    # Configuration
    ├── settings.py           # Service configuration
    ├── model_configs.py      # Animation model settings
    ├── character_profiles.py # Character animation profiles
    └── quality_presets.py    # Quality and performance presets
```

### Data Models

#### Request Models
```python
class AnimationGenerationRequest(BaseModel):
    audio_url: str = Field(..., description="URL to audio file")
    character_image_url: str = Field(..., description="Character image URL")
    animation_config: AnimationConfig = AnimationConfig()
    character_metadata: Optional[CharacterMetadata] = None
    quality_preset: QualityPreset = QualityPreset.BALANCED
    output_config: OutputConfig = OutputConfig()
    
class AnimationConfig(BaseModel):
    animation_style: AnimationStyle = AnimationStyle.NATURAL
    expression_intensity: float = Field(1.0, ge=0.1, le=2.0)
    head_movement_strength: float = Field(0.8, ge=0.0, le=1.5)
    blink_frequency: float = Field(1.0, ge=0.0, le=3.0)
    micro_expressions: bool = True
    emotional_responsiveness: float = Field(0.7, ge=0.0, le=1.0)
    speech_articulation: ArticulationLevel = ArticulationLevel.HIGH

class MultiCharacterRequest(BaseModel):
    audio_url: str
    characters: List[CharacterInput]
    scene_config: SceneConfig = SceneConfig()
    conversation_flow: List[SpeechSegment]
    output_config: OutputConfig = OutputConfig()

class CharacterInput(BaseModel):
    character_id: str
    image_url: str
    position: Position
    scale: float = 1.0
    animation_config: AnimationConfig = AnimationConfig()

class SpeechSegment(BaseModel):
    character_id: str
    start_time: float  # seconds
    end_time: float    # seconds
    emotional_context: EmotionalContext = EmotionalContext.NEUTRAL
    interaction_type: InteractionType = InteractionType.SPEAKING

# Enums
class AnimationStyle(str, Enum):
    NATURAL = "natural"
    EXAGGERATED = "exaggerated"
    SUBTLE = "subtle"
    CARTOONISH = "cartoonish"
    REALISTIC = "realistic"

class ArticulationLevel(str, Enum):
    LOW = "low"        # Minimal mouth movement
    MEDIUM = "medium"  # Standard articulation
    HIGH = "high"      # Precise pronunciation
    EXTREME = "extreme" # Exaggerated for comedic effect

class QualityPreset(str, Enum):
    FAST = "fast"         # Quick generation, lower quality
    BALANCED = "balanced" # Good balance of speed and quality
    HIGH = "high"         # High quality, slower generation
    MAXIMUM = "maximum"   # Best quality, longest generation time

class EmotionalContext(str, Enum):
    NEUTRAL = "neutral"
    HAPPY = "happy"
    ANGRY = "angry"
    SAD = "sad"
    EXCITED = "excited"
    CONFUSED = "confused"
    SARCASTIC = "sarcastic"
    SURPRISED = "surprised"

class InteractionType(str, Enum):
    SPEAKING = "speaking"
    LISTENING = "listening"
    REACTING = "reacting"
    IDLE = "idle"
```

#### Response Models
```python
class AnimationGenerationResponse(BaseModel):
    task_id: UUID
    status: TaskStatus
    animation_url: Optional[str] = None
    preview_url: Optional[str] = None
    animation_metadata: Optional[AnimationMetadata] = None
    generation_time: Optional[float] = None
    error_message: Optional[str] = None

class AnimationMetadata(BaseModel):
    duration: float  # seconds
    fps: int
    resolution: Tuple[int, int]
    frame_count: int
    audio_sync_quality: float  # 0-1 sync accuracy score
    expression_variety: float  # 0-1 expression diversity score
    temporal_consistency: float  # 0-1 smoothness score
    model_used: str
    processing_time: float

class MultiCharacterResponse(BaseModel):
    task_id: UUID
    status: TaskStatus
    scene_animation_url: Optional[str] = None
    character_animations: List[CharacterAnimation] = []
    scene_metadata: Optional[SceneMetadata] = None
    generation_time: Optional[float] = None

class CharacterAnimation(BaseModel):
    character_id: str
    animation_url: str
    individual_metadata: AnimationMetadata
    sync_quality_with_audio: float
    interaction_quality: float  # How well character interacts with others
```

## API Endpoints

### Core Animation Endpoints
```python
# Primary animation generation
POST /animate
Request: AnimationGenerationRequest
Response: AnimationGenerationResponse

# Quick preview generation (lower quality, faster)
POST /animate/preview
Request: AnimationGenerationRequest
Response: AnimationGenerationResponse

# Multi-character scene animation
POST /animate/multi-character
Request: MultiCharacterRequest
Response: MultiCharacterResponse

# Real-time animation streaming
POST /animate/stream
Request: StreamAnimationRequest
Response: Server-Sent Events with animation frames
```

### Analysis and Preview Endpoints
```python
# Analyze audio for animation planning
POST /analyze/audio
Request: AudioAnalysisRequest
Response: AudioAnalysisResponse

# Preview animation without full generation
POST /preview/lip-sync
Request: PreviewRequest
Response: PreviewResponse

# Test character image compatibility
POST /test/character-compatibility
Request: CharacterTestRequest
Response: CompatibilityReport

# Get animation quality metrics
POST /analyze/quality
Request: QualityAnalysisRequest
Response: QualityReport
```

### Configuration Endpoints
```python
# Get available animation styles
GET /styles
Response: List[AnimationStyleInfo]

# Get character animation profiles
GET /profiles/character-types
Response: List[CharacterProfile]

# Get quality presets
GET /presets/quality
Response: List[QualityPreset]

# Get supported audio formats
GET /formats/audio
Response: List[AudioFormatInfo]
```

## Animation Pipeline

### Audio Analysis Pipeline
```python
class AudioAnalyzer:
    def __init__(self):
        self.phoneme_extractor = PhonemeExtractor()
        self.emotion_detector = EmotionDetector()
        self.pitch_analyzer = PitchAnalyzer()
        
    async def analyze_audio(self, audio_data: bytes) -> AudioAnalysis:
        """Comprehensive audio analysis for animation"""
        
    async def extract_phonemes(self, audio_data: bytes) -> List[Phoneme]:
        """Extract phoneme timing and intensity"""
        
    async def detect_emotions(self, audio_data: bytes) -> List[EmotionalSegment]:
        """Detect emotional segments in audio"""
        
    async def analyze_speech_patterns(self, audio_data: bytes) -> SpeechPatterns:
        """Analyze speech rhythm, pauses, and emphasis"""

class AudioAnalysis(BaseModel):
    phonemes: List[Phoneme]
    emotional_segments: List[EmotionalSegment]
    speech_patterns: SpeechPatterns
    audio_features: AudioFeatures
    
class Phoneme(BaseModel):
    phoneme: str
    start_time: float
    end_time: float
    intensity: float
    mouth_shape: MouthShape
    
class EmotionalSegment(BaseModel):
    emotion: EmotionalContext
    start_time: float
    end_time: float
    intensity: float
    confidence: float
```

### Animation Generation Pipeline
```python
class AnimationEngine:
    def __init__(self):
        self.lip_sync_model = LatentSyncModel()
        self.expression_model = ExpressionModel()
        self.head_pose_model = HeadPoseModel()
        
    async def generate_animation(
        self,
        character_image: np.ndarray,
        audio_analysis: AudioAnalysis,
        config: AnimationConfig
    ) -> AnimationSequence:
        """Generate complete character animation"""
        
    async def generate_lip_sync(
        self,
        character_image: np.ndarray,
        phonemes: List[Phoneme]
    ) -> List[Frame]:
        """Generate lip-sync animation frames"""
        
    async def generate_expressions(
        self,
        base_frames: List[Frame],
        emotional_segments: List[EmotionalSegment]
    ) -> List[Frame]:
        """Add facial expressions to animation"""
        
    async def generate_head_movements(
        self,
        frames: List[Frame],
        speech_patterns: SpeechPatterns
    ) -> List[Frame]:
        """Add natural head movements and gestures"""
```

### Model Integration

#### ComfyUI-LatentSync Integration
```python
class LatentSyncClient:
    def __init__(self, comfyui_endpoint: str):
        self.comfyui = ComfyUIClient(comfyui_endpoint)
        
    async def generate_lip_sync_animation(
        self,
        character_image: str,
        audio_file: str,
        quality_settings: Dict[str, Any]
    ) -> str:
        """Generate lip-sync animation using LatentSync workflow"""
        
    async def create_lipsync_workflow(
        self,
        character_image: str,
        audio_file: str,
        config: AnimationConfig
    ) -> Dict[str, Any]:
        """Create ComfyUI workflow for lip-sync generation"""
```

#### HunyuanVideo Integration
```python
class HunyuanVideoClient:
    def __init__(self, model_path: str):
        self.model = HunyuanVideoModel.load(model_path)
        
    async def generate_full_body_animation(
        self,
        character_image: np.ndarray,
        audio_features: AudioFeatures,
        pose_sequence: List[Pose]
    ) -> np.ndarray:
        """Generate full-body character animation"""
        
    async def transfer_expressions(
        self,
        source_video: np.ndarray,
        target_character: np.ndarray
    ) -> np.ndarray:
        """Transfer facial expressions to target character"""
```

## Quality Enhancement

### Temporal Smoothing
```python
class TemporalSmoother:
    def smooth_animation_sequence(
        self,
        frames: List[Frame],
        smoothing_strength: float = 0.5
    ) -> List[Frame]:
        """Apply temporal smoothing to reduce jitter"""
        
    def interpolate_missing_frames(
        self,
        keyframes: List[Frame],
        target_fps: int
    ) -> List[Frame]:
        """Interpolate frames for higher FPS"""
        
    def stabilize_head_movement(
        self,
        frames: List[Frame]
    ) -> List[Frame]:
        """Stabilize and naturalize head movements"""
```

### Quality Metrics
```python
class QualityAnalyzer:
    def calculate_sync_accuracy(
        self,
        animation_frames: List[Frame],
        audio_phonemes: List[Phoneme]
    ) -> float:
        """Calculate lip-sync accuracy score"""
        
    def measure_temporal_consistency(
        self,
        frames: List[Frame]
    ) -> float:
        """Measure animation smoothness and consistency"""
        
    def evaluate_expression_quality(
        self,
        frames: List[Frame],
        emotional_segments: List[EmotionalSegment]
    ) -> float:
        """Evaluate quality of emotional expressions"""
```

## Multi-Character Animation

### Scene Composition
```python
class MultiCharacterComposer:
    def compose_conversation_scene(
        self,
        characters: List[CharacterAnimation],
        conversation_flow: List[SpeechSegment],
        scene_config: SceneConfig
    ) -> SceneAnimation:
        """Compose multi-character conversation scene"""
        
    def synchronize_character_interactions(
        self,
        characters: List[CharacterAnimation],
        interaction_cues: List[InteractionCue]
    ) -> List[CharacterAnimation]:
        """Synchronize character reactions and interactions"""
        
    def balance_character_attention(
        self,
        scene: SceneAnimation,
        attention_rules: AttentionRules
    ) -> SceneAnimation:
        """Balance visual attention between characters"""
```

### Interaction Management
```python
class InteractionManager:
    def generate_listener_reactions(
        self,
        speaking_character: CharacterAnimation,
        listening_characters: List[CharacterInput],
        audio_analysis: AudioAnalysis
    ) -> List[CharacterAnimation]:
        """Generate appropriate reactions for listening characters"""
        
    def coordinate_turn_taking(
        self,
        characters: List[CharacterInput],
        speech_segments: List[SpeechSegment]
    ) -> List[TransitionAnimation]:
        """Coordinate smooth transitions between speakers"""
```

## Performance Requirements

### Generation Speed Targets
- **Single Character Animation**: < 5 seconds per second of video
- **Multi-Character Scene** (2 characters): < 8 seconds per second of video
- **Preview Generation**: < 2 seconds per second of video
- **Real-time Streaming**: < 100ms latency for live animation
- **Quality Enhancement**: < 1 second per second of video

### Quality Standards
- **Sync Accuracy**: >95% lip-sync accuracy with audio
- **Temporal Consistency**: <5% frame-to-frame variance
- **Expression Quality**: Natural emotional expression matching
- **Frame Rate**: 24-30 FPS minimum, 60 FPS for high-quality
- **Resolution**: Support up to 1080p animation

### Resource Requirements
- **GPU Memory**: 8-16GB VRAM for high-quality animation
- **System RAM**: 16-32GB for frame processing
- **CPU**: 8+ cores for multi-threading
- **Storage**: 20GB+ for temporary animation data

## Error Handling & Recovery

### Error Categories
```python
class AnimationError(Exception):
    """Base animation service exception"""

class AudioSyncError(AnimationError):
    """Audio synchronization failed"""

class CharacterIncompatibilityError(AnimationError):
    """Character image not suitable for animation"""

class ModelLoadError(AnimationError):
    """Animation model failed to load"""

class QualityThresholdError(AnimationError):
    """Generated animation below quality threshold"""
```

### Quality Fallbacks
```python
class QualityFallbackManager:
    def handle_quality_failure(
        self,
        request: AnimationGenerationRequest,
        quality_score: float
    ) -> AnimationGenerationResponse:
        """Handle low-quality generation with fallback strategies"""
        
    def retry_with_different_model(
        self,
        request: AnimationGenerationRequest
    ) -> AnimationGenerationResponse:
        """Retry animation with alternative model"""
        
    def apply_post_processing_enhancement(
        self,
        low_quality_frames: List[Frame]
    ) -> List[Frame]:
        """Enhance animation quality through post-processing"""
```

## Security & Content Safety

### Content Validation
- **Character Image Validation**: Ensure appropriate character images
- **Audio Content Screening**: Check for inappropriate audio content
- **Animation Appropriateness**: Validate generated animations are suitable
- **Multi-Character Scene Safety**: Ensure appropriate character interactions

### Data Protection
- **Temporary File Cleanup**: Auto-delete processing files
- **Character Image Security**: Secure handling of character images
- **Audio Data Protection**: Protect audio content during processing
- **Animation Watermarking**: Optional watermarking for generated content

## Testing Strategy

### Quality Testing
- **Sync Accuracy Testing**: Automated lip-sync accuracy measurement
- **Temporal Consistency Testing**: Frame-to-frame consistency validation
- **Expression Quality Testing**: Emotional expression accuracy
- **Multi-Character Testing**: Interaction quality validation

### Performance Testing
- **Generation Speed Benchmarks**: Performance across different hardware
- **Memory Usage Profiling**: GPU and system memory monitoring
- **Concurrent Processing**: Multiple simultaneous animation requests
- **Model Loading Performance**: Animation model switching speed

### Integration Testing
- **Model Integration**: Test all animation model integrations
- **Audio Processing Pipeline**: End-to-end audio analysis testing
- **Multi-Character Scenarios**: Complex scene generation testing
- **Quality Enhancement Pipeline**: Post-processing validation

## MVP Implementation Scope

### Core MVP Features
1. **Basic Lip-Sync Animation**: Single character lip-sync using LatentSync
2. **Simple Audio Analysis**: Phoneme extraction and basic timing
3. **Character Expression**: Basic emotional expression mapping
4. **Quality Presets**: Fast, balanced, and high-quality options
5. **REST API**: Core animation generation and preview endpoints

### MVP Exclusions (Future Phases)
- Multi-character scene animation
- Advanced head movement generation
- Real-time animation streaming
- Complex emotional expression mapping
- Full-body animation capabilities
- Advanced quality enhancement

### Success Criteria
- Generate 30-second lip-sync animation in < 60 seconds
- Achieve >90% lip-sync accuracy
- Support 720p and 1080p output resolution
- Process common audio formats (MP3, WAV)
- API response time < 500ms (excluding generation)