"""Simple test script for API Gateway."""
import os
import sys

# Add the shared path
sys.path.append(os.path.join(os.path.dirname(__file__), "../../../shared/src"))

from fastapi import FastAPI
from fastapi.responses import JSONResponse

app = FastAPI(title="AI Video Gateway - Simple Test")

@app.get("/health")
async def health():
    return {"service": "api-gateway", "status": "healthy", "version": "1.0.0"}

@app.get("/")
async def root():
    return {"message": "AI Video Generation API Gateway", "status": "running"}

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)