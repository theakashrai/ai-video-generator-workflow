"""
Shared FastAPI application factory for microservices.
"""
from __future__ import annotations

from typing import Any, Dict, List, Optional

import structlog
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

logger = structlog.get_logger()


def create_microservice_app(
    service_name: str,
    version: str = "1.0.0", 
    description: str = "",
    routers: Optional[List] = None,
    additional_config: Optional[Dict[str, Any]] = None
) -> FastAPI:
    """
    Factory function to create standardized FastAPI applications for microservices.
    
    Args:
        service_name: Name of the service
        version: Service version
        description: Service description
        routers: List of routers to include
        additional_config: Additional FastAPI configuration
        
    Returns:
        Configured FastAPI application
    """
    config = {
        "title": f"AI Video Generation - {service_name}",
        "version": version,
        "description": description or f"{service_name} microservice for AI Video Generation platform",
    }
    
    if additional_config:
        config.update(additional_config)
    
    app = FastAPI(**config)
    
    # Add CORS middleware
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],  # Configure appropriately for production
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )
    
    # Add routers
    if routers:
        for router in routers:
            app.include_router(router)
    
    # Add startup event
    @app.on_event("startup")
    async def startup_event():
        logger.info(f"{service_name} service starting up", service=service_name, version=version)
    
    # Add shutdown event
    @app.on_event("shutdown")
    async def shutdown_event():
        logger.info(f"{service_name} service shutting down", service=service_name)
    
    return app