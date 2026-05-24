# 🔧 BACKEND CONNECTION FIX

## Current Status
- ✅ **Frontend**: Working (http://localhost:5173)
- ❌ **Backend**: NOT Running (http://localhost:8000)

## Why Backend Isn't Running
The backend server process is NOT started. You need to start it manually in a separate terminal.

---

## ✅ SOLUTION: Start Backend in Separate Terminal

### **Step 1: Open NEW Command Prompt Window**
Press: `Windows Key + R`
Type: `cmd`
Click OK

### **Step 2: Paste This Command**
```cmd
cd c:\Users\anand\OneDrive\Documents\ScholARA-main && START_BACKEND.bat
```

### **Step 3: Wait for This Message**
```
Starting FastAPI Backend...
Listening on: http://0.0.0.0:8000
```

### **Step 4: KEEP TERMINAL OPEN**
❌ Do NOT close this terminal
✅ Leave it running in the background

### **Step 5: Test Connection**
Open: http://localhost:8000/docs
(You should see API documentation)

### **Step 6: Refresh Frontend**
Go to: http://localhost:5173
It should now work!

---

## 📋 Terminal Setup (How It Should Look)

You should have **TWO terminals open**:

```
TERMINAL 1 (Frontend - Already running?)
└─ cd frontend && npm run dev
   Listening on: http://localhost:5173 ✓

TERMINAL 2 (Backend - MISSING!)
└─ python -m uvicorn backend.main:app --reload
   Listening on: http://0.0.0.0:8000 ✗ NOT STARTED YET
```

---

## 🚀 Quick Command (Just Copy & Paste)

Open new Command Prompt and paste:
```
cd c:\Users\anand\OneDrive\Documents\ScholARA-main && venv\Scripts\activate && python -m uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```

---

## 🧪 Test If Backend Started

Open new Command Prompt:
```cmd
curl http://localhost:8000/health
```

If you see JSON output = Backend is running ✓
If you see error = Backend not started ✗

---

## ⚡ Commands You Need

### Start Backend (Copy & Paste into NEW terminal):
```cmd
cd c:\Users\anand\OneDrive\Documents\ScholARA-main
venv\Scripts\activate
python -m uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```

### Start Frontend (Copy & Paste into ANOTHER terminal):
```cmd
cd c:\Users\anand\OneDrive\Documents\ScholARA-main\frontend
npm run dev
```

---

## ✅ Verify Everything Works

1. Backend terminal shows: `Uvicorn running on http://0.0.0.0:8000`
2. Frontend terminal shows: `Local: http://localhost:5173`
3. Open browser: http://localhost:5173
4. You should see the ScholARA app

---

## 🎯 After Backend Starts

The connection should be automatic because:
- ✅ Vite proxy is configured (dev mode)
- ✅ CORS is enabled (production mode)
- ✅ API client is configured

---

## ❓ Still Not Working?

Run diagnostic:
```cmd
cd c:\Users\anand\OneDrive\Documents\ScholARA-main && diagnose.bat
```

This will tell you exactly what's wrong.

---

**Key Point**: You need TWO running terminals:
1. One for backend (port 8000)
2. One for frontend (port 5173)

Start both, refresh browser, should work! 🚀
