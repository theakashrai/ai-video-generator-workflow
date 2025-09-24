# API Gateway Service PRD

## Service Overview

The API Gateway Service serves as the central entry point and orchestration hub for the AI Video Generation microservices ecosystem. It handles request routing, authentication, rate limiting, workflow coordination, and provides a unified API interface for client applications.

## Core Responsibilities

### Primary Functions
- **Request Routing**: Intelligent routing to appropriate microservices
- **Authentication & Authorization**: Secure access control and user management
- **Rate Limiting**: Prevent abuse and ensure fair resource usage
- **Workflow Orchestration**: Coordinate multi-service video generation workflows
- **API Documentation**: Unified OpenAPI documentation for entire system
- **Monitoring & Analytics**: System-wide monitoring and usage analytics

### Business Logic
- Orchestrate complete video generation workflows
- Implement intelligent load balancing across service instances
- Provide unified error handling and response formatting
- Handle service discovery and health monitoring
- Implement caching strategies for improved performance

## Technical Architecture

### Core Technologies Used

#### Primary Framework
- **FastAPI**: High-performance async web framework
  - Features: Automatic OpenAPI docs, async support, dependency injection
  - Performance: >10,000 requests/second capability
  - Use Case: Main API server with advanced routing

- **Redis**: High-performance in-memory data store
  - Use Case: Session management, rate limiting, caching
  - Features: Pub/sub messaging, data persistence
  - Performance: Sub-millisecond latency

- **Nginx**: Reverse proxy and load balancer
  - Use Case: SSL termination, load balancing, static file serving
  - Features: High concurrency, compression, caching
  - Performance: >50,000 concurrent connections

#### Supporting Technologies
- **Consul**: Service discovery and configuration management
- **Prometheus**: Metrics collection and monitoring
- **Grafana**: Monitoring dashboards and alerting
- **Jaeger**: Distributed tracing for debugging

### Service Architecture

#### FastAPI Application Structure
```python
# API Gateway service structure
src/
├── main.py                     # FastAPI application entry point
├── models/                     # Pydantic data models
│   ├── requests.py            # Gateway request models
│   ├── responses.py           # Gateway response models
│   ├── workflow_models.py     # Workflow orchestration models
│   └── user_models.py         # User and authentication models
├── services/                   # Business logic
│   ├── orchestrator.py        # Workflow orchestration engine
│   ├── auth_service.py        # Authentication and authorization
│   ├── rate_limiter.py        # Rate limiting implementation
│   ├── service_discovery.py   # Service discovery and health checks
│   └── analytics_service.py   # Usage analytics and monitoring
├── routing/                    # Request routing logic
│   ├── router.py              # Main request router
│   ├── load_balancer.py       # Load balancing algorithms
│   ├── circuit_breaker.py     # Circuit breaker pattern
│   └── retry_handler.py       # Retry logic and backoff
├── middleware/                 # FastAPI middleware
│   ├── auth_middleware.py     # Authentication middleware
│   ├── cors_middleware.py     # CORS handling
│   ├── logging_middleware.py  # Request/response logging
│   └── metrics_middleware.py  # Metrics collection
├── workflows/                  # Workflow definitions
│   ├── video_generation.py    # Complete video generation workflow
│   ├── character_creation.py  # Character creation workflow
│   ├── batch_processing.py    # Batch processing workflows
│   └── workflow_engine.py     # Workflow execution engine
├── api/                       # API route definitions
│   ├── v1/                    # API version 1
│   │   ├── video.py          # Video generation endpoints
│   │   ├── characters.py     # Character management endpoints
│   │   ├── health.py         # Health check endpoints
│   │   └── admin.py          # Administrative endpoints
│   └── websocket/             # WebSocket endpoints
│       ├── status.py         # Real-time status updates
│       └── streaming.py      # Streaming responses
├── security/                  # Security implementations
│   ├── jwt_handler.py        # JWT token management
│   ├── permissions.py        # Permission definitions
│   ├── encryption.py         # Data encryption utilities
│   └── audit_logger.py       # Security audit logging
└── config/                    # Configuration management
    ├── settings.py           # Application settings
    ├── service_config.py     # Service endpoint configuration
    ├── rate_limits.py        # Rate limiting configuration
    └── workflow_config.py    # Workflow definitions
```

### Data Models

#### Request Models
```python
class VideoGenerationWorkflowRequest(BaseModel):
    # Unified request for complete video generation
    script_prompt: str = Field(..., min_length=10, max_length=1000)
    character_config: CharacterConfig
    voice_config: VoiceConfig = VoiceConfig()
    style_config: StyleConfig = StyleConfig()
    output_config: OutputConfig = OutputConfig()
    workflow_options: WorkflowOptions = WorkflowOptions()
    
class WorkflowOptions(BaseModel):
    priority: Priority = Priority.NORMAL
    quality_preset: QualityPreset = QualityPreset.BALANCED
    enable_preview: bool = True
    callback_url: Optional[str] = None
    webhook_events: List[WebhookEvent] = []
    retry_count: int = Field(3, ge=0, le=10)
    timeout_seconds: int = Field(300, ge=30, le=3600)

class BatchGenerationRequest(BaseModel):
    base_request: VideoGenerationWorkflowRequest
    variations: List[GenerationVariation]
    batch_config: BatchConfig = BatchConfig()
    
class GenerationVariation(BaseModel):
    variation_id: str
    parameter_overrides: Dict[str, Any]
    description: Optional[str] = None

class AuthenticationRequest(BaseModel):
    username: Optional[str] = None
    email: Optional[str] = None
    password: str
    remember_me: bool = False

# Enums
class Priority(str, Enum):
    LOW = "low"
    NORMAL = "normal"
    HIGH = "high"
    URGENT = "urgent"

class WebhookEvent(str, Enum):
    WORKFLOW_STARTED = "workflow_started"
    STEP_COMPLETED = "step_completed"
    WORKFLOW_COMPLETED = "workflow_completed"
    WORKFLOW_FAILED = "workflow_failed"
    QUALITY_CHECK_FAILED = "quality_check_failed"
```

#### Response Models
```python
class WorkflowResponse(BaseModel):
    workflow_id: UUID
    status: WorkflowStatus
    current_step: Optional[WorkflowStep] = None
    progress: WorkflowProgress
    result: Optional[VideoGenerationResult] = None
    error_details: Optional[ErrorDetails] = None
    estimated_completion: Optional[datetime] = None

class WorkflowProgress(BaseModel):
    overall_progress: float = Field(0.0, ge=0.0, le=100.0)
    current_step_progress: float = Field(0.0, ge=0.0, le=100.0)
    completed_steps: List[WorkflowStep] = []
    total_steps: int
    elapsed_time: float  # seconds
    estimated_remaining_time: Optional[float] = None

class VideoGenerationResult(BaseModel):
    video_url: str
    thumbnail_url: str
    preview_url: Optional[str] = None
    metadata: VideoMetadata
    generation_analytics: GenerationAnalytics
    quality_report: QualityReport

class ServiceHealthStatus(BaseModel):
    service_name: str
    status: HealthStatus
    response_time: float  # milliseconds
    last_check: datetime
    error_message: Optional[str] = None
    
class SystemHealthResponse(BaseModel):
    overall_status: HealthStatus
    services: List[ServiceHealthStatus]
    system_metrics: SystemMetrics
    checks_timestamp: datetime

# Enums
class WorkflowStatus(str, Enum):
    QUEUED = "queued"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"
    PAUSED = "paused"

class HealthStatus(str, Enum):
    HEALTHY = "healthy"
    DEGRADED = "degraded"
    UNHEALTHY = "unhealthy"
    UNKNOWN = "unknown"
```

## API Endpoints

### Core Workflow Endpoints
```python
# Complete video generation workflow
POST /api/v1/generate/video
Request: VideoGenerationWorkflowRequest
Response: WorkflowResponse

# Get workflow status and progress
GET /api/v1/workflows/{workflow_id}/status
Response: WorkflowResponse

# Cancel running workflow
DELETE /api/v1/workflows/{workflow_id}
Response: CancellationResponse

# Batch video generation
POST /api/v1/generate/batch
Request: BatchGenerationRequest
Response: BatchWorkflowResponse

# Get batch status
GET /api/v1/batch/{batch_id}/status
Response: BatchStatusResponse
```

### Authentication Endpoints
```python
# User authentication
POST /api/v1/auth/login
Request: AuthenticationRequest
Response: AuthenticationResponse

# Token refresh
POST /api/v1/auth/refresh
Request: RefreshTokenRequest
Response: AuthenticationResponse

# User logout
POST /api/v1/auth/logout
Request: LogoutRequest
Response: LogoutResponse

# User registration
POST /api/v1/auth/register
Request: UserRegistrationRequest
Response: RegistrationResponse
```

### System Management Endpoints
```python
# System health check
GET /api/v1/health
Response: SystemHealthResponse

# Individual service health
GET /api/v1/health/{service_name}
Response: ServiceHealthStatus

# System metrics
GET /api/v1/metrics
Response: SystemMetricsResponse

# Service configuration
GET /api/v1/config/services
Response: ServiceConfigurationResponse

# Update service configuration
PUT /api/v1/config/services/{service_name}
Request: ServiceConfigUpdate
Response: ConfigUpdateResponse
```

### WebSocket Endpoints
```python
# Real-time workflow status updates
WS /api/v1/ws/workflows/{workflow_id}
Events: WorkflowStatusEvent, ProgressUpdateEvent, CompletionEvent

# System-wide monitoring
WS /api/v1/ws/system/monitoring
Events: ServiceStatusEvent, MetricsUpdateEvent, AlertEvent

# User notification stream
WS /api/v1/ws/notifications
Events: NotificationEvent, SystemAnnouncementEvent
```

## Workflow Orchestration

### Workflow Engine
```python
class WorkflowOrchestrator:
    def __init__(self):
        self.service_registry = ServiceRegistry()
        self.queue_manager = QueueManager()
        self.circuit_breaker = CircuitBreaker()
        
    async def execute_video_generation_workflow(
        self,
        request: VideoGenerationWorkflowRequest
    ) -> WorkflowResponse:
        """Execute complete video generation workflow"""
        
    async def coordinate_workflow_steps(
        self,
        workflow: Workflow,
        context: WorkflowContext
    ) -> WorkflowResult:
        """Coordinate execution of workflow steps"""
        
    async def handle_step_failure(
        self,
        failed_step: WorkflowStep,
        error: Exception,
        context: WorkflowContext
    ) -> RecoveryAction:
        """Handle individual step failures with recovery strategies"""

class WorkflowDefinition:
    """Standard video generation workflow definition"""
    
    STEPS = [
        WorkflowStep(
            name="script_generation",
            service="script-service",
            endpoint="/generate",
            timeout=30,
            retry_count=3
        ),
        WorkflowStep(
            name="text_to_speech",
            service="tts-service", 
            endpoint="/generate",
            timeout=60,
            retry_count=2,
            depends_on=["script_generation"]
        ),
        WorkflowStep(
            name="image_generation",
            service="image-service",
            endpoint="/generate",
            timeout=120,
            retry_count=2,
            depends_on=["script_generation"]
        ),
        WorkflowStep(
            name="lip_sync_animation",
            service="animation-service",
            endpoint="/animate",
            timeout=180,
            retry_count=1,
            depends_on=["text_to_speech", "image_generation"]
        ),
        WorkflowStep(
            name="video_assembly",
            service="video-service",
            endpoint="/compose",
            timeout=240,
            retry_count=1,
            depends_on=["lip_sync_animation"]
        )
    ]
```

### Service Communication
```python
class ServiceClient:
    def __init__(self, service_name: str):
        self.service_name = service_name
        self.base_url = self.discover_service_url(service_name)
        self.client = httpx.AsyncClient()
        self.circuit_breaker = CircuitBreaker()
        
    async def make_request(
        self,
        endpoint: str,
        request_data: Any,
        timeout: int = 30
    ) -> ServiceResponse:
        """Make request to microservice with circuit breaker"""
        
    async def discover_service_url(self, service_name: str) -> str:
        """Discover service URL through service registry"""
        
    async def health_check(self) -> HealthStatus:
        """Check service health status"""

class LoadBalancer:
    def __init__(self):
        self.service_instances = {}
        self.load_balancing_strategy = RoundRobinStrategy()
        
    async def get_service_instance(
        self,
        service_name: str
    ) -> ServiceInstance:
        """Get optimal service instance using load balancing"""
        
    async def update_service_health(
        self,
        service_name: str,
        instance_id: str,
        health_status: HealthStatus
    ) -> None:
        """Update service instance health status"""
```

## Authentication & Authorization

### JWT Authentication
```python
class JWTHandler:
    def __init__(self, secret_key: str):
        self.secret_key = secret_key
        self.algorithm = "HS256"
        
    def create_access_token(
        self,
        user_data: UserData,
        expires_delta: Optional[timedelta] = None
    ) -> str:
        """Create JWT access token"""
        
    def verify_token(self, token: str) -> TokenPayload:
        """Verify and decode JWT token"""
        
    def refresh_token(self, refresh_token: str) -> str:
        """Generate new access token from refresh token"""

class AuthenticationService:
    def __init__(self):
        self.jwt_handler = JWTHandler(settings.SECRET_KEY)
        self.user_store = UserStore()
        
    async def authenticate_user(
        self,
        credentials: AuthenticationRequest
    ) -> AuthenticationResult:
        """Authenticate user credentials"""
        
    async def authorize_request(
        self,
        token: str,
        required_permissions: List[Permission]
    ) -> AuthorizationResult:
        """Authorize request with permissions check"""
```

### Rate Limiting
```python
class RateLimiter:
    def __init__(self, redis_client: Redis):
        self.redis = redis_client
        
    async def check_rate_limit(
        self,
        user_id: str,
        endpoint: str,
        limit_config: RateLimitConfig
    ) -> RateLimitResult:
        """Check if request is within rate limits"""
        
    async def increment_usage(
        self,
        user_id: str,
        endpoint: str
    ) -> None:
        """Increment usage counter for user/endpoint"""
        
    async def get_usage_stats(
        self,
        user_id: str,
        time_window: timedelta
    ) -> UsageStats:
        """Get usage statistics for user"""

# Rate limiting configurations
RATE_LIMITS = {
    "video_generation": {
        "requests_per_minute": 5,
        "requests_per_hour": 50,
        "requests_per_day": 200
    },
    "batch_generation": {
        "requests_per_hour": 10,
        "requests_per_day": 50
    },
    "preview_generation": {
        "requests_per_minute": 20,
        "requests_per_hour": 200
    }
}
```

## Monitoring & Analytics

### Metrics Collection
```python
class MetricsCollector:
    def __init__(self):
        self.prometheus_client = PrometheusClient()
        
    async def record_request_metrics(
        self,
        endpoint: str,
        method: str,
        status_code: int,
        response_time: float
    ) -> None:
        """Record API request metrics"""
        
    async def record_workflow_metrics(
        self,
        workflow_type: str,
        step_name: str,
        execution_time: float,
        success: bool
    ) -> None:
        """Record workflow execution metrics"""
        
    async def record_service_metrics(
        self,
        service_name: str,
        endpoint: str,
        response_time: float,
        error_count: int
    ) -> None:
        """Record service communication metrics"""

class AnalyticsService:
    def __init__(self):
        self.metrics_store = MetricsStore()
        
    async def generate_usage_report(
        self,
        time_period: TimePeriod,
        user_id: Optional[str] = None
    ) -> UsageReport:
        """Generate usage analytics report"""
        
    async def analyze_workflow_performance(
        self,
        workflow_type: str,
        time_period: TimePeriod
    ) -> PerformanceReport:
        """Analyze workflow performance trends"""
        
    async def detect_anomalies(
        self,
        metrics: List[Metric],
        threshold: float
    ) -> List[Anomaly]:
        """Detect performance anomalies"""
```

### Health Monitoring
```python
class HealthMonitor:
    def __init__(self):
        self.service_registry = ServiceRegistry()
        self.alert_manager = AlertManager()
        
    async def check_all_services(self) -> SystemHealthStatus:
        """Check health of all registered services"""
        
    async def monitor_service_health(
        self,
        service_name: str,
        check_interval: int = 30
    ) -> None:
        """Continuously monitor service health"""
        
    async def handle_service_failure(
        self,
        service_name: str,
        failure_details: FailureDetails
    ) -> None:
        """Handle service failure with alerts and recovery"""

class AlertManager:
    def send_alert(
        self,
        alert_type: AlertType,
        message: str,
        severity: Severity
    ) -> None:
        """Send system alert to administrators"""
```

## Error Handling & Resilience

### Circuit Breaker Pattern
```python
class CircuitBreaker:
    def __init__(self, failure_threshold: int = 5, recovery_timeout: int = 60):
        self.failure_threshold = failure_threshold
        self.recovery_timeout = recovery_timeout
        self.failure_count = 0
        self.last_failure_time = None
        self.state = CircuitState.CLOSED
        
    async def call(self, func: Callable, *args, **kwargs) -> Any:
        """Execute function with circuit breaker protection"""
        
    def record_success(self) -> None:
        """Record successful operation"""
        
    def record_failure(self) -> None:
        """Record failed operation"""
```

### Retry Mechanisms
```python
class RetryHandler:
    def __init__(self):
        self.backoff_strategy = ExponentialBackoff()
        
    async def retry_with_backoff(
        self,
        func: Callable,
        max_retries: int = 3,
        exceptions: Tuple[Exception, ...] = (Exception,)
    ) -> Any:
        """Retry function with exponential backoff"""
        
    def should_retry(
        self,
        exception: Exception,
        attempt: int,
        max_retries: int
    ) -> bool:
        """Determine if operation should be retried"""
```

## Security Implementation

### Security Middleware
```python
class SecurityMiddleware:
    async def __call__(self, request: Request, call_next):
        # CORS handling
        # XSS protection
        # Rate limiting
        # Authentication validation
        # Request sanitization
        pass

class CORSMiddleware:
    def __init__(self, allowed_origins: List[str]):
        self.allowed_origins = allowed_origins
        
    async def __call__(self, request: Request, call_next):
        """Handle CORS for cross-origin requests"""
        pass
```

### Data Encryption
```python
class EncryptionService:
    def __init__(self, encryption_key: str):
        self.fernet = Fernet(encryption_key.encode())
        
    def encrypt_sensitive_data(self, data: str) -> str:
        """Encrypt sensitive data"""
        
    def decrypt_sensitive_data(self, encrypted_data: str) -> str:
        """Decrypt sensitive data"""
```

## Performance Requirements

### Response Time Targets
- **Workflow Initiation**: < 200ms
- **Status Queries**: < 100ms
- **Service Routing**: < 50ms
- **Authentication**: < 100ms
- **Health Checks**: < 50ms

### Throughput Targets
- **Concurrent Workflows**: 100+ simultaneous workflows
- **API Requests**: 1,000+ requests/second
- **WebSocket Connections**: 500+ concurrent connections
- **Service Communications**: 5,000+ requests/second

### Resource Requirements
- **CPU**: 8+ cores for high concurrency
- **Memory**: 16-32GB RAM for caching and queuing
- **Network**: High bandwidth for service communication
- **Storage**: SSD storage for logs and temporary data

## Testing Strategy

### Load Testing
- **API Endpoint Testing**: Test all endpoints under load
- **Workflow Orchestration**: Test complex workflow execution
- **Concurrent User Testing**: Multiple simultaneous users
- **Service Communication**: Inter-service communication testing

### Security Testing
- **Authentication Testing**: Auth mechanism validation
- **Authorization Testing**: Permission system testing
- **Rate Limiting Testing**: Rate limit enforcement
- **Input Validation**: Request sanitization testing

### Integration Testing
- **Service Integration**: End-to-end service communication
- **Workflow Testing**: Complete workflow execution
- **Error Handling**: Failure scenario testing
- **Recovery Testing**: System recovery validation

## MVP Implementation Scope

### Core MVP Features
1. **Basic Request Routing**: Route requests to appropriate services
2. **Simple Workflow Orchestration**: Execute basic video generation workflow
3. **JWT Authentication**: Basic user authentication system
4. **Health Monitoring**: Service health checks and monitoring
5. **REST API**: Core endpoints for workflow management

### MVP Exclusions (Future Phases)
- Advanced load balancing algorithms
- Complex retry and circuit breaker patterns
- Comprehensive analytics and reporting
- Advanced security features
- WebSocket real-time updates
- Service mesh integration

### Success Criteria
- Route 95%+ of requests successfully
- Execute complete video generation workflows
- Handle 50+ concurrent requests
- Authenticate users securely
- Monitor service health effectively