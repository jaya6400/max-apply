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
}

export default function Home() {
  const [userData, setUserData] = useState<UserData>({
    name: '',
    email: '',
    phone: '',
    linkedin: '',
    experienceYears: '0',
    experienceMonths: '0',
    location: 'Jamshedpur'
  })
  
  const [jobUrls, setJobUrls] = useState('')
  const [status, setStatus] = useState<StatusItem[]>([])
  const [isRunning, setIsRunning] = useState(false)
  const [testMode, setTestMode] = useState(true)  // Default to test mode

  const handleSubmit = async (e: React.FormEvent) => {
    e.preventDefault()
    
    const urls = jobUrls.split('\n').filter(url => url.trim())
    
    if (urls.length === 0) {
      alert('Please enter at least one job URL')
      return
    }
    
    setIsRunning(true)
    setStatus([{ job: 'Starting automation...', status: '🔄' }])
    
    try {
      // Call our API
      const response = await fetch('/api/apply', {
        method: 'POST',
        headers: {
          'Content-Type': 'application/json',
        },
        body: JSON.stringify({
          userData,
          jobUrls: urls,
          testMode
        })
      })

      const data = await response.json()
      
      if (data.success) {
        setStatus(data.results)
      } else {
        setStatus([{
          job: 'Error',
          status: '❌ ' + data.error
        }])
      }
      
    } catch (error: any) {
      setStatus([{
        job: 'Error',
        status: '❌ ' + error.message
      }])
    } finally {
      setIsRunning(false)
    }
  }

  return (
    <div className="min-h-screen bg-gradient-to-br from-blue-50 to-indigo-100 py-12 px-4">
      <div className="max-w-4xl mx-auto">
        {/* Header */}
        <div className="text-center mb-8">
          <h1 className="text-5xl font-bold text-gray-900 mb-2">
            MaxApply
          </h1>
          <p className="text-xl text-gray-600">
            AI-Powered LinkedIn Job Application Automation
          </p>
          <p className="text-sm text-gray-500 mt-2">
            Apply to multiple jobs in minutes, not hours
          </p>
        </div>

        {/* Simple Demo Banner */}
        <a
          href="https://youtube.com/your-demo-link"
          target="_blank"
          rel="noopener noreferrer"
          className="block bg-blue-600 hover:bg-blue-700 text-white rounded-xl p-5 mb-6 transition-all shadow-lg hover:shadow-xl"
        >
            <div className="flex items-center justify-between">
              <div className="flex items-center gap-3">
                <div className="bg-white/20 p-2 rounded-lg">
                  <svg className="w-6 h-6" fill="currentColor" viewBox="0 0 20 20">
                    <path d="M10 18a8 8 0 100-16 8 8 0 000 16zM9.555 7.168A1 1 0 008 8v4a1 1 0 001.555.832l3-2a1 1 0 000-1.664l-3-2z" />
                  </svg>
                </div>
                <div>
                  <p className="font-semibold">Watch 3-Minute Demo</p>
                  <p className="text-blue-100 text-sm">See how AI automates job applications</p>
                </div>
              </div>
              <svg className="w-5 h-5" fill="none" stroke="currentColor" viewBox="0 0 24 24">
                <path strokeLinecap="round" strokeLinejoin="round" strokeWidth={2} d="M9 5l7 7-7 7" />
              </svg>
            </div>
        </a>

        {/* Main Form */}
        <div className="bg-white rounded-2xl shadow-xl p-8 mb-6">
          <form onSubmit={handleSubmit}>
            {/* Personal Info Section */}
            <div className="mb-8">
              <h2 className="text-2xl font-semibold mb-4 text-gray-800">
                Your Information
              </h2>
              
              <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">
                    Full Name *
                  </label>
                  <input
                    type="text"
                    required
                    placeholder="e.g., Jaya Dubey"
                    className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                    value={userData.name}
                    onChange={(e) => setUserData({...userData, name: e.target.value})}
                  />
                </div>

                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">
                    Email *
                  </label>
                  <input
                    type="email"
                    required
                    placeholder="your.email@gmail.com"
                    className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                    value={userData.email}
                    onChange={(e) => setUserData({...userData, email: e.target.value})}
                  />
                </div>

                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">
                    Phone Number *
                  </label>
                  <input
                    type="tel"
                    required
                    placeholder="9xxxxxxxxx"
                    className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                    value={userData.phone}
                    onChange={(e) => setUserData({...userData, phone: e.target.value})}
                  />
                </div>

                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">
                    LinkedIn Profile URL *
                  </label>
                  <input
                    type="url"
                    required
                    placeholder="https://linkedin.com/in/yourprofile"
                    className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                    value={userData.linkedin}
                    onChange={(e) => setUserData({...userData, linkedin: e.target.value})}
                  />
                </div>

                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">
                    Experience (Years)
                  </label>
                  <select
                    className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                    value={userData.experienceYears}
                    onChange={(e) => setUserData({...userData, experienceYears: e.target.value})}
                  >
                    {[...Array(11)].map((_, i) => (
                      <option key={i} value={i}>{i} years</option>
                    ))}
                  </select>
                </div>

                <div>
                  <label className="block text-sm font-medium text-gray-700 mb-2">
                    Experience (Months)
                  </label>
                  <select
                    className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                    value={userData.experienceMonths}
                    onChange={(e) => setUserData({...userData, experienceMonths: e.target.value})}
                  >
                    {[...Array(12)].map((_, i) => (
                      <option key={i} value={i}>{i} months</option>
                    ))}
                  </select>
                </div>

                <div className="md:col-span-2">
                  <label className="block text-sm font-medium text-gray-700 mb-2">
                    Location
                  </label>
                  <input
                    type="text"
                    placeholder="Jamshedpur"
                    className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent"
                    value={userData.location}
                    onChange={(e) => setUserData({...userData, location: e.target.value})}
                  />
                </div>
              </div>
            </div>

            {/* Job URLs Section */}
            <div className="mb-8">
              <h2 className="text-2xl font-semibold mb-4 text-gray-800">
                Job URLs
              </h2>
              <p className="text-sm text-gray-600 mb-4">
                Paste LinkedIn job URLs (one per line). Only Easy Apply jobs will work.
              </p>
              <textarea
                placeholder="https://www.linkedin.com/jobs/view/123456789&#10;https://www.linkedin.com/jobs/view/987654321&#10;https://www.linkedin.com/jobs/view/456789123"
                className="w-full px-4 py-3 border border-gray-300 rounded-lg focus:ring-2 focus:ring-blue-500 focus:border-transparent font-mono text-sm"
                rows={6}
                value={jobUrls}
                onChange={(e) => setJobUrls(e.target.value)}
              />
              <p className="text-xs text-gray-500 mt-2">
                💡 Tip: Go to LinkedIn → Jobs → Filter by "Easy Apply" → Copy job URLs
              </p>
            </div>

            <div className="mb-4 flex items-center gap-3 p-4 bg-yellow-50 border border-yellow-200 rounded-lg">
              <input
                type="checkbox"
                id="testMode"
                checked={testMode}
                onChange={(e) => setTestMode(e.target.checked)}
                className="w-5 h-5"
              />
              <label htmlFor="testMode" className="text-sm font-medium text-gray-700">
                Test Mode (Don't actually submit - just fill forms)
              </label>
            </div>

            {/* Submit Button */}
            <button
              type="submit"
              disabled={isRunning}
              className={`w-full py-4 rounded-lg font-semibold text-lg transition-all ${
                isRunning 
                  ? 'bg-gray-400 cursor-not-allowed' 
                  : testMode
                    ? 'bg-yellow-500 hover:bg-yellow-600 text-white shadow-lg hover:shadow-xl'
                    : 'bg-red-600 hover:bg-red-700 text-white shadow-lg hover:shadow-xl'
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
          <div className="bg-white rounded-2xl shadow-xl p-8">
            <h2 className="text-2xl font-semibold mb-4 text-gray-800">
              Application Status
            </h2>
            <div className="space-y-3">
              {status.map((item, idx) => (
                <div 
                  key={idx} 
                  className="flex justify-between items-center p-4 bg-gray-50 rounded-lg border border-gray-200"
                >
                  <span className="text-sm text-gray-700 truncate flex-1 mr-4">
                    {item.job}
                  </span>
                  <span className="font-semibold text-sm whitespace-nowrap">
                    {item.status}
                  </span>
                </div>
              ))}
            </div>
          </div>
        )}

        {/* Footer */}
        <div className="text-center mt-8 text-gray-500 text-sm">
          <p>Built with Amazon Nova AI • Powered by Selenium</p>
          <p className="mt-2">💡 Make sure you&apos;re logged into LinkedIn in your browser</p>
        </div>
      </div>
    </div>
  )
}