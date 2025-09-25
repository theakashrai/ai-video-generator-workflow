# AI Video Generator - Documentation Guide

## 📖 Documentation Navigation

This documentation is organized to guide developers and LLM agents through understanding, implementing, and deploying the AI Video Generation system. Follow the documents in order for best results.

## 🚀 Quick Start Path

### For LLM Agents / Developers Building the System

1. **[START HERE: Implementation Guide](./01-IMPLEMENTATION-GUIDE.md)** 📋
   - **Purpose**: Step-by-step instructions to build the system
   - **What to do**: Follow the checklist to implement each component
   - **Prerequisites**: None - this is your starting point

2. **[Architecture Reference](./02-ARCHITECTURE-REFERENCE.md)** 🏗️
   - **Purpose**: Understand the system design and structure
   - **When to use**: Reference while implementing services
   - **Prerequisites**: Read Implementation Guide first

3. **[API Specifications](./03-API-SPECIFICATIONS.md)** 🔌
   - **Purpose**: Detailed API contracts for each service
   - **When to use**: When implementing service endpoints and models
   - **Prerequisites**: Architecture Reference

4. **[Shared Components Guide](./04-SHARED-COMPONENTS.md)** 🔧
   - **Purpose**: Reusable utilities, models, and patterns
   - **When to use**: When implementing any service module
   - **Prerequisites**: Architecture Reference

5. **[Deployment Guide](./05-DEPLOYMENT-GUIDE.md)** 🚀
   - **Purpose**: How to build, test, and deploy the system
   - **When to use**: After implementing core services
   - **Prerequisites**: Implementation Guide completed

## 📚 Reference Documents

### Service-Specific References
- **[Script Generation Service](./services/Script-Generation-Service.md)**
- **[Text-to-Speech Service](./services/Text-to-Speech-Service.md)**
- **[Image Generation Service](./services/Image-Generation-Service.md)**
- **[Lip-Sync Animation Service](./services/Lip-Sync-Animation-Service.md)**
- **[Video Assembly Service](./services/Video-Assembly-Service.md)**
- **[API Gateway Service](./services/API-Gateway-Service.md)**

### Additional Resources
- **[Troubleshooting Guide](./06-TROUBLESHOOTING.md)** 🔍
- **[Performance Optimization](./07-PERFORMANCE.md)** ⚡
- **[Contributing Guidelines](./08-CONTRIBUTING.md)** 🤝

## 🎯 Document Purpose Summary

| Document | Purpose | Audience | Action Required |
|----------|---------|----------|-----------------|
| Implementation Guide | Step-by-step build instructions | LLM Agents, Developers | ✅ Follow checklist |
| Architecture Reference | System design overview | All | 📖 Reference only |
| API Specifications | Detailed API contracts | Developers | 💻 Implement endpoints |
| Shared Components | Reusable code patterns | Developers | 🔧 Use utilities |
| Deployment Guide | Build and deploy system | DevOps, Developers | 🚀 Deploy services |
| Service References | Individual service details | Developers | 📚 Reference only |

## 🔄 Implementation Flow

```mermaid
graph TD
    A[Start: Implementation Guide] --> B[Setup Poetry Workspace]
    B --> C[Implement Shared Components]
    C --> D[Build Individual Services]
    D --> E[Reference: API Specs]
    D --> F[Reference: Architecture]
    D --> G[Use: Shared Components]
    H[Deploy Services] --> I[Test Integration]
    I --> J[Performance Optimization]

    D --> H
    E --> D
    F --> D
    G --> D
```

## 🎪 For LLM Agents: Key Instructions

### Start Here
1. **Open**: `01-IMPLEMENTATION-GUIDE.md`
2. **Follow**: Each checklist item in sequence
3. **Reference**: Other documents as needed during implementation
4. **Don't skip**: The shared components - they eliminate code duplication

### Implementation Priority
1. **First**: Set up Poetry workspace and shared components
2. **Second**: Implement services in this order:
   - Script Service (foundational)
   - TTS Service
   - Image Service
   - Animation Service
   - Video Service
   - API Gateway (orchestration)
3. **Last**: Deploy and test integration

### Code Patterns
- **Always use**: Shared FastAPI app factory
- **Always include**: Health checks from shared utilities
- **Always follow**: Pydantic models from shared components
- **Always implement**: Error handling with shared middleware

---

**🤖 LLM Agent Tip**: This documentation is structured to be consumed sequentially. Start with the Implementation Guide and follow the cross-references. Each document tells you exactly what to build and how to build it.
