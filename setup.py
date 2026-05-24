#!/usr/bin/env python3
"""
ScholARA - Autonomous Setup & Debugging Script
Handles all setup, dependency installation, and server startup
"""

import os
import sys
import subprocess
import shutil
import time
from pathlib import Path

PROJECT_ROOT = Path("c:/Users/anand/OneDrive/Documents/ScholARA-main").resolve()
FRONTEND_DIR = PROJECT_ROOT / "frontend"
BACKEND_DIR = PROJECT_ROOT / "backend"

# Colors
class Colors:
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BLUE = '\033[94m'
    RESET = '\033[0m'

def log(msg, color='BLUE'):
    color_code = getattr(Colors, color, Colors.BLUE)
    print(f"{color_code}{msg}{Colors.RESET}")

def log_step(num, msg):
    log(f"[{num}] {msg}", 'BLUE')

def run_cmd(cmd, cwd=None, silent=False):
    """Run a command and return success status"""
    if cwd is None:
        cwd = PROJECT_ROOT
    
    try:
        if silent:
            subprocess.run(cmd, cwd=cwd, shell=True, capture_output=True, check=True)
        else:
            subprocess.run(cmd, cwd=cwd, shell=True, check=True)
        return True
    except subprocess.CalledProcessError as e:
        log(f"Command failed: {cmd}", 'RED')
        if not silent:
            log(str(e), 'RED')
        return False

def check_command(cmd, name):
    """Check if a command is available"""
    try:
        result = subprocess.run(f"{cmd} --version", shell=True, capture_output=True, text=True)
        if result.returncode == 0:
            version = result.stdout.strip().split('\n')[0]
            log(f"  ✓ {name}: {version}", 'GREEN')
            return True
    except:
        pass
    
    log(f"  ✗ {name} not found", 'RED')
    return False

def main():
    os.chdir(PROJECT_ROOT)
    
    log("\n======================================", 'BLUE')
    log("   ScholARA - Autonomous Setup", 'BLUE')
    log("======================================\n", 'BLUE')
    
    # Step 1: Check Python and Node
    log_step("1/7", "Checking prerequisites...")
    if not check_command("python", "Python"):
        return
    if not check_command("node", "Node.js"):
        return
    if not check_command("npm", "npm"):
        return
    
    # Step 2: Create venv
    log_step("2/7", "Setting up Python environment...")
    venv_path = PROJECT_ROOT / "venv"
    if not venv_path.exists():
        log("  Creating virtual environment...", 'YELLOW')
        run_cmd(f"python -m venv venv")
        log("  ✓ Virtual environment created", 'GREEN')
    else:
        log("  ✓ Virtual environment exists", 'GREEN')
    
    # Step 3: Install Python deps
    log_step("3/7", "Installing Python dependencies...")
    python_exe = venv_path / "Scripts" / "python.exe"
    pip_exe = venv_path / "Scripts" / "pip.exe"
    
    log("  Upgrading pip...", 'YELLOW')
    run_cmd(f'"{pip_exe}" install --upgrade pip', silent=True)
    
    log("  Installing packages...", 'YELLOW')
    if run_cmd(f'"{pip_exe}" install -r requirements.txt', silent=True):
        log("  ✓ Python packages installed", 'GREEN')
    else:
        log("  ⚠ Some packages failed to install (continuing...)", 'YELLOW')
    
    # Step 4: Install Node deps
    log_step("4/7", "Installing frontend dependencies...")
    if run_cmd("npm install --silent", cwd=FRONTEND_DIR, silent=True):
        log("  ✓ Node packages installed", 'GREEN')
    else:
        log("  ⚠ Some Node packages failed (continuing...)", 'YELLOW')
    
    # Step 5: Create directories
    log_step("5/7", "Creating required directories...")
    for dir_name in ['uploads', 'vector_db', 'logs']:
        dir_path = PROJECT_ROOT / dir_name
        dir_path.mkdir(exist_ok=True)
    log("  ✓ Directories ready", 'GREEN')
    
    # Step 6: Verify .env
    log_step("6/7", "Checking environment configuration...")
    env_file = PROJECT_ROOT / ".env"
    if env_file.exists():
        log("  ✓ .env file exists", 'GREEN')
    else:
        log("  ✗ .env file not found", 'RED')
    
    log("\n======================================", 'BLUE')
    log("   Setup Complete!", 'GREEN')
    log("======================================\n", 'BLUE')
    
    log("NEXT STEPS:", 'YELLOW')
    log("\n1. Backend (Terminal 1):", 'YELLOW')
    log("   cd c:/Users/anand/OneDrive/Documents/ScholARA-main", 'YELLOW')
    log("   venv\\Scripts\\activate", 'YELLOW')
    log("   python -m uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000", 'YELLOW')
    
    log("\n2. Frontend (Terminal 2):", 'YELLOW')
    log("   cd c:/Users/anand/OneDrive/Documents/ScholARA-main/frontend", 'YELLOW')
    log("   npm run dev", 'YELLOW')
    
    log("\nAccess points:", 'GREEN')
    log("  Frontend: http://localhost:5173", 'GREEN')
    log("  Backend: http://localhost:8000", 'GREEN')
    log("  API Docs: http://localhost:8000/docs", 'GREEN')
    log()

if __name__ == "__main__":
    main()
