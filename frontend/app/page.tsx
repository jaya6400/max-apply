'use client'
import { useState } from 'react'

interface UserData {
  name: string
  email: string
  phone: string
  linkedin: string
  experienceYears: string
  experienceMonths: string
  location: string
}

interface StatusItem {
  job: string
  status: string
  message?: string
}

export default function Home() {
  const [userData, setUserData] = useState<UserData>({
    name: '',
    email: '',
    phone: '',
    linkedin: '',
    experienceYears: '0',
    experienceMonths: '0',
    location: ''
  })
  
  const [jobUrls, setJobUrls] = useState('')
  const [status, setStatus] = useState<StatusItem[]>([])
  const [isRunning, setIsRunning] = useState(false)
  const [testMode, setTestMode] = useState(true)

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    
    const jobUrl = jobUrls.trim()
    
    if (!jobUrl) {
      alert('Please enter a job URL')
      return
    }
    
    setIsRunning(true)
    setStatus([{ job: 'Starting automation...', status: '🔄' }])
    
    try {
      const response = await fetch('/api/apply', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          userData,
          jobUrls: jobUrl,
          testMode
        })
      })

      if (!response.ok) {
        throw new Error(`Server error: ${response.status}`)
      }

      const data = await response.json()
      
      if (data.success) {
        setStatus(data.results)
      } else {
        setStatus([{
          job: jobUrl,
          status: '❌ Failed',
          message: data.error || 'Application failed'
        }])
      }
      
    } catch (error: any) {
      console.error('Application error:', error)
      setStatus([{
        job: jobUrl,
        status: '❌ Error',
        message: error.message || 'Request failed'
      }])
    } finally {
      setIsRunning(false)  
    }
  }

  return (
    <div className="page-container">
      <div className="content-wrapper">
        
        {/* Header */}
        <div className="header">
          <h1 className="header-title">MaxApply</h1>
          <p className="header-subtitle">
            AI-Powered LinkedIn Job Application Automation
          </p>
          <p className="header-description">
            Apply to multiple jobs in minutes, not hours
          </p>
        </div>

        {/* Demo Banner */}
        <a
          href="https://youtu.be/iKr0cAODe50?si=XS9-BDrNgv06Xeyo"
          target="_blank"
          rel="noopener noreferrer"
          className="demo-banner"
        >
          <div className="demo-banner-content">
            <div className="demo-banner-left">
              <div className="demo-banner-icon">
                <svg fill="currentColor" viewBox="0 0 20 20">
                  <path d="M10 18a8 8 0 100-16 8 8 0 000 16zM9.555 7.168A1 1 0 008 8v4a1 1 0 001.555.832l3-2a1 1 0 000-1.664l-3-2z" />
                </svg>
              </div>
              <div className="demo-banner-text">
                <p className="demo-banner-title">Watch 3-Minute Demo</p>
                <p className="demo-banner-subtitle">
                  See how AI automates job applications
                </p>
              </div>
            </div>
            <div className="demo-banner-arrow">
              <svg fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5l7 7-7 7" />
              </svg>
            </div>
          </div>
        </a>

        {/* Main Form */}
        <div className="card">
          <form onSubmit={handleSubmit}>
            
            {/* Personal Info Section */}
            <div className="form-section">
              <h2 className="form-section-title">Your Information</h2>
              
              <div className="form-grid">
                <div className="form-group">
                  <label className="form-label">Full Name *</label>
                  <input
                    type="text"
                    required
                    placeholder="Your Name"
                    className="form-input"
                    value={userData.name}
                    onChange={(e) => setUserData({...userData, name: e.target.value})}
                  />
                </div>

                <div className="form-group">
                  <label className="form-label">Email *</label>
                  <input
                    type="email"
                    required
                    placeholder="your.email@gmail.com"
                    className="form-input"
                    value={userData.email}
                    onChange={(e) => setUserData({...userData, email: e.target.value})}
                  />
                </div>

                <div className="form-group">
                  <label className="form-label">Phone Number *</label>
                  <input
                    type="tel"
                    required
                    placeholder="9xxxxxxxxx"
                    className="form-input"
                    value={userData.phone}
                    onChange={(e) => setUserData({...userData, phone: e.target.value})}
                  />
                </div>

                <div className="form-group">
                  <label className="form-label">LinkedIn Profile URL *</label>
                  <input
                    type="url"
                    required
                    placeholder="https://linkedin.com/in/yourprofile"
                    className="form-input"
                    value={userData.linkedin}
                    onChange={(e) => setUserData({...userData, linkedin: e.target.value})}
                  />
                </div>

                <div className="form-group">
                  <label className="form-label">Experience (Years)</label>
                  <select
                    className="form-select"
                    value={userData.experienceYears}
                    onChange={(e) => setUserData({...userData, experienceYears: e.target.value})}
                  >
                    {[...Array(11)].map((_, i) => (
                      <option key={i} value={i}>{i} years</option>
                    ))}
                  </select>
                </div>

                <div className="form-group">
                  <label className="form-label">Experience (Months)</label>
                  <select
                    className="form-select"
                    value={userData.experienceMonths}
                    onChange={(e) => setUserData({...userData, experienceMonths: e.target.value})}
                  >
                    {[...Array(12)].map((_, i) => (
                      <option key={i} value={i}>{i} months</option>
                    ))}
                  </select>
                </div>

                <div className="form-group form-group-full">
                  <label className="form-label">Location</label>
                  <input
                    type="text"
                    placeholder="Enter your city name..."
                    className="form-input"
                    value={userData.location}
                    onChange={(e) => setUserData({...userData, location: e.target.value})}
                  />
                </div>
              </div>
            </div>

            {/* Job URL Section - Single URL */}
            <div className="form-section">
              <h2 className="form-section-title">Job URL</h2>
              <p className="form-hint">
                Paste a single LinkedIn Easy Apply job URL
              </p>
              <input
                type="url"
                placeholder="https://www.linkedin.com/jobs/view/123456789"
                className="form-input"
                value={jobUrls}
                onChange={(e) => setJobUrls(e.target.value)}
                required
              />
              <p className="form-hint">
                💡 Tip: After applying to your job, the system may continue to LinkedIn&apos;s similar recommended positions (typically 3-5 applications total)
              </p>
            </div>

            {/* Test Mode Checkbox */}
            <div className="checkbox-wrapper">
              <input
                type="checkbox"
                id="testMode"
                checked={testMode}
                onChange={(e) => setTestMode(e.target.checked)}
                className="checkbox-input"
              />
              <label htmlFor="testMode" className="checkbox-label">
                Test Mode (Don&apos;t actually submit - just fill forms)
              </label>
            </div>

            {/* Submit Button */}
            <button
              type="submit"
              disabled={isRunning}
              className={`btn ${
                isRunning 
                  ? 'btn-disabled' 
                  : testMode
                    ? 'btn-test'
                    : 'btn-live'
              }`}
            >
              {isRunning 
                ? '🔄 Running...' 
                : testMode 
                  ? '🧪 Test Run (Won\'t Submit)' 
                  : '🎯 Apply For Real (WILL SUBMIT)'}
            </button>
          </form>
        </div>

        {/* Status Section */}
        {status.length > 0 && (
          <div className="status-card">
            <h2 className="status-title">Application Status</h2>
            <div className="status-list">
              {status.map((item, idx) => (
                <div key={idx} className="status-item">
                  <span className="status-job">{item.job}</span>
                  <span className="status-badge">{item.status}</span>
                </div>
              ))}
            </div>
          </div>
        )}

        {/* Footer */}
        <div className="footer">
          <p>Built with Amazon Nova AI • Powered by Selenium</p>
          <p className="footer-text">
            💡 Make sure you&apos;re logged into LinkedIn in your browser
          </p>
        </div>
      </div>
    </div>
  )
}