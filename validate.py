#!/usr/bin/env python3
"""
ScholARA - System Validation Script
Tests all components before full startup
"""

import subprocess
import sys
import os
from pathlib import Path

PROJECT_ROOT = Path("c:/Users/anand/OneDrive/Documents/ScholARA-main").resolve()
FRONTEND_DIR = PROJECT_ROOT / "frontend"

def check(name, cmd, cwd=None):
    """Run a check and report results."""
    try:
        result = subprocess.run(
            cmd, shell=True, cwd=cwd or PROJECT_ROOT,
            capture_output=True, text=True, timeout=30
        )
        if result.returncode == 0:
            print(f"✓ {name}")
            return True
        else:
            print(f"✗ {name}")
            if result.stderr:
                print(f"  Error: {result.stderr[:200]}")
            return False
    except Exception as e:
        print(f"✗ {name}: {str(e)[:100]}")
        return False

def main():
    os.chdir(PROJECT_ROOT)
    
    print("\nScholARA - System Validation\n")
    
    # Check Python
    if not check("Python installed", "python --version"):
        sys.exit(1)
    
    # Check Node
    if not check("Node.js installed", "node --version"):
        sys.exit(1)
    
    # Check venv
    venv_path = PROJECT_ROOT / "venv"
    if venv_path.exists():
        print("✓ Virtual environment exists")
    else:
        print("✗ Virtual environment not found")
        print("  Creating venv...")
        subprocess.run("python -m venv venv", shell=True, cwd=PROJECT_ROOT)
    
    # Check Python packages
    python_exe = str(venv_path / "Scripts" / "python.exe")
    if not check("FastAPI installed", f'"{python_exe}" -c "import fastapi; print(fastapi.__version__)"'):
        print("  Installing requirements...")
        subprocess.run(f'"{python_exe}" -m pip install -r requirements.txt --quiet', shell=True, cwd=PROJECT_ROOT)
    
    # Check Node packages
    if not (FRONTEND_DIR / "node_modules").exists():
        print("✗ Node modules not found")
        print("  Installing npm packages...")
        subprocess.run("npm install --silent", shell=True, cwd=FRONTEND_DIR)
    else:
        print("✓ Node modules exist")
    
    # Check .env
    if (PROJECT_ROOT / ".env").exists():
        print("✓ .env file exists")
    else:
        print("✗ .env file not found")
    
    print("\n✓ System validation complete!")
    print("\nYou can now:")
    print("  1. Run start_app.bat to start everything")
    print("  2. Or manually:")
    print("     - Backend: venv\\Scripts\\activate && python -m uvicorn backend.main:app --reload")
    print("     - Frontend: cd frontend && npm run dev")

if __name__ == "__main__":
    main()
