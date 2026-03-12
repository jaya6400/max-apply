import { NextRequest, NextResponse } from 'next/server'
import { spawn } from 'child_process'
import path from 'path'
import os from 'os'

export async function POST(request: NextRequest) {
  try {
    const body = await request.json()
    const { userData, jobUrls, testMode } = body

    // Handle single URL (string) or convert from array
    let jobUrl: string
    
    if (typeof jobUrls === 'string') {
      jobUrl = jobUrls.trim()
    } else if (Array.isArray(jobUrls)) {
      // If array passed, take first URL
      jobUrl = jobUrls[0]?.trim() || ''
    } else {
      jobUrl = ''
    }
    
    // Validate URL
    if (!jobUrl) {
      return NextResponse.json(
        { success: false, error: 'Please enter a job URL' },
        { status: 400 }
      )
    }

    // Validate it's a LinkedIn URL
    if (!jobUrl.includes('linkedin.com')) {
      return NextResponse.json(
        { success: false, error: 'Please enter a valid LinkedIn job URL' },
        { status: 400 }
      )
    }

    // Path to Python script
    const pythonScript = path.join(process.cwd(), '..', 'automation', 'linkedin_navigator.py')
    
    console.log(`Processing job: ${jobUrl}`)
    console.log(`Test mode: ${testMode}`)
    
    try {
      const result = await runPythonScript(pythonScript, userData, jobUrl, testMode)
      
      return NextResponse.json({ 
        success: true, 
        results: [{
          job: jobUrl,
          status: result.success ? '✅ Applied Successfully' : '❌ Application Failed',
          message: result.message
        }]
      })
      
    } catch (error: any) {
      console.error('Python script error:', error)
      
      return NextResponse.json({ 
        success: true,  // Return success to show result in UI
        results: [{
          job: jobUrl,
          status: '❌ Failed',
          message: error.message || 'Application failed'
        }]
      })
    }

  } catch (error: any) {
    console.error('API Error:', error)
    return NextResponse.json(
      { success: false, error: error.message },
      { status: 500 }
    )
  }
}

function runPythonScript(
  scriptPath: string, 
  userData: any, 
  jobUrl: string,
  testMode: boolean = true
): Promise<any> {
  return new Promise((resolve, reject) => {
    const args = [
      scriptPath,
      '-n', userData.name,
      '-e', userData.email,
      '-p', userData.phone,
      '-l', userData.linkedin,
      '--exp-years', userData.experienceYears,
      '--exp-months', userData.experienceMonths,
      '--location', userData.location,
      '--job-url', jobUrl,
    ]

    // Only add --submit if NOT in test mode
    if (!testMode) {
      args.push('--submit')
    }

    // Get Python from venv (project root)
    const isWindows = os.platform() === 'win32'
    const venvPath = path.join(process.cwd(), '..', 'venv')
    const pythonPath = isWindows 
      ? path.join(venvPath, 'Scripts', 'python.exe')
      : path.join(venvPath, 'bin', 'python')

    console.log('Using Python:', pythonPath)
    console.log('Running script:', scriptPath)
    console.log('Args:', args)

    const python = spawn(pythonPath, args)

    let output = ''
    let errorOutput = ''

    python.stdout.on('data', (data) => {
      const text = data.toString()
      output += text
      console.log(text)
    })

    python.stderr.on('data', (data) => {
      const text = data.toString()
      errorOutput += text
      console.error(text)
    })

    python.on('close', (code) => {
      if (code === 0) {
        resolve({
          success: true,
          message: testMode 
            ? 'Application completed (test mode - not submitted)' 
            : 'Application submitted successfully'
        })
      } else {
        reject(new Error(`Application failed (exit code ${code}): ${errorOutput || 'Unknown error'}`))
      }
    })

    python.on('error', (error) => {
      reject(new Error(`Failed to start automation: ${error.message}`))
    })
  })
}