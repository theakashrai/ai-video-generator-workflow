# AI Video Generator - Deployment Guide

> **🚀 Deployment Instructions**: Complete guide for building, testing, and deploying the AI Video Generator system.

## Overview

This guide covers deployment of the modular AI Video Generator system using Docker Compose for development and production environments. The system uses individual Docker containers per service with shared Poetry dependencies.

## Prerequisites

### System Requirements

- **Docker**: 20.10+ with Docker Compose
- **Git**: For source code management
- **Hardware**: 16GB RAM, NVIDIA GPU with 8GB+ VRAM (recommended)
- **Storage**: 50GB+ free space for models and generated content

### Development Requirements

- **Python**: 3.11+
- **Poetry**: Latest version
- **Node.js**: 18+ (for frontend, if included)

## Development Deployment

### 1. Environment Setup

```bash
# Clone repository
git clone <repository-url>
cd VideoGeneratorWorkflow

# Create environment file
cp .env.example .env
```

### 2. Environment Configuration

Create `.env` file:

```bash
# Environment
ENVIRONMENT=development
DEBUG=true
LOG_LEVEL=DEBUG

# Database
DATABASE_URL=postgresql://videogen:videogen_password@postgres:5432/videogen
POSTGRES_DB=videogen
POSTGRES_USER=videogen
POSTGRES_PASSWORD=videogen_password

# Redis
REDIS_URL=redis://redis:6379

# Storage
STORAGE_BACKEND=local
STORAGE_PATH=/app/storage

# AI Services
OLLAMA_URL=http://ollama:11434
COMFYUI_URL=http://comfyui:8188

# Security
SECRET_KEY=dev-secret-key-change-in-production
JWT_EXPIRATION=3600

# Service Ports
API_GATEWAY_PORT=8000
SCRIPT_SERVICE_PORT=8001
TTS_SERVICE_PORT=8002
IMAGE_SERVICE_PORT=8003
ANIMATION_SERVICE_PORT=8004
VIDEO_SERVICE_PORT=8005
```

### 3. Docker Compose Development

Create `docker-compose.dev.yml`:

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
      POSTGRES_DB: ${POSTGRES_DB}
      POSTGRES_USER: ${POSTGRES_USER}
      POSTGRES_PASSWORD: ${POSTGRES_PASSWORD}
    volumes:
      - postgres_data:/var/lib/postgresql/data
      - ./scripts/init-db.sql:/docker-entrypoint-initdb.d/init.sql

  # AI Model Services
  ollama:
    image: ollama/ollama:latest
    ports:
      - "11434:11434"
    volumes:
      - ollama_models:/root/.ollama
    environment:
      OLLAMA_HOST: 0.0.0.0
    deploy:
      resources:
        reservations:
          devices:
            - driver: nvidia
              count: 1
              capabilities: [gpu]

  comfyui:
    image: comfyui/comfyui:latest
    ports:
      - "8188:8188"
    volumes:
      - comfyui_models:/app/models
      - comfyui_output:/app/output
    environment:
      COMFYUI_ARGS: "--listen 0.0.0.0 --port 8188"
    deploy:
      resources:
        reservations:
          devices:
            - driver: nvidia
              count: 1
              capabilities: [gpu]

  # Application Services
  api-gateway:
    build:
      context: .
      dockerfile: docker/dockerfiles/api-gateway.Dockerfile
      target: development
    ports:
      - "${API_GATEWAY_PORT}:8000"
    environment:
      - MODULE_NAME=api_gateway
      - SERVICE_PORT=8000
    volumes:
      - ./src:/app/src
      - ./storage:/app/storage
    depends_on:
      - redis
      - postgres
    env_file:
      - .env
    restart: unless-stopped

  script-service:
    build:
      context: .
      dockerfile: docker/dockerfiles/script-service.Dockerfile
      target: development
    ports:
      - "${SCRIPT_SERVICE_PORT}:8001"
    environment:
      - MODULE_NAME=script_service
      - SERVICE_PORT=8001
    volumes:
      - ./src:/app/src
    depends_on:
      - ollama
      - redis
      - postgres
    env_file:
      - .env
    restart: unless-stopped

  tts-service:
    build:
      context: .
      dockerfile: docker/dockerfiles/tts-service.Dockerfile
      target: development
    ports:
      - "${TTS_SERVICE_PORT}:8002"
    environment:
      - MODULE_NAME=tts_service
      - SERVICE_PORT=8002
    volumes:
      - ./src:/app/src
      - ./storage:/app/storage
    depends_on:
      - redis
      - postgres
    env_file:
      - .env
    restart: unless-stopped

  image-service:
    build:
      context: .
      dockerfile: docker/dockerfiles/image-service.Dockerfile
      target: development
    ports:
      - "${IMAGE_SERVICE_PORT}:8003"
    environment:
      - MODULE_NAME=image_service
      - SERVICE_PORT=8003
    volumes:
      - ./src:/app/src
      - ./storage:/app/storage
    depends_on:
      - comfyui
      - redis
      - postgres
    env_file:
      - .env
    restart: unless-stopped
    deploy:
      resources:
        reservations:
          devices:
            - driver: nvidia
              count: 1
              capabilities: [gpu]

  animation-service:
    build:
      context: .
      dockerfile: docker/dockerfiles/animation-service.Dockerfile
      target: development
    ports:
      - "${ANIMATION_SERVICE_PORT}:8004"
    environment:
      - MODULE_NAME=animation_service
      - SERVICE_PORT=8004
    volumes:
      - ./src:/app/src
      - ./storage:/app/storage
    depends_on:
      - comfyui
      - redis
      - postgres
    env_file:
      - .env
    restart: unless-stopped
    deploy:
      resources:
        reservations:
          devices:
            - driver: nvidia
              count: 1
              capabilities: [gpu]

  video-service:
    build:
      context: .
      dockerfile: docker/dockerfiles/video-service.Dockerfile
      target: development
    ports:
      - "${VIDEO_SERVICE_PORT}:8005"
    environment:
      - MODULE_NAME=video_service
      - SERVICE_PORT=8005
    volumes:
      - ./src:/app/src
      - ./storage:/app/storage
    depends_on:
      - redis
      - postgres
    env_file:
      - .env
    restart: unless-stopped

volumes:
  redis_data:
  postgres_data:
  ollama_models:
  comfyui_models:
  comfyui_output:

networks:
  default:
    driver: bridge
    ipam:
      config:
        - subnet: 172.20.0.0/16
```

### 4. Multi-Stage Dockerfiles

Create base Dockerfile pattern (`docker/dockerfiles/base.Dockerfile`):

```dockerfile
FROM python:3.11-slim as base

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    curl \
    git \
    ffmpeg \
    && rm -rf /var/lib/apt/lists/*

# Install Poetry
RUN pip install poetry

# Copy Poetry configuration
COPY pyproject.toml poetry.lock ./

# Configure Poetry
RUN poetry config virtualenvs.create false

# Development stage
FROM base as development

# Install all dependencies including dev
RUN poetry install

# Copy source code
COPY src/ ./src/

# Set Python path
ENV PYTHONPATH=/app/src

# Production stage
FROM base as production

# Install only production dependencies
RUN poetry install --no-dev

# Copy source code
COPY src/ ./src/

# Set Python path
ENV PYTHONPATH=/app/src

# Create non-root user
RUN useradd --create-home --shell /bin/bash app
USER app
```

Service-specific Dockerfile (`docker/dockerfiles/api-gateway.Dockerfile`):

```dockerfile
FROM base

ARG TARGET=development
FROM base as development

# Development-specific setup
ENV ENVIRONMENT=development

FROM base as production

# Production-specific setup
ENV ENVIRONMENT=production

# Use the target stage
FROM ${TARGET}

ENV SERVICE_NAME=api_gateway
ENV SERVICE_PORT=8000

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
  CMD curl -f http://localhost:${SERVICE_PORT}/health || exit 1

# Start service
CMD python -m src.${SERVICE_NAME}.main
```

### 5. Build and Start Development Environment

```bash
# Build all services
docker-compose -f docker-compose.dev.yml build

# Start infrastructure services first
docker-compose -f docker-compose.dev.yml up -d redis postgres ollama comfyui

# Wait for services to be ready
sleep 30

# Start application services
docker-compose -f docker-compose.dev.yml up -d

# Check all services are running
docker-compose -f docker-compose.dev.yml ps
```

### 6. Initialize AI Models

```bash
# Initialize Ollama models
docker-compose -f docker-compose.dev.yml exec ollama ollama pull llama3.1:8b-instruct

# Initialize ComfyUI models (automated on first start)
# Models will be downloaded to comfyui_models volume
```

### 7. Verify Deployment

```bash
# Check service health
curl http://localhost:8000/health
curl http://localhost:8001/health
curl http://localhost:8002/health
curl http://localhost:8003/health
curl http://localhost:8004/health
curl http://localhost:8005/health

# Test complete pipeline
curl -X POST http://localhost:8000/api/v1/generate \
  -H "Content-Type: application/json" \
  -d '{"prompt": "Baby rants about taxes", "character_type": "baby_politician"}'
```

## Production Deployment

### 1. Production Environment Configuration

Create `.env.production`:

```bash
# Environment
ENVIRONMENT=production
DEBUG=false
LOG_LEVEL=INFO

# Database (use managed database service)
DATABASE_URL=postgresql://username:password@db-host:5432/videogen

# Redis (use managed Redis service)
REDIS_URL=redis://redis-host:6379

# Storage (use S3-compatible storage)
STORAGE_BACKEND=s3
S3_BUCKET_NAME=videogen-assets
S3_ACCESS_KEY=your-access-key
S3_SECRET_KEY=your-secret-key
S3_ENDPOINT_URL=https://s3.amazonaws.com

# Security
SECRET_KEY=your-production-secret-key
JWT_EXPIRATION=1800

# Resource limits
MAX_CONCURRENT_TASKS=5
WORKER_TIMEOUT=300
MAX_CONTENT_LENGTH=100MB
```

### 2. Production Docker Compose

Create `docker-compose.prod.yml`:

```yaml
version: '3.8'

services:
  # Reverse proxy
  nginx:
    image: nginx:alpine
    ports:
      - "80:80"
      - "443:443"
    volumes:
      - ./nginx/nginx.conf:/etc/nginx/nginx.conf
      - ./nginx/ssl:/etc/nginx/ssl
    depends_on:
      - api-gateway
    restart: unless-stopped

  # Application services (production builds)
  api-gateway:
    build:
      context: .
      dockerfile: docker/dockerfiles/api-gateway.Dockerfile
      target: production
    environment:
      - MODULE_NAME=api_gateway
      - SERVICE_PORT=8000
    volumes:
      - storage_data:/app/storage
    env_file:
      - .env.production
    restart: unless-stopped
    deploy:
      replicas: 3
      resources:
        limits:
          cpus: '2'
          memory: 4G
        reservations:
          cpus: '1'
          memory: 2G

  script-service:
    build:
      context: .
      dockerfile: docker/dockerfiles/script-service.Dockerfile
      target: production
    environment:
      - MODULE_NAME=script_service
      - SERVICE_PORT=8001
    env_file:
      - .env.production
    restart: unless-stopped
    deploy:
      replicas: 2
      resources:
        limits:
          cpus: '4'
          memory: 8G
        reservations:
          cpus: '2'
          memory: 4G
          devices:
            - driver: nvidia
              count: 1
              capabilities: [gpu]

  # ... other services with production configuration

volumes:
  storage_data:

networks:
  default:
    driver: bridge
```

### 3. Load Balancer Configuration

Create `nginx/nginx.conf`:

```nginx
upstream api_gateway {
    least_conn;
    server api-gateway:8000 max_fails=3 fail_timeout=30s;
}

upstream script_service {
    least_conn;
    server script-service:8001 max_fails=3 fail_timeout=30s;
}

server {
    listen 80;
    server_name yourdomain.com;

    # Redirect HTTP to HTTPS
    return 301 https://$server_name$request_uri;
}

server {
    listen 443 ssl http2;
    server_name yourdomain.com;

    ssl_certificate /etc/nginx/ssl/cert.pem;
    ssl_certificate_key /etc/nginx/ssl/key.pem;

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

        # Large file uploads
        client_max_body_size 100M;
    }

    # Health checks
    location /health {
        access_log off;
        proxy_pass http://api_gateway;
    }

    # Static files
    location /downloads/ {
        alias /app/storage/;
        expires 7d;
        add_header Cache-Control "public, immutable";
    }
}
```

### 4. Production Deployment Script

Create `scripts/deploy.sh`:

```bash
#!/bin/bash

set -e

ENVIRONMENT=${1:-production}
VERSION=${2:-latest}

echo "Deploying AI Video Generator - Environment: $ENVIRONMENT, Version: $VERSION"

# Pull latest code
git pull origin main

# Build production images
docker-compose -f docker-compose.prod.yml build

# Create backup of current deployment
docker-compose -f docker-compose.prod.yml exec postgres pg_dump -U videogen videogen > backup_$(date +%Y%m%d_%H%M%S).sql

# Stop old services (rolling update)
docker-compose -f docker-compose.prod.yml down

# Start new services
docker-compose -f docker-compose.prod.yml up -d

# Wait for services to be healthy
echo "Waiting for services to be healthy..."
for i in {1..30}; do
    if curl -f http://localhost/health > /dev/null 2>&1; then
        echo "Services are healthy!"
        break
    fi
    echo "Waiting... ($i/30)"
    sleep 10
done

# Run health checks
./scripts/health_check.sh

echo "Deployment completed successfully!"
```

### 5. Health Check Script

Create `scripts/health_check.sh`:

```bash
#!/bin/bash

SERVICES=(
    "http://localhost/health"
    "http://localhost/api/v1/services/status"
)

echo "Running health checks..."

for service in "${SERVICES[@]}"; do
    echo "Checking $service..."
    if curl -f -s "$service" > /dev/null; then
        echo "✅ $service is healthy"
    else
        echo "❌ $service is not responding"
        exit 1
    fi
done

echo "✅ All services are healthy!"
```

## Monitoring and Logging

### 1. Monitoring Stack

Add to `docker-compose.prod.yml`:

```yaml
  # Monitoring services
  prometheus:
    image: prom/prometheus:latest
    ports:
      - "9090:9090"
    volumes:
      - ./monitoring/prometheus.yml:/etc/prometheus/prometheus.yml
      - prometheus_data:/prometheus
    command:
      - '--config.file=/etc/prometheus/prometheus.yml'
      - '--storage.tsdb.path=/prometheus'
      - '--web.console.libraries=/etc/prometheus/console_libraries'
      - '--web.console.templates=/etc/prometheus/consoles'

  grafana:
    image: grafana/grafana:latest
    ports:
      - "3000:3000"
    environment:
      GF_SECURITY_ADMIN_PASSWORD: admin
    volumes:
      - grafana_data:/var/lib/grafana
      - ./monitoring/grafana:/etc/grafana/provisioning

  node-exporter:
    image: prom/node-exporter:latest
    ports:
      - "9100:9100"
    volumes:
      - /proc:/host/proc:ro
      - /sys:/host/sys:ro
      - /:/rootfs:ro
```

### 2. Log Aggregation

Create `docker-compose.logging.yml`:

```yaml
version: '3.8'

services:
  elasticsearch:
    image: elasticsearch:8.5.0
    environment:
      discovery.type: single-node
      xpack.security.enabled: false
    ports:
      - "9200:9200"
    volumes:
      - elasticsearch_data:/usr/share/elasticsearch/data

  logstash:
    image: logstash:8.5.0
    ports:
      - "5044:5044"
    volumes:
      - ./logging/logstash.conf:/usr/share/logstash/pipeline/logstash.conf

  kibana:
    image: kibana:8.5.0
    ports:
      - "5601:5601"
    environment:
      ELASTICSEARCH_HOSTS: http://elasticsearch:9200

volumes:
  elasticsearch_data:
```

## Backup and Recovery

### 1. Database Backup

```bash
# Daily backup script
#!/bin/bash
BACKUP_DIR="/backups"
DATE=$(date +%Y%m%d_%H%M%S)

# PostgreSQL backup
docker-compose exec postgres pg_dump -U videogen videogen > $BACKUP_DIR/db_$DATE.sql

# Compress backup
gzip $BACKUP_DIR/db_$DATE.sql

# Keep only last 7 days
find $BACKUP_DIR -name "db_*.sql.gz" -mtime +7 -delete
```

### 2. Storage Backup

```bash
# Backup generated content
aws s3 sync s3://videogen-assets s3://videogen-assets-backup --delete

# Or for local storage
rsync -av /app/storage/ /backups/storage/
```

## Security Hardening

### 1. Firewall Configuration

```bash
# UFW firewall rules
ufw allow 22/tcp    # SSH
ufw allow 80/tcp    # HTTP
ufw allow 443/tcp   # HTTPS
ufw deny 5432/tcp   # PostgreSQL (internal only)
ufw deny 6379/tcp   # Redis (internal only)
ufw deny 8000:8005/tcp  # Services (internal only)
ufw enable
```

### 2. SSL Certificate Setup

```bash
# Using Let's Encrypt
certbot certonly --webroot -w /var/www/html -d yourdomain.com
cp /etc/letsencrypt/live/yourdomain.com/fullchain.pem nginx/ssl/cert.pem
cp /etc/letsencrypt/live/yourdomain.com/privkey.pem nginx/ssl/key.pem
```

## Troubleshooting

### Common Issues

1. **Service not starting**: Check logs with `docker-compose logs service-name`
2. **GPU not available**: Ensure nvidia-docker2 is installed
3. **Model download failures**: Check internet connectivity and disk space
4. **Memory issues**: Adjust resource limits in docker-compose.yml
5. **Port conflicts**: Update port mappings in environment variables

### Debug Commands

```bash
# Check service logs
docker-compose logs -f api-gateway

# Enter service container
docker-compose exec api-gateway bash

# Check resource usage
docker stats

# Test service connectivity
docker-compose exec api-gateway curl http://script-service:8001/health
```

## Performance Optimization

### 1. Resource Allocation

- **GPU Services**: Ensure proper GPU allocation
- **Memory Limits**: Set appropriate memory limits
- **CPU Limits**: Balance CPU allocation across services
- **Storage**: Use SSD storage for model files

### 2. Caching Strategy

- **Redis**: Cache frequently used results
- **Model Loading**: Keep models in memory when possible
- **File Storage**: Use CDN for static assets

---

**🚀 Deployment Success**: Following this guide should result in a fully functional AI Video Generator system. Monitor logs and metrics to ensure optimal performance.
