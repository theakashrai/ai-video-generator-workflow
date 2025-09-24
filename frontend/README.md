# Frontend - AI Video Generation Workflow

Modern React frontend for the AI Video Generation Workflow service.

## Tech Stack

- **React 18** with TypeScript
- **Vite** for fast development and building
- **Tailwind CSS** for styling
- **React Query** for API state management
- **Zustand** for client-side state management
- **React Router** for navigation
- **React Hook Form** for form handling
- **Framer Motion** for animations

## Architecture

```text
src/
├── components/          # Reusable UI components
│   ├── common/         # Generic components (Button, Input, Modal)
│   ├── video/          # Video-specific components  
│   └── forms/          # Form components
├── pages/              # Page-level components
│   ├── Dashboard/      # Main generation interface
│   ├── Settings/       # Configuration management
│   └── History/        # Generated video history
├── hooks/              # Custom React hooks
├── services/           # API communication layer
├── store/              # State management
├── types/              # TypeScript definitions
└── utils/              # Utility functions
```

## Development

```bash
# Install dependencies
npm install

# Start development server
npm run dev

# Build for production
npm run build

# Run tests
npm run test

# Lint and format
npm run lint
npm run format
```

## Features

- **Real-time Generation Progress**: WebSocket-based progress updates
- **Drag & Drop**: File uploads for character images and audio samples
- **Preview System**: Video player with controls and thumbnail generation
- **Template Gallery**: Pre-built script templates and character configurations
- **Responsive Design**: Works on desktop, tablet, and mobile devices
- **Dark/Light Theme**: User preference support with system detection