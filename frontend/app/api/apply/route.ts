import { NextRequest, NextResponse } from 'next/server'
import { spawn } from 'child_process'
import path from 'path'
import os from 'os'

export async function POST(request: NextRequest) {
  try {
    const body = await request.json()
    const { userData, jobUrls, testMode } = body

    // Path to your Python script
    const pythonScript = path.join(process.cwd(), '..', 'automation', 'linkedin_navigator.py')
    
    const results = []

    // Process each job URL
    for (const jobUrl of jobUrls) {
      console.log(`Processing: ${jobUrl}`)
      
      try {
        const result = await runPythonScript(pythonScript, userData, jobUrl, testMode)
        results.push({
          job: jobUrl,
          status: result.success ? ' Applied' : ' Failed',
          message: result.message
        })
      } catch (error: any) {
        results.push({
          job: jobUrl,
          status: ' Failed',
          message: error.message
        })
      }
    }

    return NextResponse.json({ success: true, results })

  } catch (error: any) {
    console.error('API Error:', error)
    return NextResponse.json(
      { success: false, error: error.message },
      { status: 500 }
    )
  }
}

function runPythonScript(scriptPath: string, userData: any, jobUrl: string, testMode: boolean = true): Promise<any> {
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

    // Get Python from venv
    const isWindows = os.platform() === 'win32'
    const venvPath = path.join(process.cwd(), '..', 'venv')
    const pythonPath = isWindows 
      ? path.join(venvPath, 'Scripts', 'python.exe')
      : path.join(venvPath, 'bin', 'python')

    console.log('Using Python:', pythonPath)
    console.log('Running script:', scriptPath)

    const python = spawn(pythonPath, args)

    let output = ''
    let errorOutput = ''

    python.stdout.on('data', (data) => {
      output += data.toString()
      console.log(data.toString())
    })

    python.stderr.on('data', (data) => {
      errorOutput += data.toString()
      console.error(data.toString())
    })

    python.on('close', (code) => {
      if (code === 0) {
        resolve({
          success: true,
          message: 'Application submitted successfully'
        })
      } else {
        reject(new Error(`Python script exited with code ${code}: ${errorOutput}`))
      }
    })

    python.on('error', (error) => {
      reject(new Error(`Failed to start Python: ${error.message}`))
    })
  })
}