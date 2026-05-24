#!/usr/bin/env python3
"""
ScholARA - Final Import Validation
Ensures all critical modules can be imported without errors
"""

import sys
from pathlib import Path

PROJECT_ROOT = Path("c:/Users/anand/OneDrive/Documents/ScholARA-main").resolve()
sys.path.insert(0, str(PROJECT_ROOT))

print("\n" + "="*60)
print("   ScholARA - Import Validation")
print("="*60 + "\n")

tests = []

def test(name, code):
    """Run a test and report results."""
    tests.append((name, code))

# Define tests
test("Backend Config", "from backend.core.config import settings; assert settings.APP_NAME")
test("Database", "from backend.core.database import init_db, get_db, Base")
test("Security", "from backend.core.security import hash_password, verify_password")
test("User Model", "from backend.models.user import User")
test("Document Model", "from backend.models.document import Document")
test("Chat Models", "from backend.models.session import ChatSession, ChatMessage")
test("Auth API", "from backend.api.auth import router")
test("Chat API", "from backend.api.chat import router")
test("Documents API", "from backend.api.documents import router")
test("Analytics API", "from backend.api.analytics import router")
test("Embedding Service", "from backend.services.embedding_service import get_embedding_service")
test("LLM Service", "from backend.services.llm_service import get_llm_service")
test("RAG Service", "from backend.services.rag_service import get_rag_service")
test("Document Service", "from backend.services.document_service import get_document_service")
test("Main App", "from backend.main import app")

# Run tests
passed = 0
failed = 0

for test_name, code in tests:
    try:
        exec(code)
        print(f"✓ {test_name}")
        passed += 1
    except Exception as e:
        print(f"✗ {test_name}: {str(e)[:80]}")
        failed += 1

print("\n" + "="*60)
print(f"Results: {passed} passed, {failed} failed")
print("="*60 + "\n")

if failed == 0:
    print("✓ All imports successful!")
    print("  Backend is ready to start.\n")
    sys.exit(0)
else:
    print("✗ Some imports failed.")
    print("  Check error messages above.\n")
    sys.exit(1)
