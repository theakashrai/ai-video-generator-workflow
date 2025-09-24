#!/bin/bash

# Script to refactor duplicated health.py files to use shared components

echo "🔧 Refactoring health check endpoints to use shared components..."

SERVICES_DIR="/Users/akashrai/Repository/POC/AI/VideoGeneratorWorkflow/backend/services"

# List of services
SERVICES=(
    "animation-service"
    "api-gateway" 
    "image-service"
    "model-service"
    "script-service"
    "storage-service"
    "tts-service"
    "video-service"
)

# Create the new health.py content template
create_health_file() {
    local service_name=$1
    cat > "${SERVICES_DIR}/${service_name}/src/routers/health.py" << EOF
"""
Health check endpoints for the ${service_name}.
"""
from __future__ import annotations

from ai_video_shared.routers.health import create_health_router

# Create service-specific health router
router = create_health_router("${service_name}", "1.0.0")
EOF
}

# Update each service
for service in "${SERVICES[@]}"; do
    echo "📝 Updating $service..."
    
    if [ -f "${SERVICES_DIR}/${service}/src/routers/health.py" ]; then
        create_health_file "$service"
        echo "✅ Updated ${service}/src/routers/health.py"
    else
        echo "⚠️  Health file not found for $service"
    fi
done

echo "🎉 Health check refactoring complete!"