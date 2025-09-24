#!/bin/bash

# Comprehensive code formatting and quality script
# This script runs all code quality tools in the correct order

set -e

echo "🚀 Starting comprehensive code formatting and quality checks..."

# Colors for output
RED='\033[0;31m'
GREEN='\033[0;32m'
YELLOW='\033[1;33m'
BLUE='\033[0;34m'
NC='\033[0m' # No Color

# Function to check if command exists
command_exists() {
    command -v "$1" >/dev/null 2>&1
}

# Function to run tool if available
run_tool() {
    local tool=$1
    local description=$2
    local command=$3
    
    if command_exists "$tool"; then
        echo -e "${BLUE}📋 Running $description...${NC}"
        eval "$command"
        echo -e "${GREEN}✅ $description completed${NC}"
    else
        echo -e "${YELLOW}⚠️  $tool not available, skipping $description${NC}"
        return 1
    fi
}

# Change to project root
cd /Users/akashrai/Repository/POC/AI/VideoGeneratorWorkflow

# Install/update dev dependencies in shared package
echo -e "${BLUE}📦 Updating shared package dev dependencies...${NC}"
cd backend/shared && uv sync --group dev && cd ../..

# Process Python files in backend
if [ -d "backend" ]; then
    echo -e "${BLUE}🐍 Processing Python files in backend...${NC}"
    
    # Step 1: Remove unused imports and variables with autoflake
    run_tool "autoflake" "autoflake (remove unused imports)" \
        "find backend -name '*.py' -exec autoflake --in-place --remove-all-unused-imports --remove-unused-variables {} \;"
    
    # Step 2: Sort imports with isort
    run_tool "isort" "isort (import sorting)" \
        "find backend -name '*.py' -exec isort {} \;"
    
    # Step 3: Format code with black
    run_tool "black" "black (code formatting)" \
        "find backend -name '*.py' -exec black {} \;"
    
    # Step 4: Lint and fix with ruff
    run_tool "ruff" "ruff (linting and fixes)" \
        "find backend -name '*.py' -exec ruff check --fix {} \;"
    
    # Step 5: Check for code duplication
    if command_exists "jscpd"; then
        echo -e "${BLUE}🔍 Running duplicate code detection...${NC}"
        jscpd backend/ --min-lines 10 --min-tokens 50 --reporters console --format python || {
            echo -e "${YELLOW}ℹ️  Some code duplication detected (not blocking)${NC}"
        }
        echo -e "${GREEN}✅ Duplicate detection completed${NC}"
    else
        echo -e "${YELLOW}⚠️  jscpd not available, install with: npm install -g jscpd${NC}"
    fi
    
else
    echo -e "${YELLOW}ℹ️  No backend directory found${NC}"
fi

# Process frontend files if they exist
if [ -d "frontend" ]; then
    echo -e "${BLUE}🌐 Processing frontend files...${NC}"
    
    run_tool "prettier" "prettier (frontend formatting)" \
        "prettier --write 'frontend/src/**/*.{ts,tsx,js,jsx,css,json}'"
else
    echo -e "${YELLOW}ℹ️  No frontend directory found${NC}"
fi

echo -e "${GREEN}🎉 All code formatting and quality checks completed successfully!${NC}"
echo ""
echo -e "${BLUE}📊 Summary of tools run:${NC}"
echo "  • autoflake: Remove unused imports and variables"
echo "  • isort: Sort and organize imports"  
echo "  • black: Format Python code"
echo "  • ruff: Lint and auto-fix Python issues"
echo "  • jscpd: Detect code duplication"
echo "  • prettier: Format frontend code (if available)"
echo ""
echo -e "${GREEN}✨ Your code is now formatted and optimized!${NC}"