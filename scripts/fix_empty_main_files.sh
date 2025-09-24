#!/bin/bash

# Script to fix all the empty main.py files created by our refactoring

echo "🔧 Fixing empty main.py files..."

SERVICES_DIR="/Users/akashrai/Repository/POC/AI/VideoGeneratorWorkflow/backend/services"

# Services to fix (excluding api-gateway as it has different structure)
SERVICES=(
    "animation-service"
    "image-service"
    "model-service"
    "script-service"
    "storage-service"
    "tts-service"
)

# Create the main.py content for each service
create_main_file() {
    local service_name=$1
    local service_description=""
    
    case $service_name in
        "animation-service") service_description="Lip-sync animation and facial expression generation service" ;;
        "image-service") service_description="Image generation and processing service" ;;
        "model-service") service_description="AI model management and inference service" ;;
        "script-service") service_description="Script generation and content creation service" ;;
        "storage-service") service_description="File storage and media management service" ;;
        "tts-service") service_description="Text-to-speech synthesis service" ;;
    esac
    
    cat > "${SERVICES_DIR}/${service_name}/src/main.py" << EOF
"""
${service_description}
"""
from __future__ import annotations

from ai_video_shared.app_factory import create_microservice_app
from .routers import health

# Import service-specific routers here
# from .routers import service_router

def create_app():
    """Create and configure the ${service_name} FastAPI application."""
    
    # List of routers to include
    routers = [
        health.router,
        # Add service-specific routers here
        # service_router.router,
    ]
    
    # Create the application using shared factory
    app = create_microservice_app(
        service_name="${service_name}",
        version="1.0.0",
        description="${service_description}",
        routers=routers
    )
    
    return app

# Create the app instance
app = create_app()

# For development server
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "main:app",
        host="0.0.0.0",
        port=8000,
        reload=True
    )
EOF
}

# Update each service
for service in "${SERVICES[@]}"; do
    echo "📝 Fixing $service..."
    
    if [ -f "${SERVICES_DIR}/${service}/src/main.py" ] && [ ! -s "${SERVICES_DIR}/${service}/src/main.py" ]; then
        create_main_file "$service"
        echo "✅ Fixed ${service}/src/main.py"
    elif [ -f "${SERVICES_DIR}/${service}/src/main.py" ]; then
        echo "ℹ️  ${service}/src/main.py already has content"
    else
        echo "⚠️  Main file not found for $service"
    fi
done

echo "🎉 Main.py fixes complete!"