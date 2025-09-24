FROM python:3.11-slim

WORKDIR /app

# Install system dependencies
RUN apt-get update && apt-get install -y \
    curl \
    && rm -rf /var/lib/apt/lists/*

# Install uv
RUN pip install uv

# Copy shared components first
COPY ../shared /app/shared

# Copy service code
COPY . /app/service

# Set working directory to service
WORKDIR /app/service

# Install dependencies
RUN uv sync --no-dev

# Create non-root user
RUN useradd --create-home --shell /bin/bash appuser
RUN chown -R appuser:appuser /app
USER appuser

# Health check
HEALTHCHECK --interval=30s --timeout=10s --start-period=5s --retries=3 \
    CMD curl -f http://localhost:8007/health/ || exit 1

# Expose port
EXPOSE 8007

# Run the application
CMD ["uv", "run", "uvicorn", "src.main:create_app", "--host", "0.0.0.0", "--port", "8007", "--factory"]
