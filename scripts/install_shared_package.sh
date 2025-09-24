#!/bin/bash

# Script to install shared package in all services

echo "🔧 Installing shared package in all services..."

SERVICES_DIR="/Users/akashrai/Repository/POC/AI/VideoGeneratorWorkflow/backend/services"

# Services that need the shared package
SERVICES=(
    "api-gateway"
    "image-service" 
    "model-service"
    "script-service"
    "storage-service"
    "tts-service"
    "animation-service"
    "video-service"
)

# Install shared package in each service
for service in "${SERVICES[@]}"; do
    echo "📦 Installing shared package in $service..."
    
    if [ -d "${SERVICES_DIR}/${service}" ]; then
        cd "${SERVICES_DIR}/${service}"
        if uv add ../../shared --editable; then
            echo "✅ Installed shared package in $service"
        else
            echo "❌ Failed to install shared package in $service"
        fi
    else
        echo "⚠️  Service directory not found: $service"
    fi
done

echo "🎉 Shared package installation complete!"