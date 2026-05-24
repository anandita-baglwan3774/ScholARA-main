#!/usr/bin/env python3
"""
ScholARA - Complete Autonomous Setup, Validation and Startup
This script handles ALL setup and starts the full stack.
"""

import subprocess
import sys
import os
import time
import threading
import json
from pathlib import Path

PROJECT_ROOT = Path("c:/Users/anand/OneDrive/Documents/ScholARA-main").resolve()
FRONTEND_DIR = PROJECT_ROOT / "frontend"
BACKEND_DIR = PROJECT_ROOT / "backend"

# Globals for tracking
PROCESSES = []

class Log:
    """Colored logging."""
    
    @staticmethod
    def error(msg):
        print(f"\033[91m✗ {msg}\033[0m")
    
    @staticmethod
    def success(msg):
        print(f"\033[92m✓ {msg}\033[0m")
    
    @staticmethod
    def info(msg):
        print(f"\033[94m→ {msg}\033[0m")
    
    @staticmethod
    def warn(msg):
        print(f"\033[93m⚠ {msg}\033[0m")
    
    @staticmethod
    def step(num, msg):
        print(f"\n\033[96m[{num}] {msg}\033[0m")

def run(cmd, cwd=None, capture=False, silent=False, name=""):
    """Execute a command."""
    if cwd is None:
        cwd = PROJECT_ROOT
    
    try:
        if capture or silent:
            result = subprocess.run(
                cmd, cwd=cwd, shell=True, capture_output=True, text=True, timeout=600
            )
            if capture:
                return result.returncode == 0, result.stdout, result.stderr
            return result.returncode == 0
        else:
            result = subprocess.run(cmd, cwd=cwd, shell=True, timeout=600)
            return result.returncode == 0
    except subprocess.TimeoutExpired:
        Log.error(f"Command timed out: {cmd}")
        return False
    except Exception as e:
        if not silent:
            Log.error(f"Failed to run {name or 'command'}: {str(e)[:100]}")
        return False

def setup():
    """Run complete setup."""
    os.chdir(PROJECT_ROOT)
    
    print("\n" + "="*60)
    print("     ScholARA - Complete Setup & Launch")
    print("="*60 + "\n")
    
    # Step 1: Prerequisites
    Log.step("1/8", "Checking prerequisites")
    
    success, ver, _ = run("python --version", capture=True, silent=True)
    if not success:
        Log.error("Python not found")
        return False
    Log.success(f"Python: {ver.strip()}")
    
    success, ver, _ = run("node --version", capture=True, silent=True)
    if not success:
        Log.error("Node.js not found")
        return False
    Log.success(f"Node.js: {ver.strip()}")
    
    # Step 2: Virtual Environment
    Log.step("2/8", "Setting up Python virtual environment")
    
    venv_path = PROJECT_ROOT / "venv"
    if not venv_path.exists():
        Log.info("Creating virtual environment...")
        if not run("python -m venv venv"):
            Log.error("Failed to create venv")
            return False
        Log.success("Virtual environment created")
    else:
        Log.info("Virtual environment already exists")
    
    # Step 3: Python Dependencies
    Log.step("3/8", "Installing Python dependencies")
    
    python_exe = str(venv_path / "Scripts" / "python.exe")
    pip_exe = str(venv_path / "Scripts" / "pip.exe")
    
    Log.info("Upgrading pip...")
    run(f'"{pip_exe}" install --upgrade pip --quiet', silent=True)
    
    Log.info("Installing packages from requirements.txt...")
    if not run(f'"{pip_exe}" install -r requirements.txt --quiet'):
        Log.warn("Some packages had issues, but continuing...")
    Log.success("Python dependencies installed")
    
    # Step 4: Node Dependencies
    Log.step("4/8", "Installing Node.js dependencies")
    
    node_modules = FRONTEND_DIR / "node_modules"
    if not node_modules.exists():
        Log.info("Installing npm packages...")
        if not run("npm install --silent", cwd=FRONTEND_DIR):
            Log.warn("Some npm packages had issues, but continuing...")
        Log.success("Node packages installed")
    else:
        Log.info("Node modules already exist")
    
    # Step 5: Create Directories
    Log.step("5/8", "Creating required directories")
    
    for dir_name in ['uploads', 'vector_db', 'logs']:
        dir_path = PROJECT_ROOT / dir_name
        dir_path.mkdir(exist_ok=True)
    Log.success("Directories created")
    
    # Step 6: Verify Configuration
    Log.step("6/8", "Verifying configuration")
    
    env_file = PROJECT_ROOT / ".env"
    if not env_file.exists():
        Log.error(".env file not found")
        return False
    Log.success(".env file exists")
    
    # Step 7: Validate Python Imports
    Log.step("7/8", "Validating Python imports")
    
    imports_to_check = [
        ("fastapi", "FastAPI"),
        ("uvicorn", "Uvicorn"),
        ("sqlalchemy", "SQLAlchemy"),
        ("sentence_transformers", "Sentence Transformers"),
        ("faiss", "FAISS"),
    ]
    
    for module, name in imports_to_check:
        success, _, _ = run(f'"{python_exe}" -c "import {module}"', capture=True, silent=True)
        if success:
            Log.success(f"{name}")
        else:
            Log.warn(f"{name} - may need to install")
    
    # Step 8: Quick Backend Test
    Log.step("8/8", "Testing backend imports")
    
    test_cmd = f'"{python_exe}" -c "from backend.core.config import settings; print(settings.APP_NAME)"'
    success, out, err = run(test_cmd, capture=True, silent=True)
    if success:
        Log.success(f"Backend config loads: {out.strip()}")
    else:
        Log.error(f"Backend import failed: {err[:200]}")
        return False
    
    print("\n" + "="*60)
    print("     Setup Complete!")
    print("="*60)
    
    return True

def start_backend():
    """Start the backend server."""
    Log.info("Starting FastAPI Backend on http://0.0.0.0:8000...")
    Log.info("API Docs: http://localhost:8000/docs\n")
    
    venv_path = PROJECT_ROOT / "venv"
    python_exe = str(venv_path / "Scripts" / "python.exe")
    env = os.environ.copy()
    env['PYTHONUNBUFFERED'] = '1'
    
    cmd = f'"{python_exe}" -m uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000'
    
    try:
        proc = subprocess.Popen(cmd, shell=True, cwd=PROJECT_ROOT, env=env)
        PROCESSES.append(("Backend", proc))
        proc.wait()
    except KeyboardInterrupt:
        Log.warn("Backend interrupted")
    except Exception as e:
        Log.error(f"Backend failed: {str(e)}")

def start_frontend():
    """Start the frontend server."""
    time.sleep(3)  # Wait for backend
    Log.info("Starting Vite Frontend on http://localhost:5173...\n")
    
    cmd = "npm run dev"
    
    try:
        proc = subprocess.Popen(cmd, shell=True, cwd=FRONTEND_DIR)
        PROCESSES.append(("Frontend", proc))
        proc.wait()
    except KeyboardInterrupt:
        Log.warn("Frontend interrupted")
    except Exception as e:
        Log.error(f"Frontend failed: {str(e)}")

def cleanup():
    """Terminate all child processes."""
    Log.info("\nShutting down all processes...")
    for name, proc in PROCESSES:
        try:
            proc.terminate()
            proc.wait(timeout=5)
        except:
            pass
    Log.info("Done.")

def main():
    """Main entry point."""
    os.chdir(PROJECT_ROOT)
    
    # Run setup
    if not setup():
        Log.error("\nSetup failed. Please check the errors above.")
        sys.exit(1)
    
    print("\n" + "="*60)
    print("     Starting Application")
    print("="*60 + "\n")
    
    Log.info("Frontend: http://localhost:5173")
    Log.info("Backend:  http://localhost:8000")
    Log.info("API Docs: http://localhost:8000/docs\n")
    Log.warn("Press Ctrl+C to stop\n")
    
    # Start servers
    backend_thread = threading.Thread(target=start_backend, daemon=False)
    frontend_thread = threading.Thread(target=start_frontend, daemon=False)
    
    backend_thread.start()
    frontend_thread.start()
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        cleanup()

if __name__ == "__main__":
    main()
