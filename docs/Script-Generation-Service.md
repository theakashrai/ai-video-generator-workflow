# Script Generation Service PRD

## Service Overview

The Script Generation Service is a specialized microservice responsible for converting user prompts into engaging video scripts using advanced Large Language Models (LLMs). This service leverages Ollama for local model serving and provides high-quality content generation capabilities.

## Core Responsibilities

### Primary Functions
- **Script Generation**: Transform user prompts into structured video scripts
- **Content Templates**: Apply viral content patterns and frameworks
- **Multi-language Support**: Generate scripts in multiple languages
- **Content Optimization**: Optimize scripts for specific video durations and styles
- **Personality Application**: Apply character personalities and speaking styles

### Business Logic
- Generate scripts optimized for viral social media content
- Apply trending content patterns (baby politician rants, animal CEO meetings)
- Ensure appropriate content length for target video duration
- Maintain consistency with character personality traits
- Handle content moderation and filtering

## Technical Architecture

### AI Models Used

#### Primary Models
- **Llama 3.1-8B-Instruct**: Main script generation model
  - Model Size: ~4.6GB
  - Use Case: General purpose script generation
  - Performance: ~2-5 seconds generation time

- **Mistral-Nemo-12B**: Complex reasoning and creative tasks
  - Model Size: ~7.2GB  
  - Use Case: Advanced creative writing and complex scenarios
  - Performance: ~3-8 seconds generation time

#### Model Management
- **Ollama Integration**: Local model serving and management
- **Dynamic Loading**: Load models on-demand based on request complexity
- **Model Caching**: Keep frequently used models in memory
- **Fallback Strategy**: Multiple model options for reliability

### Service Architecture

#### FastAPI Application Structure
```python
# Core service structure
src/
├── main.py                 # FastAPI application entry point
├── models/                 # Pydantic data models
│   ├── requests.py        # API request models
│   ├── responses.py       # API response models
│   └── internal.py        # Internal data structures
├── services/              # Business logic
│   ├── script_generator.py    # Main generation logic
│   ├── ollama_client.py      # Ollama integration
│   ├── template_manager.py   # Content templates
│   └── content_validator.py  # Content filtering
├── api/                   # API routes
│   ├── health.py         # Health check endpoints
│   ├── generate.py       # Generation endpoints
│   └── models.py         # Model management endpoints
├── config/               # Configuration management
│   ├── settings.py       # Application settings
│   └── prompts.py        # Prompt templates
└── utils/                # Utilities
    ├── logging.py        # Structured logging
    └── exceptions.py     # Custom exceptions
```

### Data Models

#### Request Models
```python
class ScriptGenerationRequest(BaseModel):
    prompt: str = Field(..., min_length=10, max_length=1000)
    character_type: CharacterType
    personality_traits: List[PersonalityTrait] = []
    target_duration: int = Field(30, ge=10, le=300)  # seconds
    language: Language = Language.ENGLISH
    content_style: ContentStyle = ContentStyle.VIRAL
    temperature: float = Field(0.7, ge=0.1, le=1.0)
    max_tokens: int = Field(500, ge=100, le=2000)

class CharacterType(str, Enum):
    BABY_POLITICIAN = "baby_politician"
    ANIMAL_CEO = "animal_CEO"
    CHILD_PHILOSOPHER = "child_philosopher"
    PET_INFLUENCER = "pet_influencer"
    CUSTOM = "custom"

class PersonalityTrait(str, Enum):
    ANGRY = "angry"
    EXCITED = "excited"
    CONFUSED = "confused"
    SARCASTIC = "sarcastic"
    PASSIONATE = "passionate"
    WISE = "wise"

class ContentStyle(str, Enum):
    VIRAL = "viral"
    EDUCATIONAL = "educational"
    COMEDY = "comedy"
    DOCUMENTARY = "documentary"
```

#### Response Models
```python
class ScriptGenerationResponse(BaseModel):
    task_id: UUID
    status: TaskStatus
    script: Optional[GeneratedScript] = None
    error_message: Optional[str] = None
    generation_time: Optional[float] = None
    model_used: Optional[str] = None

class GeneratedScript(BaseModel):
    text: str
    word_count: int
    estimated_duration: float  # seconds
    character_metadata: CharacterMetadata
    content_tags: List[str]
    confidence_score: float

class CharacterMetadata(BaseModel):
    character_name: str
    character_age: Optional[str] = None
    speaking_style: str
    personality_summary: str
    emotional_tone: str
```

## API Endpoints

### Core Generation Endpoints
```python
# Primary generation endpoint
POST /generate
Request: ScriptGenerationRequest
Response: ScriptGenerationResponse

# Batch generation for multiple variations
POST /generate/batch
Request: List[ScriptGenerationRequest]
Response: List[ScriptGenerationResponse]

# Stream generation (real-time script generation)
POST /generate/stream
Request: ScriptGenerationRequest
Response: Server-Sent Events with partial script updates
```

### Model Management Endpoints
```python
# List available models
GET /models
Response: List[ModelInfo]

# Load specific model
POST /models/{model_name}/load
Response: ModelLoadResponse

# Get model status
GET /models/{model_name}/status
Response: ModelStatusResponse

# Unload model to free memory
POST /models/{model_name}/unload
Response: ModelUnloadResponse
```

### Utility Endpoints
```python
# Health check
GET /health
Response: HealthCheckResponse

# Service metrics
GET /metrics
Response: ServiceMetrics

# Content templates
GET /templates
Response: List[ContentTemplate]

# Validate script content
POST /validate
Request: ScriptValidationRequest
Response: ScriptValidationResponse
```

## Content Generation Strategy

### Prompt Engineering

#### Base Prompt Templates
```python
VIRAL_CONTENT_PROMPTS = {
    "baby_politician": """
    You are a highly intelligent baby who has strong opinions about {topic}.
    Generate a passionate rant as if you're a baby politician giving a speech.
    
    Style Guidelines:
    - Use simple vocabulary but complex ideas
    - Show righteous indignation about the topic
    - Include baby-like reactions and gestures
    - Make it entertaining and shareable
    - Target duration: {duration} seconds
    
    Topic: {user_prompt}
    Character traits: {personality_traits}
    
    Generate the script:
    """,
    
    "animal_ceo": """
    You are a {animal_type} who is the CEO of a major corporation.
    Create a boardroom presentation script about {topic}.
    
    Style Guidelines:
    - Blend animal behaviors with corporate speak
    - Include species-specific mannerisms
    - Make it absurd but believable
    - Focus on viral potential
    - Target duration: {duration} seconds
    
    Topic: {user_prompt}
    Animal: {animal_type}
    Personality: {personality_traits}
    
    Generate the script:
    """
}
```

#### Dynamic Prompt Assembly
- **Context Injection**: Add relevant context based on character type
- **Personality Integration**: Weave personality traits into prompts
- **Duration Optimization**: Adjust content length for target duration
- **Style Adaptation**: Modify tone and structure for content style

### Content Optimization

#### Script Structure
1. **Hook** (0-3 seconds): Attention-grabbing opening
2. **Setup** (3-8 seconds): Context and character introduction
3. **Main Content** (8-25 seconds): Core message/rant/presentation
4. **Climax** (25-28 seconds): Peak emotional moment
5. **Payoff** (28-30 seconds): Memorable conclusion

#### Quality Metrics
- **Engagement Score**: Predicted viral potential (0-1)
- **Duration Accuracy**: How well script matches target length
- **Character Consistency**: Alignment with chosen character type
- **Content Safety**: Appropriate content filtering score

## Model Integration

### Ollama Client Implementation
```python
class OllamaClient:
    def __init__(self, base_url: str = "http://ollama:11434"):
        self.base_url = base_url
        self.client = httpx.AsyncClient()
    
    async def generate_script(
        self, 
        prompt: str, 
        model: str = "llama3.1:8b",
        temperature: float = 0.7,
        max_tokens: int = 500
    ) -> GenerationResult:
        """Generate script using Ollama API"""
        
    async def list_models(self) -> List[str]:
        """List available models in Ollama"""
        
    async def load_model(self, model_name: str) -> bool:
        """Load model into memory"""
        
    async def get_model_info(self, model_name: str) -> ModelInfo:
        """Get model information and status"""
```

### Model Selection Strategy
```python
class ModelSelector:
    def select_model(self, request: ScriptGenerationRequest) -> str:
        """Select optimal model based on request complexity"""
        if request.content_style == ContentStyle.VIRAL:
            return "llama3.1:8b"  # Fast, good for viral content
        elif request.target_duration > 60:
            return "mistral-nemo:12b"  # Better for longer content
        else:
            return "llama3.1:8b"  # Default choice
```

## Performance Requirements

### Response Time Targets
- **Simple Scripts** (≤30 seconds): < 3 seconds generation
- **Complex Scripts** (30-120 seconds): < 8 seconds generation  
- **Batch Requests**: < 15 seconds for 5 variations
- **Model Loading**: < 30 seconds for cold start

### Resource Requirements
- **Memory**: 8-12GB RAM for model loading
- **GPU**: Optional but recommended for faster inference
- **CPU**: 4+ cores for concurrent request handling
- **Storage**: 15GB for models and cache

### Scalability Targets
- **Concurrent Requests**: Handle 10+ simultaneous generations
- **Throughput**: 100+ scripts per hour per instance
- **Model Switching**: < 5 seconds between models
- **Memory Management**: Efficient model caching and cleanup

## Error Handling & Reliability

### Error Categories
```python
class ScriptGenerationError(Exception):
    """Base exception for script generation errors"""

class ModelNotAvailableError(ScriptGenerationError):
    """Model is not loaded or accessible"""

class ContentFilterError(ScriptGenerationError):
    """Generated content failed safety filters"""

class GenerationTimeoutError(ScriptGenerationError):
    """Generation took too long"""

class InvalidPromptError(ScriptGenerationError):
    """User prompt is invalid or inappropriate"""
```

### Retry Strategy
- **Model Failures**: Retry with fallback model
- **Timeout Handling**: Progressive timeout increases
- **Content Filtering**: Re-generate with adjusted parameters
- **Rate Limiting**: Exponential backoff for overloaded models

### Monitoring & Alerting
- **Generation Success Rate**: Target >95%
- **Average Response Time**: Monitor trends and spikes
- **Model Health**: Track model availability and performance
- **Content Quality**: Monitor confidence scores and user feedback

## Security & Content Safety

### Content Moderation
- **Input Filtering**: Validate and sanitize user prompts
- **Output Filtering**: Check generated content for inappropriate material
- **Profanity Detection**: Block explicit language where inappropriate
- **Bias Mitigation**: Monitor for and reduce harmful biases

### Data Privacy
- **No Data Retention**: Don't store user prompts or generated scripts
- **Local Processing**: All generation happens locally
- **Request Logging**: Log only metadata, not content
- **Anonymization**: Remove any PII from logs

## Testing Strategy

### Unit Testing
- **Model Integration**: Mock Ollama responses for testing
- **Prompt Templates**: Validate template rendering
- **Content Validation**: Test filtering and safety checks
- **Error Handling**: Comprehensive error scenario testing

### Integration Testing
- **End-to-End**: Full generation pipeline testing
- **Model Performance**: Test with actual models
- **Load Testing**: Concurrent request handling
- **Fallback Testing**: Model failure scenarios

### Performance Testing
- **Benchmark Scripts**: Standard test cases for performance
- **Memory Profiling**: Monitor memory usage patterns
- **Latency Testing**: Response time under various loads
- **Model Comparison**: Performance across different models

## MVP Implementation Scope

### Core MVP Features
1. **Basic Script Generation**: Single character types (baby politician)
2. **Ollama Integration**: Llama 3.1-8B model support
3. **Simple Templates**: 3-5 viral content templates
4. **Duration Targeting**: 30-second script optimization
5. **REST API**: Core generation and health endpoints

### MVP Exclusions (Future Phases)
- Advanced personality traits
- Multi-language support  
- Voice cloning integration
- Complex content templates
- Batch processing
- Streaming generation
- Advanced content filtering

### Success Criteria
- Generate 30-second script in < 5 seconds
- 90%+ successful generation rate
- Scripts meet target duration ±20%
- Character consistency across generations
- API response time < 100ms (excluding generation)