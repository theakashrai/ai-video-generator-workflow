# Image Generation Service PRD

## Service Overview

The Image Generation Service is a specialized microservice responsible for creating high-quality character avatars, backgrounds, and visual assets using state-of-the-art diffusion models. This service integrates with ComfyUI workflows and Stable Diffusion models to generate consistent, viral-ready visual content.

## Core Responsibilities

### Primary Functions
- **Character Avatar Generation**: Create unique character images from text descriptions
- **Background Scene Creation**: Generate appropriate backgrounds and environments
- **Style Consistency**: Maintain visual consistency across video frames
- **Character Customization**: Apply specific traits, ages, and characteristics
- **Multi-format Output**: Generate images in various resolutions and formats
- **Batch Processing**: Create multiple variations and angles simultaneously

### Business Logic
- Generate viral-ready character designs optimized for social media
- Ensure character consistency across multiple generations
- Apply trending visual styles and aesthetics
- Handle character aging and expression variations
- Implement brand safety and content appropriateness filters

## Technical Architecture

### AI Models Used

#### Primary Diffusion Models
- **Stable Diffusion XL (SDXL)**: High-resolution image generation
  - Model Size: ~6.9GB
  - Resolution: Up to 1024x1024 native, 2048x2048 upscaled
  - Use Case: Primary character and background generation
  - Performance: ~10-15 seconds per image on RTX 4070

- **Stable Diffusion 1.5**: Fast generation and LoRA compatibility
  - Model Size: ~4GB
  - Resolution: 512x512 native, upscalable
  - Use Case: Quick prototyping and LoRA-based customization
  - Performance: ~5-8 seconds per image

#### Specialized Models and LoRAs
- **Baby/Child Character LoRAs**: Specialized training for young characters
- **Animal Character LoRAs**: Anthropomorphic animal generation
- **Celebrity Likeness Models**: For parody and reference characters
- **Style Transfer Models**: Cartoon, 3D, photorealistic styles
- **Background Environment LoRAs**: Office settings, podcast studios, etc.

#### ComfyUI Workflow Integration
- **Advanced Workflows**: Complex multi-step generation pipelines
- **ControlNet Integration**: Precise pose and composition control
- **Inpainting Workflows**: Character modification and refinement
- **Upscaling Pipelines**: AI-enhanced resolution improvement

### Service Architecture

#### FastAPI Application Structure
```python
# Image generation service structure
src/
├── main.py                      # FastAPI application entry point
├── models/                      # Pydantic data models
│   ├── requests.py             # Image generation requests
│   ├── responses.py            # Image generation responses
│   ├── character_config.py     # Character configuration models
│   └── style_config.py         # Style and aesthetic models
├── services/                    # Business logic
│   ├── image_generator.py      # Core image generation
│   ├── character_manager.py    # Character consistency management
│   ├── style_controller.py     # Style application and transfer
│   ├── background_generator.py # Background scene generation
│   └── batch_processor.py      # Batch generation handling
├── integrations/               # External integrations
│   ├── comfyui_client.py      # ComfyUI API integration
│   ├── diffusion_models.py     # Direct model integrations
│   ├── controlnet_client.py    # ControlNet integration
│   └── upscaler_client.py      # AI upscaling integration
├── workflows/                  # ComfyUI workflow definitions
│   ├── character_workflows.py  # Character generation workflows
│   ├── background_workflows.py # Background generation workflows
│   ├── style_workflows.py      # Style transfer workflows
│   └── batch_workflows.py      # Batch processing workflows
├── api/                        # API routes
│   ├── health.py              # Health check endpoints
│   ├── generate.py            # Image generation endpoints
│   ├── characters.py          # Character management endpoints
│   ├── styles.py              # Style management endpoints
│   └── batch.py               # Batch processing endpoints
├── image_processing/           # Image processing utilities
│   ├── preprocessing.py        # Input image processing
│   ├── postprocessing.py       # Output image optimization
│   ├── format_conversion.py    # Image format handling
│   └── consistency_check.py    # Character consistency validation
└── config/                     # Configuration
    ├── settings.py             # Service configuration
    ├── model_configs.py        # Model configuration
    ├── character_presets.py    # Character presets
    └── style_presets.py        # Style presets
```

### Data Models

#### Request Models
```python
class ImageGenerationRequest(BaseModel):
    prompt: str = Field(..., min_length=10, max_length=2000)
    character_config: CharacterConfig
    style_config: StyleConfig = StyleConfig()
    background_type: BackgroundType = BackgroundType.AUTO
    output_config: OutputConfig = OutputConfig()
    consistency_reference: Optional[str] = None  # Previous character image for consistency
    batch_size: int = Field(1, ge=1, le=8)
    seed: Optional[int] = None

class CharacterConfig(BaseModel):
    character_type: CharacterType
    age_category: AgeCategory
    gender: Gender = Gender.NEUTRAL
    personality_traits: List[PersonalityTrait] = []
    physical_traits: PhysicalTraits = PhysicalTraits()
    clothing_style: ClothingStyle = ClothingStyle.CASUAL
    expression: Expression = Expression.NEUTRAL

class StyleConfig(BaseModel):
    art_style: ArtStyle = ArtStyle.REALISTIC
    color_palette: ColorPalette = ColorPalette.VIBRANT
    lighting_style: LightingStyle = LightingStyle.NATURAL
    render_style: RenderStyle = RenderStyle.HIGH_QUALITY
    mood: Mood = Mood.POSITIVE

class OutputConfig(BaseModel):
    resolution: Resolution = Resolution.HD_1080
    format: ImageFormat = ImageFormat.PNG
    quality: int = Field(95, ge=70, le=100)
    transparency: bool = False
    multiple_angles: bool = False
    include_variations: bool = False

# Enums for configuration
class CharacterType(str, Enum):
    BABY_HUMAN = "baby_human"
    CHILD_HUMAN = "child_human"
    ADULT_HUMAN = "adult_human"
    BABY_ANIMAL = "baby_animal"
    ADULT_ANIMAL = "adult_animal"
    ANTHROPOMORPHIC = "anthropomorphic"
    ROBOT = "robot"
    FANTASY = "fantasy"

class AgeCategory(str, Enum):
    INFANT = "infant"          # 0-2 years
    TODDLER = "toddler"        # 2-4 years  
    CHILD = "child"            # 4-12 years
    TEENAGER = "teenager"      # 12-18 years
    YOUNG_ADULT = "young_adult" # 18-30 years
    ADULT = "adult"            # 30-60 years
    SENIOR = "senior"          # 60+ years

class BackgroundType(str, Enum):
    AUTO = "auto"              # AI-selected based on character
    PODCAST_STUDIO = "podcast_studio"
    OFFICE_BOARDROOM = "office_boardroom"
    HOME_SETTING = "home_setting"
    OUTDOOR_SCENE = "outdoor_scene"
    ABSTRACT = "abstract"
    PLAIN_COLOR = "plain_color"
    CUSTOM = "custom"
```

#### Response Models
```python
class ImageGenerationResponse(BaseModel):
    task_id: UUID
    status: TaskStatus
    images: List[GeneratedImage] = []
    character_metadata: Optional[CharacterMetadata] = None
    generation_metadata: Optional[GenerationMetadata] = None
    error_message: Optional[str] = None

class GeneratedImage(BaseModel):
    image_id: str
    image_url: str
    thumbnail_url: str
    resolution: Tuple[int, int]
    format: ImageFormat
    file_size: int
    generation_seed: int
    character_consistency_score: float  # 0-1, how well it matches reference
    aesthetic_score: float  # 0-1, overall visual quality

class CharacterMetadata(BaseModel):
    character_id: str
    character_name: Optional[str] = None
    character_type: CharacterType
    age_category: AgeCategory
    dominant_colors: List[str]
    facial_features: FacialFeatures
    body_proportions: BodyProportions
    clothing_description: str
    pose_description: str

class GenerationMetadata(BaseModel):
    model_used: str
    workflow_used: str
    generation_time: float
    inference_steps: int
    guidance_scale: float
    prompt_processed: str
    negative_prompt: str
    loras_used: List[str]
    controlnet_used: Optional[str] = None
```

## API Endpoints

### Core Generation Endpoints
```python
# Primary image generation
POST /generate
Request: ImageGenerationRequest
Response: ImageGenerationResponse

# Character-consistent generation
POST /generate/consistent
Request: ConsistentGenerationRequest
Response: ImageGenerationResponse

# Background generation only
POST /generate/background
Request: BackgroundGenerationRequest
Response: ImageGenerationResponse

# Batch generation with variations
POST /generate/batch
Request: BatchGenerationRequest
Response: BatchGenerationResponse
```

### Character Management Endpoints
```python
# Create character profile
POST /characters
Request: CharacterCreationRequest
Response: CharacterProfile

# List character profiles
GET /characters
Response: List[CharacterProfile]

# Get character details
GET /characters/{character_id}
Response: CharacterProfile

# Update character profile
PUT /characters/{character_id}
Request: CharacterUpdateRequest
Response: CharacterProfile

# Generate character variations
POST /characters/{character_id}/variations
Request: VariationRequest
Response: ImageGenerationResponse
```

### Style Management Endpoints
```python
# List available styles
GET /styles
Response: List[StylePreset]

# Get style details
GET /styles/{style_id}
Response: StylePreset

# Apply style to existing image
POST /styles/{style_id}/apply
Request: StyleApplicationRequest
Response: ImageGenerationResponse

# Create custom style
POST /styles/custom
Request: CustomStyleRequest
Response: StylePreset
```

## ComfyUI Integration

### Workflow Management
```python
class ComfyUIClient:
    def __init__(self, base_url: str = "http://comfyui:8188"):
        self.base_url = base_url
        self.client = httpx.AsyncClient()
        
    async def execute_workflow(
        self, 
        workflow_data: Dict[str, Any],
        prompt_inputs: Dict[str, Any]
    ) -> WorkflowResult:
        """Execute ComfyUI workflow with parameters"""
        
    async def get_workflow_status(self, workflow_id: str) -> WorkflowStatus:
        """Check workflow execution status"""
        
    async def get_workflow_output(self, workflow_id: str) -> List[str]:
        """Retrieve workflow output images"""
        
    async def upload_image(self, image_data: bytes, filename: str) -> str:
        """Upload image for workflow processing"""
```

### Predefined Workflows
```python
CHARACTER_WORKFLOWS = {
    "baby_realistic": {
        "checkpoint": "sdxl_base.safetensors",
        "loras": ["baby_faces_v2.safetensors", "cute_expressions.safetensors"],
        "controlnet": "openpose_controlnet",
        "steps": 25,
        "cfg": 7.5,
        "sampler": "DPM++ 2M Karras"
    },
    
    "animal_anthropomorphic": {
        "checkpoint": "sd15_furry.safetensors", 
        "loras": ["anthropomorphic_animals.safetensors", "business_attire.safetensors"],
        "steps": 30,
        "cfg": 8.0,
        "sampler": "Euler a"
    },
    
    "character_consistent": {
        "checkpoint": "sdxl_base.safetensors",
        "controlnet": "ip_adapter_face",
        "reference_image": "input",
        "consistency_strength": 0.8,
        "steps": 20,
        "cfg": 6.0
    }
}
```

### Dynamic Workflow Generation
```python
class WorkflowGenerator:
    def generate_character_workflow(
        self, 
        request: ImageGenerationRequest
    ) -> Dict[str, Any]:
        """Generate optimized ComfyUI workflow for character request"""
        
    def optimize_for_consistency(
        self, 
        base_workflow: Dict[str, Any],
        reference_image: str
    ) -> Dict[str, Any]:
        """Modify workflow for character consistency"""
        
    def add_style_transfer_nodes(
        self, 
        workflow: Dict[str, Any],
        style_config: StyleConfig
    ) -> Dict[str, Any]:
        """Add style transfer processing to workflow"""
```

## Character Consistency System

### Consistency Management
```python
class CharacterConsistencyManager:
    def __init__(self):
        self.face_encoder = FaceEncoderModel()
        self.feature_extractor = FeatureExtractor()
        
    async def extract_character_features(
        self, 
        image: np.ndarray
    ) -> CharacterFeatures:
        """Extract consistent features from character image"""
        
    async def calculate_consistency_score(
        self, 
        reference_features: CharacterFeatures,
        generated_features: CharacterFeatures
    ) -> float:
        """Calculate how consistent generated character is with reference"""
        
    async def generate_consistent_character(
        self,
        prompt: str,
        reference_features: CharacterFeatures,
        consistency_strength: float = 0.8
    ) -> np.ndarray:
        """Generate character matching reference features"""
```

### Feature Tracking
```python
class CharacterFeatures(BaseModel):
    face_embedding: List[float]
    color_palette: List[str]
    age_features: Dict[str, float]
    clothing_features: Dict[str, Any]
    pose_features: Dict[str, float]
    style_features: Dict[str, Any]
    
class FeatureExtractor:
    def extract_facial_features(self, image: np.ndarray) -> Dict[str, float]:
        """Extract facial structure and features"""
        
    def extract_color_palette(self, image: np.ndarray) -> List[str]:
        """Extract dominant colors from image"""
        
    def extract_clothing_features(self, image: np.ndarray) -> Dict[str, Any]:
        """Identify clothing style and details"""
```

## Image Processing Pipeline

### Pre-processing
```python
class ImagePreprocessor:
    def prepare_input_image(self, image: bytes) -> np.ndarray:
        """Prepare uploaded image for processing"""
        
    def enhance_input_quality(self, image: np.ndarray) -> np.ndarray:
        """Enhance input image quality"""
        
    def extract_pose_information(self, image: np.ndarray) -> PoseData:
        """Extract pose data for ControlNet"""
```

### Post-processing
```python
class ImagePostprocessor:
    def upscale_image(
        self, 
        image: np.ndarray,
        target_resolution: Tuple[int, int]
    ) -> np.ndarray:
        """AI-enhanced image upscaling"""
        
    def apply_final_touches(
        self, 
        image: np.ndarray,
        character_type: CharacterType
    ) -> np.ndarray:
        """Apply character-specific final processing"""
        
    def optimize_for_video(self, image: np.ndarray) -> np.ndarray:
        """Optimize image for video composition"""
        
    def generate_variations(
        self, 
        base_image: np.ndarray,
        variation_count: int
    ) -> List[np.ndarray]:
        """Generate variations of base character"""
```

## Performance Requirements

### Generation Speed Targets
- **Single Character**: < 15 seconds (SDXL on RTX 4070)
- **Batch Generation** (4 images): < 45 seconds
- **Background Only**: < 8 seconds
- **Character Variations**: < 10 seconds per variation
- **Upscaling**: < 5 seconds for 2x upscale

### Quality Standards
- **Resolution**: Minimum 1024x1024, preferred 1536x1536
- **Detail Level**: High detail in facial features and clothing
- **Consistency**: >85% similarity score for character consistency
- **Aesthetic Quality**: AI-evaluated score >0.8
- **Color Accuracy**: Proper color reproduction and saturation

### Resource Requirements
- **GPU Memory**: 8-12GB VRAM for SDXL workflows
- **System RAM**: 16-32GB for image processing
- **Storage**: 100GB+ for models and generated images
- **CPU**: 8+ cores for image processing tasks

## Model Management

### Model Loading Strategy
```python
class ModelManager:
    def __init__(self):
        self.loaded_models = {}
        self.model_cache_size = 3  # Keep 3 models in memory
        
    async def load_model(self, model_name: str) -> bool:
        """Load diffusion model into memory"""
        
    async def unload_least_used_model(self) -> None:
        """Free memory by unloading unused models"""
        
    async def get_optimal_model(
        self, 
        request: ImageGenerationRequest
    ) -> str:
        """Select best model for generation request"""
```

### LoRA Management
```python
class LoRAManager:
    def list_available_loras(self) -> List[LoRAInfo]:
        """List available LoRA models"""
        
    def select_loras_for_character(
        self, 
        character_type: CharacterType
    ) -> List[str]:
        """Select appropriate LoRAs for character type"""
        
    def combine_loras(
        self, 
        loras: List[str],
        weights: List[float]
    ) -> LoRACombination:
        """Combine multiple LoRAs with specified weights"""
```

## Error Handling & Quality Control

### Quality Validation
```python
class ImageQualityValidator:
    def validate_generation_quality(self, image: np.ndarray) -> QualityReport:
        """Validate generated image meets quality standards"""
        
    def check_content_appropriateness(self, image: np.ndarray) -> bool:
        """Check image content is appropriate and safe"""
        
    def verify_character_consistency(
        self, 
        generated: np.ndarray,
        reference: np.ndarray
    ) -> float:
        """Verify character consistency between images"""
```

### Error Recovery
```python
class GenerationErrorHandler:
    def handle_generation_failure(
        self, 
        request: ImageGenerationRequest,
        error: Exception
    ) -> ImageGenerationResponse:
        """Handle generation failures with fallback strategies"""
        
    def retry_with_fallback_model(
        self, 
        request: ImageGenerationRequest
    ) -> ImageGenerationResponse:
        """Retry generation with simpler/faster model"""
```

## Security & Content Safety

### Content Filtering
- **NSFW Detection**: Automatic detection and filtering of inappropriate content
- **Brand Safety**: Ensure generated content is brand-safe
- **Copyright Compliance**: Avoid generating copyrighted characters without permission
- **Age Appropriateness**: Special handling for child character generation

### Data Protection
- **Image Encryption**: Encrypt stored images
- **Temporary Storage**: Auto-delete temporary generation files
- **Access Control**: Secure access to generated content
- **Audit Logging**: Log generation requests for compliance

## Testing Strategy

### Quality Testing
- **Visual Quality Metrics**: LPIPS, FID, CLIP scores
- **Character Consistency**: Automated similarity testing
- **Style Accuracy**: Validation of style transfer quality
- **Resolution Testing**: Upscaling quality validation

### Performance Testing
- **Generation Speed**: Benchmark generation times
- **Memory Usage**: Monitor GPU and system memory
- **Concurrent Processing**: Test multiple simultaneous generations
- **Model Loading**: Test model switching performance

### Integration Testing
- **ComfyUI Integration**: Validate workflow execution
- **Model Compatibility**: Test different model combinations
- **API Endpoints**: End-to-end API testing
- **Error Scenarios**: Test failure handling and recovery

## MVP Implementation Scope

### Core MVP Features
1. **Basic Character Generation**: SDXL-based character creation
2. **Simple Backgrounds**: Basic podcast studio and office backgrounds
3. **Character Types**: Baby human and adult human characters
4. **ComfyUI Integration**: Basic workflow execution
5. **REST API**: Core generation and character management endpoints

### MVP Exclusions (Future Phases)
- Advanced character consistency tracking
- Complex multi-character scenes
- Advanced style transfer
- Animal character generation
- Real-time generation
- Batch processing optimization

### Success Criteria
- Generate 1024x1024 character image in < 20 seconds
- Character consistency score > 80% across generations
- API uptime > 99%
- Generated images suitable for video production
- Support for 5+ concurrent generation requests