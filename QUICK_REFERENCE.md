# 🚀 Quick Reference - PDF Chat Pro

## ⚡ Quick Start (Copy & Paste)

### Windows - One Command
```bash
# From chatbot directory
setup.bat && start-dev.bat
```

### Mac/Linux - One Command
```bash
# From chatbot directory
bash setup.sh && bash start-dev.sh
```

---

## 📍 Important Directories

| Path | Purpose |
|------|---------|
| `backend/` | FastAPI server code |
| `frontend/` | React UI code |
| `backend/venv/` | Python virtual environment |
| `frontend/node_modules/` | NPM packages |
| `chroma_db/` | Vector database storage |

---

## 🔗 URLs

| Service | URL | Port |
|---------|-----|------|
| Frontend | http://localhost:3000 | 3000 |
| Backend API | http://localhost:8000 | 8000 |
| API Docs | http://localhost:8000/docs | 8000 |

---

## 📦 Dependencies

### Backend (Python)
- FastAPI - Web framework
- Uvicorn - ASGI server
- LangChain - LLM integration
- ChromaDB - Vector database
- pdfplumber - PDF parsing
- Sentence-Transformers - Embeddings
- OpenAI - LLM client

### Frontend (NPM)
- React - UI library
- Vite - Build tool
- Lucide-React - Icons

---

## 🎨 Customization Hotspots

```
App Colors          → frontend/src/App.css (Line 12-22)
Chat Styling        → frontend/src/App.css (Line 400+)
API Endpoints       → backend/main.py (Line 50+)
LLM Model          → backend/main.py (Line 130: model="...")
Text Chunk Size    → backend/main.py (Line 68: chunk_size=1000)
```

---

## 🐛 Quick Fixes

| Issue | Solution |
|-------|----------|
| Port in use | Kill process: `taskkill /PID <id> /F` |
| Module not found | Reinstall: `pip install -r requirements.txt --force-reinstall` |
| npm modules broken | Clear & reinstall: `npm cache clean --force && npm install` |
| Vite not found | Run: `npm install` in frontend directory |

---

## 📝 File Locations

```
.env                 ← Update API key here
backend/main.py      ← Backend code
frontend/src/App.jsx ← Frontend code
README.md            ← Full documentation
SETUP_GUIDE.md       ← This guide
```

---

## 🔑 Environment Variables

```env
OPENROUTER_API_KEY=your_key_here
CHROMA_DB_DIR=./chroma_db
BACKEND_PORT=8000
BACKEND_HOST=0.0.0.0
FRONTEND_PORT=3000
VITE_API_URL=http://localhost:8000
```

---

## 🎯 Common Commands

```bash
# Backend
python main.py                    # Run backend
pip install -r requirements.txt   # Install deps

# Frontend
npm run dev                       # Dev server
npm run build                     # Build for production
npm install                       # Install deps

# Both at once
start-dev.bat                     # Windows
bash start-dev.sh                # Mac/Linux
```

---

## 📊 Project Structure

```
PDF Chat Pro/
├── Backend (Python)           ← FastAPI server
├── Frontend (React)           ← Web UI
├── .env                       ← Secrets
├── README.md                  ← Docs
└── SETUP_GUIDE.md            ← Setup help
```

---

## ✅ Verification Checklist

- [ ] Backend starts: `python main.py` (no errors)
- [ ] Frontend starts: `npm run dev` (opens browser)
- [ ] Both services running on ports 3000 & 8000
- [ ] Can see "PDF Chat Pro" header in browser
- [ ] Upload button is clickable
- [ ] No CORS errors in console

---

## 🚨 Emergency Restart

```bash
# Terminal 1 (Backend)
cd backend
python main.py

# Terminal 2 (Frontend)
cd frontend
npm run dev
```

---

## 💰 Cost Optimization

- **Free Tier Usage**: OpenRouter provides free API calls
- **Batch Process**: Upload multiple PDFs for efficiency
- **Smart Queries**: Specific questions = faster responses
- **Vector DB**: ChromaDB is self-hosted (free)

---

## 📞 Support

1. **Check SETUP_GUIDE.md** first
2. **Check README.md** for details
3. **Look in Troubleshooting** section
4. **Check backend logs** for errors

---

**✨ Everything is ready! Start with: `start-dev.bat` or `bash start-dev.sh`**
