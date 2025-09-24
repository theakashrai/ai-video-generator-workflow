# Shared Infrastructure Services PRD

## Overview

The Shared Infrastructure Services provide common functionality and resources used across all microservices in the AI Video Generation platform. These services handle model management, storage, monitoring, configuration, and deployment infrastructure.

## Core Services

### 1. Model Management Service

#### Responsibilities
- **AI Model Lifecycle Management**: Download, update, and version AI models
- **Model Serving**: Provide centralized model serving capabilities
- **Resource Optimization**: Manage GPU memory and model loading
- **Model Registry**: Catalog and metadata management for all AI models
- **Performance Monitoring**: Track model performance and usage metrics

#### Key Features
```python
class ModelManagerService:
    """Centralized AI model management service"""
    
    async def download_model(
        self,
        model_id: str,
        version: str = "latest"
    ) -> ModelDownloadResult:
        """Download and install AI model"""
        
    async def load_model(
        self,
        model_id: str,
        device: str = "auto"
    ) -> ModelInstance:
        """Load model into memory for serving"""
        
    async def serve_model(
        self,
        model_id: str,
        request_data: Any
    ) -> ModelResponse:
        """Serve model inference requests"""
        
    async def update_model(
        self,
        model_id: str,
        new_version: str
    ) -> UpdateResult:
        """Update model to new version"""
```

#### Supported Models
- **LLM Models**: Llama 3.1, Mistral-Nemo, custom fine-tuned models
- **TTS Models**: MeloTTS, FishSpeech, F5-TTS
- **Image Models**: Stable Diffusion XL, LoRA models
- **Animation Models**: ComfyUI-LatentSync, HunyuanVideo
- **Video Models**: Real-ESRGAN, RIFE, enhancement models

### 2. Storage Service

#### Responsibilities
- **File Management**: Store and retrieve generated assets
- **Asset Versioning**: Track asset versions and changes
- **Storage Optimization**: Implement compression and deduplication
- **Backup and Recovery**: Automated backup strategies
- **CDN Integration**: Content delivery network integration

#### Architecture
```python
class StorageService:
    """Unified storage management service"""
    
    async def store_asset(
        self,
        asset_data: bytes,
        asset_type: AssetType,
        metadata: AssetMetadata
    ) -> StorageResult:
        """Store asset with metadata"""
        
    async def retrieve_asset(
        self,
        asset_id: str
    ) -> AssetData:
        """Retrieve asset by ID"""
        
    async def delete_asset(
        self,
        asset_id: str,
        permanent: bool = False
    ) -> DeletionResult:
        """Delete asset (soft delete by default)"""
        
    async def generate_presigned_url(
        self,
        asset_id: str,
        expiration: int = 3600
    ) -> str:
        """Generate temporary access URL"""
```

#### Storage Backends
- **Local Storage**: Development environment file storage
- **MinIO**: S3-compatible object storage for production
- **Redis**: Temporary asset caching and session storage
- **PostgreSQL**: Asset metadata and indexing

### 3. Configuration Service

#### Responsibilities
- **Centralized Configuration**: Manage all service configurations
- **Environment Management**: Handle different deployment environments
- **Feature Flags**: Dynamic feature enabling/disabling
- **Secret Management**: Secure handling of sensitive configuration
- **Configuration Validation**: Validate configuration integrity

#### Implementation
```python
class ConfigurationService:
    """Centralized configuration management"""
    
    def get_service_config(
        self,
        service_name: str,
        environment: str = "production"
    ) -> ServiceConfig:
        """Get configuration for specific service"""
        
    def update_config(
        self,
        config_path: str,
        new_value: Any,
        environment: str = "production"
    ) -> UpdateResult:
        """Update configuration value"""
        
    def get_feature_flag(
        self,
        flag_name: str,
        default: bool = False
    ) -> bool:
        """Check if feature flag is enabled"""
        
    def validate_configuration(
        self,
        config: Dict[str, Any]
    ) -> ValidationResult:
        """Validate configuration integrity"""
```

### 4. Monitoring and Observability Service

#### Responsibilities
- **Metrics Collection**: Gather system and application metrics
- **Log Aggregation**: Centralized logging from all services
- **Distributed Tracing**: Track requests across microservices
- **Alerting**: Automated alerting on system issues
- **Dashboards**: Real-time monitoring dashboards

#### Components
```python
class MonitoringService:
    """Comprehensive system monitoring"""
    
    def collect_metrics(
        self,
        service_name: str,
        metrics: Dict[str, float]
    ) -> None:
        """Collect metrics from service"""
        
    def log_event(
        self,
        event: LogEvent,
        correlation_id: str
    ) -> None:
        """Log event with correlation tracking"""
        
    def create_alert(
        self,
        alert_rule: AlertRule,
        threshold: float
    ) -> AlertRule:
        """Create monitoring alert rule"""
        
    def get_service_health(
        self,
        service_name: str
    ) -> HealthMetrics:
        """Get current service health metrics"""
```

#### Monitoring Stack
- **Prometheus**: Metrics collection and storage
- **Grafana**: Visualization and dashboards
- **Jaeger**: Distributed tracing
- **ELK Stack**: Elasticsearch, Logstash, Kibana for logging
- **AlertManager**: Alert routing and notification

### 5. Queue Management Service

#### Responsibilities
- **Task Queuing**: Manage asynchronous task processing
- **Workflow Orchestration**: Coordinate multi-step workflows
- **Priority Management**: Handle task prioritization
- **Dead Letter Queues**: Handle failed task processing
- **Queue Monitoring**: Monitor queue health and performance

#### Implementation
```python
class QueueService:
    """Distributed task queue management"""
    
    async def enqueue_task(
        self,
        task: Task,
        priority: Priority = Priority.NORMAL,
        delay: Optional[int] = None
    ) -> TaskResult:
        """Add task to processing queue"""
        
    async def process_queue(
        self,
        queue_name: str,
        worker_count: int = 1
    ) -> None:
        """Process tasks from queue with workers"""
        
    async def get_queue_status(
        self,
        queue_name: str
    ) -> QueueStatus:
        """Get current queue status and metrics"""
        
    async def retry_failed_tasks(
        self,
        queue_name: str,
        max_retries: int = 3
    ) -> RetryResult:
        """Retry failed tasks from dead letter queue"""
```

## Docker Compose Configuration

### Complete Development Stack
```yaml
version: '3.8'

services:
  # Infrastructure Services
  redis:
    image: redis:7-alpine
    ports:
      - "6379:6379"
    volumes:
      - redis_data:/data
    command: redis-server --appendonly yes
    
  postgres:
    image: postgres:15
    ports:
      - "5432:5432"
    environment:
      POSTGRES_DB: videogen
      POSTGRES_USER: videogen
      POSTGRES_PASSWORD: videogen_password
    volumes:
      - postgres_data:/var/lib/postgresql/data
      
  minio:
    image: minio/minio:latest
    ports:
      - "9000:9000"
      - "9001:9001"
    environment:
      MINIO_ROOT_USER: minioadmin
      MINIO_ROOT_PASSWORD: minioadmin
    volumes:
      - minio_data:/data
    command: server /data --console-address ":9001"
    
  # AI Model Services
  ollama:
    image: ollama/ollama:latest
    ports:
      - "11434:11434"
    volumes:
      - ollama_models:/root/.ollama
    environment:
      OLLAMA_HOST: 0.0.0.0
      
  comfyui:
    image: comfyui/comfyui:latest
    ports:
      - "8188:8188"
    volumes:
      - comfyui_models:/app/models
      - comfyui_output:/app/output
    environment:
      COMFYUI_ARGS: "--listen 0.0.0.0 --port 8188"
      
  # Monitoring Stack
  prometheus:
    image: prom/prometheus:latest
    ports:
      - "9090:9090"
    volumes:
      - ./config/prometheus.yml:/etc/prometheus/prometheus.yml
      - prometheus_data:/prometheus
      
  grafana:
    image: grafana/grafana:latest
    ports:
      - "3000:3000"
    environment:
      GF_SECURITY_ADMIN_PASSWORD: admin
    volumes:
      - grafana_data:/var/lib/grafana
      
  jaeger:
    image: jaegertracing/all-in-one:latest
    ports:
      - "16686:16686"
      - "14268:14268"
    environment:
      COLLECTOR_ZIPKIN_HOST_PORT: :9411
      
  # Load Balancer
  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./config/nginx.conf:/etc/nginx/nginx.conf
      - ./ssl:/etc/nginx/ssl
    depends_on:
      - api-gateway
      
  # Core Microservices
  api-gateway:
    build: ./services/api-gateway
    ports:
      - "8000:8000"
    environment:
      REDIS_URL: redis://redis:6379
      DATABASE_URL: postgresql://videogen:videogen_password@postgres:5432/videogen
    depends_on:
      - redis
      - postgres
    volumes:
      - ./logs:/app/logs
      
  script-service:
    build: ./services/script-service
    environment:
      OLLAMA_URL: http://ollama:11434
      REDIS_URL: redis://redis:6379
    depends_on:
      - ollama
      - redis
    deploy:
      replicas: 2
      
  tts-service:
    build: ./services/tts-service
    environment:
      REDIS_URL: redis://redis:6379
      STORAGE_URL: http://minio:9000
    depends_on:
      - redis
      - minio
    deploy:
      replicas: 2
      
  image-service:
    build: ./services/image-service
    environment:
      COMFYUI_URL: http://comfyui:8188
      REDIS_URL: redis://redis:6379
      STORAGE_URL: http://minio:9000
    depends_on:
      - comfyui
      - redis
      - minio
    deploy:
      replicas: 2
      
  animation-service:
    build: ./services/animation-service
    environment:
      COMFYUI_URL: http://comfyui:8188
      REDIS_URL: redis://redis:6379
      STORAGE_URL: http://minio:9000
    depends_on:
      - comfyui
      - redis
      - minio
    deploy:
      replicas: 1
      
  video-service:
    build: ./services/video-service
    environment:
      REDIS_URL: redis://redis:6379
      STORAGE_URL: http://minio:9000
    depends_on:
      - redis
      - minio
    deploy:
      replicas: 2
      
  # Shared Infrastructure Services
  model-service:
    build: ./services/model-service
    environment:
      DATABASE_URL: postgresql://videogen:videogen_password@postgres:5432/videogen
      STORAGE_URL: http://minio:9000
    depends_on:
      - postgres
      - minio
    volumes:
      - model_cache:/app/models
      
  storage-service:
    build: ./services/storage-service
    environment:
      DATABASE_URL: postgresql://videogen:videogen_password@postgres:5432/videogen
      MINIO_URL: http://minio:9000
      MINIO_ACCESS_KEY: minioadmin
      MINIO_SECRET_KEY: minioadmin
    depends_on:
      - postgres
      - minio
      
volumes:
  redis_data:
  postgres_data:
  minio_data:
  ollama_models:
  comfyui_models:
  comfyui_output:
  prometheus_data:
  grafana_data:
  model_cache:

networks:
  default:
    driver: bridge
    ipam:
      config:
        - subnet: 172.20.0.0/16
```

### Production Configuration
```yaml
# docker-compose.prod.yml
version: '3.8'

services:
  # Production overrides
  api-gateway:
    environment:
      - ENVIRONMENT=production
      - LOG_LEVEL=info
      - WORKERS=4
    deploy:
      replicas: 3
      resources:
        limits:
          cpus: '2'
          memory: 4G
        reservations:
          cpus: '1'
          memory: 2G
          
  # Production monitoring
  node-exporter:
    image: prom/node-exporter:latest
    ports:
      - "9100:9100"
    volumes:
      - /proc:/host/proc:ro
      - /sys:/host/sys:ro
      - /:/rootfs:ro
    command:
      - '--path.procfs=/host/proc'
      - '--path.rootfs=/rootfs'
      - '--path.sysfs=/host/sys'
      - '--collector.filesystem.mount-points-exclude=^/(sys|proc|dev|host|etc)($$|/)'
      
  cadvisor:
    image: gcr.io/cadvisor/cadvisor:latest
    ports:
      - "8080:8080"
    volumes:
      - /:/rootfs:ro
      - /var/run:/var/run:ro
      - /sys:/sys:ro
      - /var/lib/docker/:/var/lib/docker:ro
      - /dev/disk/:/dev/disk:ro
```

## Environment Configuration

### Development Environment
```bash
# .env.development
ENVIRONMENT=development
DEBUG=true
LOG_LEVEL=debug

# Database
DATABASE_URL=postgresql://videogen:videogen_password@localhost:5432/videogen

# Redis
REDIS_URL=redis://localhost:6379

# Storage
STORAGE_BACKEND=local
STORAGE_PATH=/app/storage

# AI Services
OLLAMA_URL=http://localhost:11434
COMFYUI_URL=http://localhost:8188

# Security
SECRET_KEY=dev_secret_key_change_in_production
JWT_EXPIRATION=3600

# Rate Limiting
ENABLE_RATE_LIMITING=false
```

### Production Environment
```bash
# .env.production
ENVIRONMENT=production
DEBUG=false
LOG_LEVEL=info

# Database (use environment-specific values)
DATABASE_URL=${DATABASE_URL}

# Redis Cluster
REDIS_URL=${REDIS_CLUSTER_URL}

# Storage
STORAGE_BACKEND=s3
S3_BUCKET_NAME=${S3_BUCKET_NAME}
S3_ACCESS_KEY=${S3_ACCESS_KEY}
S3_SECRET_KEY=${S3_SECRET_KEY}

# AI Services
OLLAMA_URL=${OLLAMA_CLUSTER_URL}
COMFYUI_URL=${COMFYUI_CLUSTER_URL}

# Security
SECRET_KEY=${JWT_SECRET_KEY}
JWT_EXPIRATION=1800

# Rate Limiting
ENABLE_RATE_LIMITING=true
RATE_LIMIT_REQUESTS_PER_MINUTE=10
```

## Service Discovery and Load Balancing

### Nginx Configuration
```nginx
# nginx.conf
upstream api_gateway {
    least_conn;
    server api-gateway:8000 max_fails=3 fail_timeout=30s;
}

upstream script_service {
    least_conn;
    server script-service:8000 max_fails=3 fail_timeout=30s;
}

server {
    listen 80;
    server_name videogen.local;
    
    # API Gateway routing
    location /api/ {
        proxy_pass http://api_gateway;
        proxy_set_header Host $host;
        proxy_set_header X-Real-IP $remote_addr;
        proxy_set_header X-Forwarded-For $proxy_add_x_forwarded_for;
        proxy_set_header X-Forwarded-Proto $scheme;
        
        # WebSocket support
        proxy_http_version 1.1;
        proxy_set_header Upgrade $http_upgrade;
        proxy_set_header Connection "upgrade";
        
        # Timeouts for long-running requests
        proxy_connect_timeout 60s;
        proxy_send_timeout 300s;
        proxy_read_timeout 300s;
    }
    
    # Health checks
    location /health {
        access_log off;
        return 200 "healthy\n";
        add_header Content-Type text/plain;
    }
    
    # Static file serving
    location /static/ {
        alias /app/static/;
        expires 30d;
        add_header Cache-Control "public, immutable";
    }
}
```

## Security Configuration

### SSL/TLS Configuration
```yaml
# SSL certificate configuration
ssl:
  certificate: /etc/nginx/ssl/cert.pem
  private_key: /etc/nginx/ssl/key.pem
  protocols:
    - TLSv1.2
    - TLSv1.3
  ciphers: ECDHE-ECDSA-AES128-GCM-SHA256:ECDHE-RSA-AES128-GCM-SHA256
```

### Firewall Rules
```bash
# UFW firewall configuration
ufw allow 22/tcp   # SSH
ufw allow 80/tcp   # HTTP
ufw allow 443/tcp  # HTTPS
ufw deny 5432/tcp  # PostgreSQL (internal only)
ufw deny 6379/tcp  # Redis (internal only)
ufw deny 9000/tcp  # MinIO (internal only)
```

## Deployment Scripts

### Deployment Automation
```bash
#!/bin/bash
# deploy.sh

set -e

ENVIRONMENT=${1:-development}
VERSION=${2:-latest}

echo "Deploying AI Video Generator - Environment: $ENVIRONMENT, Version: $VERSION"

# Pull latest code
git pull origin main

# Build services
docker-compose -f docker-compose.yml -f docker-compose.$ENVIRONMENT.yml build

# Stop existing services
docker-compose -f docker-compose.yml -f docker-compose.$ENVIRONMENT.yml down

# Start infrastructure services first
docker-compose -f docker-compose.yml -f docker-compose.$ENVIRONMENT.yml up -d redis postgres minio

# Wait for infrastructure
sleep 30

# Start AI model services
docker-compose -f docker-compose.yml -f docker-compose.$ENVIRONMENT.yml up -d ollama comfyui

# Wait for models to load
sleep 60

# Start application services
docker-compose -f docker-compose.yml -f docker-compose.$ENVIRONMENT.yml up -d

# Health check
./scripts/health_check.sh

echo "Deployment completed successfully!"
```

### Health Check Script
```bash
#!/bin/bash
# health_check.sh

SERVICES=(
    "http://localhost:8000/health"  # API Gateway
    "http://localhost:11434/api/tags"  # Ollama
    "http://localhost:8188/system_stats"  # ComfyUI
)

for service in "${SERVICES[@]}"; do
    echo "Checking $service..."
    if curl -f -s "$service" > /dev/null; then
        echo "✓ $service is healthy"
    else
        echo "✗ $service is not responding"
        exit 1
    fi
done

echo "All services are healthy!"
```

## Monitoring and Alerting

### Prometheus Configuration
```yaml
# prometheus.yml
global:
  scrape_interval: 15s
  evaluation_interval: 15s

scrape_configs:
  - job_name: 'api-gateway'
    static_configs:
      - targets: ['api-gateway:8000']
    metrics_path: /metrics
    
  - job_name: 'script-service'
    static_configs:
      - targets: ['script-service:8000']
    metrics_path: /metrics
    
  - job_name: 'node-exporter'
    static_configs:
      - targets: ['node-exporter:9100']
      
  - job_name: 'redis'
    static_configs:
      - targets: ['redis:6379']

rule_files:
  - "alert_rules.yml"

alerting:
  alertmanagers:
    - static_configs:
        - targets:
          - alertmanager:9093
```

### Alert Rules
```yaml
# alert_rules.yml
groups:
  - name: system_alerts
    rules:
      - alert: HighCPUUsage
        expr: cpu_usage_percent > 80
        for: 5m
        labels:
          severity: warning
        annotations:
          summary: "High CPU usage detected"
          
      - alert: ServiceDown
        expr: up == 0
        for: 1m
        labels:
          severity: critical
        annotations:
          summary: "Service {{ $labels.instance }} is down"
          
      - alert: HighMemoryUsage
        expr: memory_usage_percent > 90
        for: 5m
        labels:
          severity: warning
        annotations:
          summary: "High memory usage detected"
```

## Testing and Validation

### Integration Tests
```python
# tests/integration/test_full_stack.py
import pytest
import asyncio
from httpx import AsyncClient

@pytest.mark.asyncio
async def test_complete_video_generation():
    """Test complete video generation workflow"""
    async with AsyncClient(base_url="http://localhost:8000") as client:
        # Start video generation
        response = await client.post("/api/v1/generate/video", json={
            "script_prompt": "Baby rants about taxes",
            "character_config": {"character_type": "baby_politician"},
            "voice_config": {"voice_style": "angry_baby"},
            "output_config": {"resolution": "1080p"}
        })
        
        assert response.status_code == 200
        workflow_id = response.json()["workflow_id"]
        
        # Poll for completion
        completed = False
        for _ in range(60):  # 5 minute timeout
            status_response = await client.get(f"/api/v1/workflows/{workflow_id}/status")
            status = status_response.json()["status"]
            
            if status == "completed":
                completed = True
                break
            elif status == "failed":
                pytest.fail("Workflow failed")
                
            await asyncio.sleep(5)
            
        assert completed, "Workflow did not complete in time"
```

This comprehensive shared infrastructure provides the foundation for a robust, scalable, and maintainable AI video generation platform with proper monitoring, security, and deployment capabilities.