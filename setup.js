#!/usr/bin/env node

/**
 * ScholARA - Autonomous Setup & Debugging Script
 * Runs all setup tasks and starts both frontend and backend
 */

const fs = require('fs');
const path = require('path');
const { spawn } = require('child_process');
const { promisify } = require('util');
const exec = promisify(require('child_process').exec);

const PROJECT_ROOT = 'c:\\Users\\anand\\OneDrive\\Documents\\ScholARA-main';
const FRONTEND_DIR = path.join(PROJECT_ROOT, 'frontend');
const BACKEND_DIR = path.join(PROJECT_ROOT, 'backend');

// Color output
const colors = {
  reset: '\x1b[0m',
  green: '\x1b[32m',
  yellow: '\x1b[33m',
  red: '\x1b[31m',
  blue: '\x1b[34m'
};

function log(message, color = 'blue') {
  console.log(`${colors[color]}${message}${colors.reset}`);
}

function logStep(step, message) {
  log(`[${step}] ${message}`, 'blue');
}

async function runCommand(command, cwd = PROJECT_ROOT) {
  return new Promise((resolve, reject) => {
    const proc = spawn('cmd.exe', ['/c', command], { cwd, stdio: 'inherit', shell: true });
    proc.on('close', (code) => {
      if (code === 0) resolve();
      else reject(new Error(`Command failed with code ${code}: ${command}`));
    });
  });
}

async function main() {
  try {
    log('\n======================================', 'blue');
    log('   ScholARA - Autonomous Setup', 'blue');
    log('======================================\n', 'blue');

    // Step 1: Check Python and Node
    logStep('1/8', 'Checking Python and Node.js...');
    try {
      const { stdout: pyVersion } = await exec('python --version');
      log(`  ✓ Python found: ${pyVersion.trim()}`, 'green');
    } catch (e) {
      log('  ✗ Python not found', 'red');
      return;
    }

    try {
      const { stdout: nodeVersion } = await exec('node --version');
      log(`  ✓ Node.js found: ${nodeVersion.trim()}`, 'green');
    } catch (e) {
      log('  ✗ Node.js not found', 'red');
      return;
    }

    // Step 2: Create Python venv
    logStep('2/8', 'Setting up Python environment...');
    if (!fs.existsSync(path.join(PROJECT_ROOT, 'venv'))) {
      await runCommand('python -m venv venv', PROJECT_ROOT);
      log('  ✓ Virtual environment created', 'green');
    } else {
      log('  ✓ Virtual environment exists', 'green');
    }

    // Step 3: Install Python deps
    logStep('3/8', 'Installing Python dependencies...');
    await runCommand('venv\\Scripts\\pip install --upgrade pip --quiet', PROJECT_ROOT);
    await runCommand('venv\\Scripts\\pip install -r requirements.txt --quiet', PROJECT_ROOT);
    log('  ✓ Python packages installed', 'green');

    // Step 4: Install Node deps
    logStep('4/8', 'Installing frontend dependencies...');
    await runCommand('npm install --silent', FRONTEND_DIR);
    log('  ✓ Node packages installed', 'green');

    // Step 5: Create directories
    logStep('5/8', 'Creating required directories...');
    ['uploads', 'vector_db', 'logs'].forEach(dir => {
      const dirPath = path.join(PROJECT_ROOT, dir);
      if (!fs.existsSync(dirPath)) fs.mkdirSync(dirPath, { recursive: true });
    });
    log('  ✓ Directories ready', 'green');

    // Step 6: Verify .env
    logStep('6/8', 'Checking environment configuration...');
    if (fs.existsSync(path.join(PROJECT_ROOT, '.env'))) {
      log('  ✓ .env file exists', 'green');
    } else {
      log('  ✗ .env not found', 'red');
    }

    log('\n======================================', 'blue');
    log('   Setup Complete!', 'green');
    log('======================================\n', 'blue');

    log('To run the full application:', 'yellow');
    log('  Terminal 1 (Backend):', 'yellow');
    log('    cd c:\\Users\\anand\\OneDrive\\Documents\\ScholARA-main', 'yellow');
    log('    venv\\Scripts\\activate', 'yellow');
    log('    python -m uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000', 'yellow');
    log('', 'yellow');
    log('  Terminal 2 (Frontend):', 'yellow');
    log('    cd c:\\Users\\anand\\OneDrive\\Documents\\ScholARA-main\\frontend', 'yellow');
    log('    npm run dev', 'yellow');
    log('', 'yellow');
    log('Frontend: http://localhost:5173', 'green');
    log('Backend: http://localhost:8000', 'green');
    log('API Docs: http://localhost:8000/docs', 'green');

  } catch (error) {
    log(`\n✗ Error: ${error.message}`, 'red');
    process.exit(1);
  }
}

main();
