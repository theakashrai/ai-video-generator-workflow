#!/bin/bash

# Script to update all service pyproject.toml files with new dev tools

cd /Users/akashrai/Repository/POC/AI/VideoGeneratorWorkflow/backend/services

for service in */; do
  echo "Updating $service..."
  
  # Remove mypy from dev dependencies
  sed -i '' '/mypy>=1.7.0/d' "$service/pyproject.toml"
  
  # Add autoflake after isort line
  if ! grep -q "autoflake" "$service/pyproject.toml"; then
    sed -i '' '/isort>=5.12.0/a\
    "autoflake>=2.2.0",
' "$service/pyproject.toml"
  fi
  
  # Add autoflake configuration
  if ! grep -q "\[tool.autoflake\]" "$service/pyproject.toml"; then
    cat >> "$service/pyproject.toml" << 'EOF'

[tool.autoflake]
remove-all-unused-imports = true
remove-unused-variables = true
remove-duplicate-keys = true
ignore-init-module-imports = true
EOF
  fi
done

echo "All services updated!"