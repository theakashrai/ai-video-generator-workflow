# Text-to-Speech Service PRD

## Service Overview

The Text-to-Speech (TTS) Service is a specialized microservice responsible for converting text scripts into high-quality, character-specific audio using state-of-the-art neural TTS models. This service provides voice cloning capabilities and supports multiple character voices optimized for viral video content.

## Core Responsibilities

### Primary Functions
- **High-Quality TTS**: Convert text to natural-sounding speech
- **Voice Cloning**: Create custom voices from audio samples
- **Character Voices**: Specialized voices for babies, animals, and characters
- **Emotional Expression**: Apply emotional intonation and speaking styles
- **Multi-language Support**: Generate speech in multiple languages
- **Audio Optimization**: Process audio for optimal video synchronization

### Business Logic
- Generate character-appropriate voices for viral content
- Apply emotional context from script metadata
- Optimize audio quality for lip-sync animation
- Handle voice consistency across video segments
- Implement voice aging and character modifications

## Technical Architecture

### AI Models Used

#### Primary TTS Models
- **MeloTTS**: High-quality, fast neural TTS
  - Model Size: ~500MB per language
  - Use Case: Primary TTS for most characters
  - Languages: English, Chinese, Spanish, French, Japanese
  - Performance: Real-time factor of 0.3x (faster than real-time)

- **FishSpeech-1.4**: Advanced voice cloning and customization
  - Model Size: ~2.1GB
  - Use Case: Voice cloning and character voice creation
  - Features: Zero-shot voice cloning, emotional control
  - Performance: ~1.5x real-time for voice clones

- **F5-TTS**: Real-time synthesis with emotional control
  - Model Size: ~1.8GB
  - Use Case: Real-time generation and emotional variations
  - Features: Emotion conditioning, fine-grained control
  - Performance: Real-time generation

#### Specialized Character Models
- **Baby Voice Models**: Custom trained models for child-like speech
- **Animal Sound Integration**: Hybrid models mixing speech with animal sounds
- **Celebrity Voice Banks**: Pre-trained celebrity impersonation models
- **Emotional Variants**: Models trained for specific emotional expressions

### Service Architecture

#### FastAPI Application Structure
```python
# TTS service structure
src/
├── main.py                    # FastAPI application entry point
├── models/                    # Pydantic data models
│   ├── requests.py           # TTS request models
│   ├── responses.py          # TTS response models
│   └── voice_config.py       # Voice configuration models
├── services/                  # Business logic
│   ├── tts_engine.py         # Core TTS generation
│   ├── voice_cloner.py       # Voice cloning logic
│   ├── audio_processor.py    # Audio post-processing
│   ├── character_voices.py   # Character voice management
│   └── emotion_controller.py # Emotional expression
├── models_integration/        # Model-specific integrations
│   ├── melotts_client.py     # MeloTTS integration
│   ├── fishspeech_client.py  # FishSpeech integration
│   └── f5tts_client.py       # F5-TTS integration
├── api/                      # API routes
│   ├── health.py            # Health check endpoints
│   ├── generate.py          # TTS generation endpoints
│   ├── voices.py            # Voice management endpoints
│   └── clone.py             # Voice cloning endpoints
├── audio/                    # Audio processing utilities
│   ├── preprocessing.py      # Audio input processing
│   ├── postprocessing.py     # Audio output optimization
│   └── format_conversion.py  # Audio format handling
└── config/                   # Configuration
    ├── settings.py           # Service settings
    ├── voice_profiles.py     # Character voice definitions
    └── model_configs.py      # Model configuration
```

### Data Models

#### Request Models
```python
class TTSGenerationRequest(BaseModel):
    text: str = Field(..., min_length=1, max_length=5000)
    voice_id: str = Field(..., description="Voice identifier or 'custom' for cloning")
    character_type: CharacterType
    emotional_context: EmotionalContext = EmotionalContext.NEUTRAL
    speech_rate: float = Field(1.0, ge=0.5, le=2.0)
    pitch_adjustment: float = Field(0.0, ge=-12.0, le=12.0)  # semitones
    output_format: AudioFormat = AudioFormat.WAV
    sample_rate: int = Field(44100, description="Audio sample rate")
    enhance_quality: bool = True

class VoiceCloningRequest(BaseModel):
    reference_audio: UploadFile = Field(..., description="Reference audio file")
    target_text: str = Field(..., min_length=1, max_length=1000)
    voice_name: str = Field(..., description="Name for the cloned voice")
    character_type: CharacterType
    training_steps: int = Field(100, ge=50, le=500)
    preserve_emotion: bool = True

class CharacterType(str, Enum):
    BABY = "baby"
    CHILD = "child"
    ADULT_MALE = "adult_male"
    ADULT_FEMALE = "adult_female"
    ANIMAL_CAT = "animal_cat"
    ANIMAL_DOG = "animal_dog"
    ANIMAL_BIRD = "animal_bird"
    ROBOT = "robot"
    CUSTOM = "custom"

class EmotionalContext(str, Enum):
    NEUTRAL = "neutral"
    HAPPY = "happy"
    ANGRY = "angry"
    SAD = "sad"
    EXCITED = "excited"
    CONFUSED = "confused"
    SARCASTIC = "sarcastic"
    PASSIONATE = "passionate"
    WHISPERING = "whispering"
    SHOUTING = "shouting"

class AudioFormat(str, Enum):
    WAV = "wav"
    MP3 = "mp3"
    FLAC = "flac"
    OGG = "ogg"
```

#### Response Models
```python
class TTSGenerationResponse(BaseModel):
    task_id: UUID
    status: TaskStatus
    audio_url: Optional[str] = None
    audio_metadata: Optional[AudioMetadata] = None
    generation_time: Optional[float] = None
    model_used: str
    voice_used: str
    error_message: Optional[str] = None

class AudioMetadata(BaseModel):
    duration: float  # seconds
    sample_rate: int
    channels: int
    bit_depth: int
    file_size: int  # bytes
    format: AudioFormat
    waveform_peaks: List[float]  # For visualization
    rms_level: float  # Audio level for normalization

class VoiceCloningResponse(BaseModel):
    task_id: UUID
    status: TaskStatus
    voice_id: Optional[str] = None
    voice_metadata: Optional[VoiceMetadata] = None
    sample_audio_url: Optional[str] = None
    training_time: Optional[float] = None
    quality_score: Optional[float] = None

class VoiceMetadata(BaseModel):
    voice_id: str
    voice_name: str
    character_type: CharacterType
    gender: str
    age_range: str
    accent: Optional[str] = None
    language: str
    emotional_range: List[EmotionalContext]
    created_date: datetime
    usage_count: int = 0
```

## API Endpoints

### Core TTS Endpoints
```python
# Primary TTS generation
POST /generate
Request: TTSGenerationRequest
Response: TTSGenerationResponse

# Batch TTS generation
POST /generate/batch
Request: List[TTSGenerationRequest] 
Response: List[TTSGenerationResponse]

# Stream TTS generation (real-time)
POST /generate/stream
Request: TTSGenerationRequest
Response: Audio stream

# Generate with SSML markup
POST /generate/ssml
Request: SSMLGenerationRequest
Response: TTSGenerationResponse
```

### Voice Management Endpoints
```python
# List available voices
GET /voices
Response: List[VoiceInfo]

# Get voice details
GET /voices/{voice_id}
Response: VoiceMetadata

# Preview voice with sample text
POST /voices/{voice_id}/preview
Request: VoicePreviewRequest
Response: AudioPreviewResponse

# Voice similarity search
POST /voices/search
Request: VoiceSimilarityRequest
Response: List[VoiceMatch]
```

### Voice Cloning Endpoints
```python
# Clone voice from audio sample
POST /clone
Request: VoiceCloningRequest (multipart/form-data)
Response: VoiceCloningResponse

# Get cloning progress
GET /clone/status/{task_id}
Response: CloningStatusResponse

# Test cloned voice
POST /clone/{voice_id}/test
Request: TestVoiceRequest
Response: TTSGenerationResponse

# Delete cloned voice
DELETE /clone/{voice_id}
Response: DeletionResponse
```

## Model Integration

### MeloTTS Integration
```python
class MeloTTSClient:
    def __init__(self, model_path: str, device: str = "cuda"):
        self.model = MeloTTSModel.load(model_path)
        self.device = device
        
    async def synthesize(
        self,
        text: str,
        speaker_id: str,
        language: str = "EN",
        speed: float = 1.0,
        noise_scale: float = 0.667,
        noise_scale_w: float = 0.8
    ) -> np.ndarray:
        """Generate speech using MeloTTS"""
        
    async def get_available_speakers(self, language: str) -> List[str]:
        """Get available speaker IDs for language"""
        
    def preprocess_text(self, text: str, language: str) -> str:
        """Preprocess text for optimal synthesis"""
```

### FishSpeech Integration
```python
class FishSpeechClient:
    def __init__(self, model_path: str):
        self.model = FishSpeechModel.load(model_path)
        
    async def clone_voice(
        self,
        reference_audio: bytes,
        target_text: str,
        steps: int = 100
    ) -> VoiceEmbedding:
        """Clone voice from reference audio"""
        
    async def synthesize_with_voice(
        self,
        text: str,
        voice_embedding: VoiceEmbedding,
        emotion: str = "neutral"
    ) -> np.ndarray:
        """Generate speech with cloned voice"""
        
    def extract_voice_features(self, audio: np.ndarray) -> VoiceFeatures:
        """Extract voice characteristics from audio"""
```

### Character Voice Profiles
```python
CHARACTER_VOICES = {
    "baby_politician": {
        "base_voice": "child_male_01",
        "pitch_shift": +8,  # Higher pitch for baby voice
        "speech_rate": 0.9,  # Slightly slower
        "emotional_default": "passionate",
        "vocal_fry": True,
        "lisp_probability": 0.3
    },
    
    "animal_ceo": {
        "base_voice": "adult_male_02", 
        "animal_sounds": True,
        "sound_mixing": 0.15,  # 15% animal sounds
        "pitch_variation": 1.5,  # More varied pitch
        "authoritative_tone": True
    },
    
    "confused_child": {
        "base_voice": "child_female_01",
        "uncertainty_markers": True,
        "question_intonation": 0.7,
        "speech_disfluencies": 0.2
    }
}
```

## Audio Processing Pipeline

### Input Processing
```python
class AudioPreprocessor:
    def normalize_input_audio(self, audio: np.ndarray) -> np.ndarray:
        """Normalize audio levels and remove noise"""
        
    def extract_speech_segments(self, audio: np.ndarray) -> List[AudioSegment]:
        """Extract clean speech segments from audio"""
        
    def enhance_audio_quality(self, audio: np.ndarray) -> np.ndarray:
        """Apply audio enhancement filters"""
```

### Output Processing
```python
class AudioPostprocessor:
    def apply_character_effects(
        self, 
        audio: np.ndarray, 
        character_type: CharacterType
    ) -> np.ndarray:
        """Apply character-specific audio effects"""
        
    def optimize_for_lipsync(self, audio: np.ndarray) -> np.ndarray:
        """Optimize audio for facial animation synchronization"""
        
    def add_emotional_coloring(
        self, 
        audio: np.ndarray, 
        emotion: EmotionalContext
    ) -> np.ndarray:
        """Apply emotional characteristics to speech"""
        
    def normalize_output_levels(self, audio: np.ndarray) -> np.ndarray:
        """Normalize final audio levels"""
```

## Performance Requirements

### Response Time Targets
- **Short Text** (≤50 words): < 2 seconds generation
- **Medium Text** (50-200 words): < 5 seconds generation
- **Long Text** (200+ words): < 10 seconds generation
- **Voice Cloning**: < 60 seconds for initial clone
- **Real-time Streaming**: < 0.5 second latency

### Audio Quality Standards
- **Sample Rate**: 44.1kHz (CD quality) minimum
- **Bit Depth**: 16-bit minimum, 24-bit preferred
- **Dynamic Range**: > 60dB
- **THD+N**: < 0.1%
- **Latency**: < 100ms for real-time applications

### Resource Requirements
- **GPU Memory**: 4-8GB for concurrent model loading
- **System RAM**: 8-16GB for audio processing buffers
- **CPU**: 4+ cores for audio processing
- **Storage**: 50GB for models and voice cache
- **Network**: Low latency for streaming scenarios

## Character Voice Implementation

### Baby/Child Voices
```python
class BabyVoiceProcessor:
    def create_baby_voice(self, base_audio: np.ndarray) -> np.ndarray:
        """Transform adult voice to sound like a baby"""
        # Pitch shifting (+6 to +12 semitones)
        # Formant shifting to simulate smaller vocal tract
        # Add vocal characteristics (breathiness, slight lisp)
        # Adjust speech timing and rhythm
        
    def add_child_speech_patterns(self, audio: np.ndarray) -> np.ndarray:
        """Add natural child speech patterns"""
        # Occasional mispronunciations
        # Variable speech rhythm
        # Emotional inflections
```

### Animal Character Voices
```python
class AnimalVoiceProcessor:
    def create_animal_hybrid_voice(
        self, 
        base_audio: np.ndarray, 
        animal_type: str
    ) -> np.ndarray:
        """Create hybrid human-animal voice"""
        # Mix in characteristic animal sounds
        # Adjust pitch patterns to match animal vocalizations
        # Add species-specific vocal characteristics
        
    def apply_animal_speech_patterns(
        self, 
        audio: np.ndarray, 
        animal_type: str
    ) -> np.ndarray:
        """Apply animal-specific speech patterns"""
```

## Error Handling & Reliability

### Error Categories
```python
class TTSError(Exception):
    """Base TTS service exception"""

class ModelLoadError(TTSError):
    """TTS model failed to load"""

class AudioProcessingError(TTSError):
    """Error during audio processing"""

class VoiceCloningError(TTSError):
    """Voice cloning operation failed"""

class UnsupportedLanguageError(TTSError):
    """Requested language not supported"""

class AudioFormatError(TTSError):
    """Unsupported audio format"""
```

### Quality Assurance
- **Audio Quality Metrics**: Automatic quality scoring
- **Voice Consistency**: Ensure consistent voice across generations
- **Pronunciation Accuracy**: Validate correct pronunciation
- **Emotional Appropriateness**: Check emotional expression matches context

### Fallback Strategies
- **Model Fallbacks**: Switch to alternative TTS models on failure
- **Voice Fallbacks**: Use similar voices if requested voice unavailable
- **Quality Degradation**: Reduce quality settings to ensure completion
- **Cache Utilization**: Use cached audio for repeated text

## Security & Privacy

### Data Protection
- **Audio Encryption**: Encrypt stored audio files
- **Temporary Storage**: Auto-delete temporary files after processing
- **Voice Model Security**: Protect custom voice models from unauthorized access
- **Input Sanitization**: Validate and sanitize text inputs

### Content Safety
- **Text Content Filtering**: Block inappropriate text content
- **Voice Abuse Prevention**: Prevent unauthorized voice cloning
- **Usage Monitoring**: Track and limit voice cloning usage
- **Consent Management**: Ensure proper consent for voice cloning

## Testing Strategy

### Unit Testing
- **Model Integration**: Test each TTS model integration
- **Audio Processing**: Validate audio processing pipelines
- **Voice Cloning**: Test voice cloning accuracy
- **Format Conversion**: Test audio format conversions

### Quality Testing
- **Perceptual Quality**: Automated audio quality metrics
- **Voice Similarity**: Test cloned voice accuracy
- **Emotional Expression**: Validate emotional audio characteristics
- **Character Consistency**: Test character voice consistency

### Performance Testing
- **Latency Testing**: Measure generation response times
- **Throughput Testing**: Test concurrent request handling
- **Memory Usage**: Monitor memory consumption patterns
- **Model Loading**: Test model switching performance

## MVP Implementation Scope

### Core MVP Features
1. **Basic TTS Generation**: Using MeloTTS for English
2. **Character Voices**: Baby and adult voice profiles
3. **Audio Processing**: Basic post-processing pipeline
4. **REST API**: Core generation and voice management endpoints
5. **Format Support**: WAV and MP3 output formats

### MVP Exclusions (Future Phases)
- Advanced voice cloning
- Multi-language support
- Real-time streaming
- Complex emotional expressions
- Animal voice hybrids
- SSML markup support

### Success Criteria
- Generate 30-second audio in < 3 seconds
- Audio quality suitable for video production
- Character voices distinguishable and appropriate
- 95%+ successful generation rate
- API response time < 200ms (excluding generation)