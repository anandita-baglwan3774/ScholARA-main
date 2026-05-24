# ScholARA - Quick Start Guide

## Autonomous Setup & Launch

This project has been set up for **complete autonomous execution** with zero manual setup needed.

### Option 1: Automatic Setup & Launch (Recommended)

Simply double-click:
```
START_HERE.bat
```

This will:
✓ Check Python and Node.js
✓ Create virtual environment
✓ Install all Python dependencies
✓ Install all frontend dependencies
✓ Create required directories
✓ Start Backend on http://localhost:8000
✓ Start Frontend on http://localhost:5173

### Option 2: Manual Setup

If the batch file doesn't work, run manually:

**Terminal 1 - Backend:**
```cmd
cd c:\Users\anand\OneDrive\Documents\ScholARA-main
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
python -m uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```

**Terminal 2 - Frontend:**
```cmd
cd c:\Users\anand\OneDrive\Documents\ScholARA-main\frontend
npm install
npm run dev
```

### Option 3: Python Setup Script

```cmd
cd c:\Users\anand\OneDrive\Documents\ScholARA-main
python fullstartup.py
```

---

## Access Points

Once running:

| Component | URL |
|-----------|-----|
| **Frontend** | http://localhost:5173 |
| **Backend** | http://localhost:8000 |
| **API Docs** | http://localhost:8000/docs |
| **Health Check** | http://localhost:8000/health |

---

## Default Credentials (for testing)

After registering, you can:

1. Click "Register" on the auth page
2. Create an account with any credentials
3. Upload a PDF/DOCX research paper
4. Ask questions about the document

---

## Project Architecture

```
ScholARA-main/
├── frontend/                  # React + Vite app
│   ├── src/
│   │   ├── pages/            # Page components
│   │   ├── components/       # Reusable components
│   │   ├── store/            # Zustand state management
│   │   └── lib/              # API client & utilities
│   └── package.json          # Dependencies
│
├── backend/                  # FastAPI + Python
│   ├── api/                  # API routes
│   ├── models/               # Database models
│   ├── services/             # Business logic (LLM, RAG, embeddings)
│   ├── core/                 # Config, database, security
│   └── main.py               # App entry point
│
├── requirements.txt          # Python dependencies
├── .env                      # Environment variables (auto-configured)
└── START_HERE.bat           # Automatic startup script
```

---

## Technology Stack

### Frontend
- **React 18** - UI framework
- **Vite** - Build tool
- **Tailwind CSS** - Styling
- **Zustand** - State management
- **Framer Motion** - Animations
- **React Router** - Navigation

### Backend
- **FastAPI** - Web framework
- **SQLAlchemy** - Database ORM
- **LangChain** - RAG framework
- **FAISS** - Vector database
- **Sentence Transformers** - Embeddings
- **Ollama** (optional) - Local LLM
- **SQLite** - Database

---

## Features

### ✓ Implemented
- [x] User authentication (JWT)
- [x] Document upload (PDF, DOCX, TXT)
- [x] Automatic chunking & embedding
- [x] Vector similarity search (FAISS)
- [x] Chat interface with streaming
- [x] RAG (Retrieval-Augmented Generation)
- [x] Session management
- [x] User analytics dashboard
- [x] Feedback collection
- [x] CORS enabled for dev
- [x] Built-in fallback (no LLM required)

### 🔄 LLM Support
- **Ollama** (Local) - Recommended
- **HuggingFace** (Cloud) - Fallback
- **Built-in Extractive Mode** - Always available (no LLM)

---

## Environment Configuration

The `.env` file is pre-configured with safe development defaults:

```env
# App
APP_NAME=ScholARA
DEBUG=true

# Server
BACKEND_PORT=8000
FRONTEND_URL=http://localhost:5173

# LLM (set to "ollama" to try Ollama if installed)
LLM_PROVIDER=ollama
OLLAMA_BASE_URL=http://localhost:11434

# Embedding
EMBEDDING_MODEL=BAAI/bge-base-en-v1.5
```

---

## Troubleshooting

### "Port 8000 already in use"
Change in `.env`:
```env
BACKEND_PORT=8001
```

### "Port 5173 already in use"
Change in `frontend/vite.config.js`:
```js
server: {
  port: 5174,
}
```

### Backend won't start
1. Check Python is installed: `python --version`
2. Verify venv: `venv\Scripts\python --version`
3. Check deps: `venv\Scripts\pip list | grep fastapi`

### Frontend won't load
1. Check Node is installed: `node --version`
2. Check npm: `npm --version`
3. Clear node_modules and reinstall:
   ```cmd
   cd frontend
   rm -r node_modules package-lock.json
   npm install
   ```

### API calls failing (CORS/Connection)
Ensure backend is running first, then frontend will proxy to it.

---

## Development Workflow

### Adding a new API endpoint

1. **Backend** (`backend/api/myroute.py`):
```python
from fastapi import APIRouter
router = APIRouter(prefix="/myroute", tags=["MyRoute"])

@router.get("/")
async def my_endpoint():
    return {"message": "hello"}
```

2. **Main** (`backend/main.py`):
```python
from backend.api import myroute
app.include_router(myroute.router)
```

3. **Frontend** (`frontend/src/lib/api.js`):
```javascript
export const myApi = {
  getData: () => api.get('/myroute/'),
}
```

---

## Performance Tips

- FAISS index is cached in `vector_db/`
- Embeddings are cached after generation
- Use built-in extractive mode for fastest response (no LLM latency)
- Chunk size affects accuracy vs performance (default: 400 tokens)

---

## Production Deployment

Before deploying:

1. Change `DEBUG=false` in `.env`
2. Generate a strong `SECRET_KEY`
3. Update `FRONTEND_URL`
4. Use a production database (not SQLite)
5. Set up a proper LLM backend
6. Enable HTTPS
7. Configure proper CORS origins

---

## Support & Debugging

- **API Docs**: http://localhost:8000/docs (Swagger UI)
- **ReDoc**: http://localhost:8000/redoc
- **Backend Logs**: Check terminal output
- **Frontend Logs**: Browser DevTools (F12)

---

**Happy researching! 🚀**
