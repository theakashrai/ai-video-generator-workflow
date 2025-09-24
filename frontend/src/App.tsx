import { useEffect, useState } from 'react'
import './App.css'

interface HealthResponse {
  status: string
  service: string
}

function App() {
  const [backendStatus, setBackendStatus] = useState<string>('checking...')
  const [health, setHealth] = useState<HealthResponse | null>(null)

  useEffect(() => {
    // Check backend health on component mount
    checkBackendHealth()
  }, [])

  const checkBackendHealth = async () => {
    try {
      const response = await fetch('http://localhost:8000/api/v1/health/')
      if (response.ok) {
        const data: HealthResponse = await response.json()
        setHealth(data)
        setBackendStatus('connected')
      } else {
        setBackendStatus('error')
      }
    } catch (error) {
      setBackendStatus('disconnected')
    }
  }

  return (
    <div className="App">
      <header className="App-header">
        <h1>🎬 AI Video Generation Workflow</h1>
        <p>Create viral AI-generated videos with animated characters</p>
        
        <div className="status-card">
          <h3>System Status</h3>
          <div className="status-item">
            <strong>Backend:</strong> 
            <span className={`status ${backendStatus}`}>
              {backendStatus === 'connected' ? '✅ Connected' : 
               backendStatus === 'disconnected' ? '❌ Disconnected' : 
               backendStatus === 'error' ? '⚠️ Error' : '🔄 Checking...'}
            </span>
          </div>
          {health && (
            <div className="status-item">
              <strong>Service:</strong> <span>{health.service}</span>
            </div>
          )}
          <button onClick={checkBackendHealth} className="refresh-btn">
            🔄 Refresh Status
          </button>
        </div>

        <div className="features-grid">
          <div className="feature-card">
            <h4>🍼 Baby Characters</h4>
            <p>Generate videos with adorable baby characters explaining complex topics</p>
          </div>
          <div className="feature-card">
            <h4>🐾 Animal Characters</h4>
            <p>Create content with animals behaving like humans in funny scenarios</p>
          </div>
          <div className="feature-card">
            <h4>🎭 Celebrity Parodies</h4>
            <p>Transform celebrities into baby versions for viral content</p>
          </div>
          <div className="feature-card">
            <h4>⚡ Fast Generation</h4>
            <p>Complete video pipeline from script to final render in minutes</p>
          </div>
        </div>

        <div className="api-section">
          <h3>🔧 API Endpoints</h3>
          <div className="endpoint-list">
            <div className="endpoint">
              <strong>GET</strong> /api/v1/health/
            </div>
            <div className="endpoint">
              <strong>POST</strong> /api/v1/generate/video
            </div>
            <div className="endpoint">
              <strong>GET</strong> /api/v1/models/available
            </div>
            <div className="endpoint">
              <strong>GET</strong> /api/docs - API Documentation
            </div>
          </div>
        </div>

        <footer className="app-footer">
          <p>🚀 Ready for AI video generation!</p>
          <p>
            <a href="http://localhost:8000/api/docs" target="_blank" rel="noopener noreferrer">
              📖 View API Documentation
            </a>
          </p>
        </footer>
      </header>
    </div>
  )
}

export default App