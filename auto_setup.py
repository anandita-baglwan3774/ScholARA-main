#!/usr/bin/env python3
"""
ScholARA - Autonomous Full Setup and Startup Script
Handles dependency installation and starts both backend and frontend servers.
"""

import os
import sys
import subprocess
import threading
import time
from pathlib import Path

PROJECT_ROOT = Path("c:/Users/anand/OneDrive/Documents/ScholARA-main").resolve()
FRONTEND_DIR = PROJECT_ROOT / "frontend"
BACKEND_DIR = PROJECT_ROOT

class Terminal:
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    RED = '\033[91m'
    BLUE = '\033[94m'
    CYAN = '\033[96m'
    RESET = '\033[0m'
    
    @staticmethod
    def log(msg, color='BLUE'):
        color_code = getattr(Terminal, color.upper(), Terminal.BLUE)
        print(f"{color_code}{msg}{Terminal.RESET}")

def run_command(cmd, cwd=None, capture=False, env=None):
    """Execute a command synchronously."""
    if cwd is None:
        cwd = PROJECT_ROOT
    
    try:
        if capture:
            result = subprocess.run(
                cmd, cwd=cwd, shell=True, capture_output=True, text=True,
                timeout=300, env=env
            )
            return result.returncode == 0, result.stdout, result.stderr
        else:
            result = subprocess.run(
                cmd, cwd=cwd, shell=True, timeout=300, env=env
            )
            return result.returncode == 0, "", ""
    except subprocess.TimeoutExpired:
        return False, "", "Command timed out"
    except Exception as e:
        return False, "", str(e)

def setup_phase():
    """Handle all setup tasks."""
    Terminal.log("\n" + "="*50, 'BLUE')
    Terminal.log("   ScholARA - Autonomous Setup", 'BLUE')
    Terminal.log("="*50 + "\n", 'BLUE')
    
    # Step 1: Check Python and Node
    Terminal.log("[1/6] Checking prerequisites...", 'CYAN')
    
    success, out, err = run_command("python --version", capture=True)
    if success:
        version = out.strip()
        Terminal.log(f"  ✓ Python: {version}", 'GREEN')
    else:
        Terminal.log("  ✗ Python not found!", 'RED')
        return False
    
    success, out, err = run_command("node --version", capture=True)
    if success:
        version = out.strip()
        Terminal.log(f"  ✓ Node.js: {version}", 'GREEN')
    else:
        Terminal.log("  ✗ Node.js not found!", 'RED')
        return False
    
    # Step 2: Create venv
    Terminal.log("\n[2/6] Setting up Python environment...", 'CYAN')
    venv_path = PROJECT_ROOT / "venv"
    if not venv_path.exists():
        Terminal.log("  Creating virtual environment...", 'YELLOW')
        success, _, err = run_command("python -m venv venv", cwd=PROJECT_ROOT)
        if success:
            Terminal.log("  ✓ Virtual environment created", 'GREEN')
        else:
            Terminal.log(f"  ✗ Failed to create venv: {err}", 'RED')
            return False
    else:
        Terminal.log("  ✓ Virtual environment exists", 'GREEN')
    
    # Step 3: Install Python deps
    Terminal.log("\n[3/6] Installing Python dependencies...", 'CYAN')
    python_exe = str(venv_path / "Scripts" / "python.exe")
    pip_exe = str(venv_path / "Scripts" / "pip.exe")
    
    Terminal.log("  Upgrading pip...", 'YELLOW')
    run_command(f'"{pip_exe}" install --upgrade pip --quiet', cwd=PROJECT_ROOT)
    
    Terminal.log("  Installing packages from requirements.txt...", 'YELLOW')
    success, _, err = run_command(f'"{pip_exe}" install -r requirements.txt', cwd=PROJECT_ROOT)
    if success or "Successfully installed" in err:
        Terminal.log("  ✓ Python packages installed", 'GREEN')
    else:
        Terminal.log("  ⚠ Some packages had issues (continuing...)", 'YELLOW')
    
    # Step 4: Install Node deps
    Terminal.log("\n[4/6] Installing frontend dependencies...", 'CYAN')
    Terminal.log("  Running npm install...", 'YELLOW')
    success, _, err = run_command("npm install --silent", cwd=FRONTEND_DIR)
    if success:
        Terminal.log("  ✓ Node packages installed", 'GREEN')
    else:
        Terminal.log("  ⚠ Some npm packages had issues (continuing...)", 'YELLOW')
    
    # Step 5: Create directories
    Terminal.log("\n[5/6] Creating required directories...", 'CYAN')
    for dir_name in ['uploads', 'vector_db', 'logs']:
        dir_path = PROJECT_ROOT / dir_name
        dir_path.mkdir(exist_ok=True)
    Terminal.log("  ✓ Directories created", 'GREEN')
    
    # Step 6: Verify .env
    Terminal.log("\n[6/6] Checking environment configuration...", 'CYAN')
    env_file = PROJECT_ROOT / ".env"
    if env_file.exists():
        Terminal.log("  ✓ .env file exists", 'GREEN')
    else:
        Terminal.log("  ✗ .env file not found", 'RED')
        return False
    
    Terminal.log("\n" + "="*50, 'GREEN')
    Terminal.log("   Setup Complete!", 'GREEN')
    Terminal.log("="*50 + "\n", 'GREEN')
    
    return True

def start_backend():
    """Start the FastAPI backend server."""
    Terminal.log("\n[BACKEND] Starting FastAPI server...", 'BLUE')
    Terminal.log("  Listening on http://0.0.0.0:8000", 'CYAN')
    Terminal.log("  API Docs: http://localhost:8000/docs\n", 'CYAN')
    
    python_exe = str(PROJECT_ROOT / "venv" / "Scripts" / "python.exe")
    env = os.environ.copy()
    env['PYTHONUNBUFFERED'] = '1'
    
    cmd = f'"{python_exe}" -m uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000'
    
    try:
        subprocess.run(cmd, cwd=PROJECT_ROOT, shell=True, env=env)
    except KeyboardInterrupt:
        Terminal.log("\n[BACKEND] Shutting down...", 'YELLOW')

def start_frontend():
    """Start the Vite frontend dev server."""
    time.sleep(2)  # Wait for backend to start
    Terminal.log("\n[FRONTEND] Starting Vite dev server...", 'BLUE')
    Terminal.log("  Listening on http://localhost:5173\n", 'CYAN')
    
    cmd = "npm run dev"
    
    try:
        subprocess.run(cmd, cwd=FRONTEND_DIR, shell=True)
    except KeyboardInterrupt:
        Terminal.log("\n[FRONTEND] Shutting down...", 'YELLOW')

def interactive_mode():
    """Show menu and let user choose what to do."""
    Terminal.log("\n" + "="*50, 'BLUE')
    Terminal.log("   ScholARA - Application Control", 'BLUE')
    Terminal.log("="*50 + "\n", 'BLUE')
    
    Terminal.log("Options:", 'CYAN')
    Terminal.log("  1. Start Backend (port 8000)", 'YELLOW')
    Terminal.log("  2. Start Frontend (port 5173)", 'YELLOW')
    Terminal.log("  3. Start Both (in this terminal)", 'YELLOW')
    Terminal.log("  4. Show URLs", 'YELLOW')
    Terminal.log("  5. Exit", 'YELLOW')
    
    choice = input("\nEnter choice (1-5): ").strip()
    
    if choice == '1':
        start_backend()
    elif choice == '2':
        start_frontend()
    elif choice == '3':
        # Start both in threads
        backend_thread = threading.Thread(target=start_backend, daemon=True)
        frontend_thread = threading.Thread(target=start_frontend, daemon=True)
        
        backend_thread.start()
        frontend_thread.start()
        
        try:
            while True:
                time.sleep(1)
        except KeyboardInterrupt:
            Terminal.log("\n\nShutting down...", 'YELLOW')
    elif choice == '4':
        Terminal.log("\nAccess Points:", 'GREEN')
        Terminal.log("  Frontend: http://localhost:5173", 'GREEN')
        Terminal.log("  Backend: http://localhost:8000", 'GREEN')
        Terminal.log("  API Docs: http://localhost:8000/docs", 'GREEN')
        Terminal.log("  Health Check: http://localhost:8000/health\n", 'GREEN')
    elif choice == '5':
        Terminal.log("Goodbye!", 'YELLOW')
        sys.exit(0)
    else:
        Terminal.log("Invalid choice", 'RED')

def main():
    """Main entry point."""
    os.chdir(PROJECT_ROOT)
    
    # Run setup
    if not setup_phase():
        Terminal.log("\n✗ Setup failed!", 'RED')
        sys.exit(1)
    
    # Show menu or start servers
    Terminal.log("Setup is complete! You can now:", 'GREEN')
    Terminal.log("  • Run start_app.bat to start everything", 'YELLOW')
    Terminal.log("  • Manually start backend and frontend", 'YELLOW')
    Terminal.log("\nAccess points:", 'GREEN')
    Terminal.log("  Frontend: http://localhost:5173", 'GREEN')
    Terminal.log("  Backend: http://localhost:8000", 'GREEN')
    Terminal.log("  API Docs: http://localhost:8000/docs", 'GREEN')

if __name__ == "__main__":
    main()
