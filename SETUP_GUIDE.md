# 🚀 PDF Chat Pro - Complete Setup Guide

## ✅ What's Already Created

Your project has been fully converted from Streamlit to a professional React + FastAPI application with:

### ✨ Backend (FastAPI)
- ✅ RESTful API with 4 endpoints
- ✅ PDF upload & processing
- ✅ ChromaDB vector storage
- ✅ OpenRouter LLM integration
- ✅ CORS enabled for frontend

### 🎨 Frontend (React + Vite)
- ✅ Professional gradient UI
- ✅ Real-time chat interface
- ✅ Drag-drop PDF upload
- ✅ Responsive mobile design
- ✅ Beautiful animations & icons

### 📁 Project Structure
```
chatbot/
├── backend/                    # FastAPI server
│   ├── main.py                # API endpoints
│   ├── requirements.txt        # Python packages
│   └── venv/                  # Virtual environment (setup required)
├── frontend/                   # React app
│   ├── src/
│   │   ├── App.jsx            # Main component
│   │   ├── App.css            # Professional styling
│   │   ├── main.jsx           # Entry point
│   │   └── index.css          # Base styles
│   ├── package.json           # NPM packages
│   ├── vite.config.js         # Vite config
│   └── index.html             # HTML template
├── .env                       # API keys & config
├── requirements.txt           # Python dependencies
├── setup.bat/setup.sh         # Auto setup scripts
├── start-dev.bat/start-dev.sh # Quick start scripts
└── README.md                  # Full documentation
```

---

## 🎯 Step-by-Step Setup (Windows)

### Step 1: Open Terminal
Press `Win + R`, type `cmd`, press Enter

### Step 2: Navigate to Your Project
```bash
cd c:\Users\krishna jaiswal\Pictures\chatbot
```

### Step 3: Run Automatic Setup
```bash
setup.bat
```

This will:
- ✅ Create Python virtual environment
- ✅ Install all backend dependencies
- ✅ Install all frontend dependencies

**Estimated time: 3-5 minutes**

### Step 4: Start Development Servers
```bash
start-dev.bat
```

This will open 2 new terminal windows:
- **Terminal 1**: Backend (FastAPI) - http://localhost:8000
- **Terminal 2**: Frontend (React) - http://localhost:3000

The browser should automatically open the frontend!

---

## 🎯 Step-by-Step Setup (Mac/Linux)

### Step 1: Open Terminal

### Step 2: Navigate to Your Project
```bash
cd ~/Pictures/chatbot
```

### Step 3: Run Automatic Setup
```bash
bash setup.sh
```

### Step 4: Start Development Servers
```bash
bash start-dev.sh
```

---

## 🔧 Manual Setup (If Auto Setup Fails)

### Backend Setup
```bash
cd backend

# Create virtual environment
python -m venv venv

# Activate it
venv\Scripts\activate          # Windows
source venv/bin/activate       # Mac/Linux

# Install packages
pip install -r requirements.txt

# Run backend
python main.py
```

### Frontend Setup (New Terminal)
```bash
cd frontend

# Install packages
npm install

# Start dev server
npm run dev
```

---

## 📝 Configuration

Edit `.env` file to customize:

```env
# Your OpenRouter API Key (from openrouter.ai)
OPENROUTER_API_KEY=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

# Where to store vector database
CHROMA_DB_DIR=./chroma_db

# Server settings
BACKEND_PORT=8000
FRONTEND_PORT=3000
VITE_API_URL=http://localhost:8000
```

---

## 🚀 Using the Application

### Upload a PDF
1. Click the upload area
2. Select a PDF file from your computer
3. Click "Upload & Embed"
4. Wait for processing (shows progress)

### Ask Questions
1. Type your question in the chat input
2. Press Enter or click Send
3. AI provides answer with source documents

### View Sources
- Click "View Sources" to see relevant PDF excerpts
- Understand where the AI found the answer

---

## 🆘 Troubleshooting

### Port Already in Use
```bash
# Windows
netstat -ano | findstr :8000
taskkill /PID <number> /F

# Mac/Linux
lsof -i :8000
kill -9 <PID>
```

### Module Not Found Error
```bash
cd backend
venv\Scripts\activate  # or source venv/bin/activate
pip install -r requirements.txt --force-reinstall
```

### npm install fails
```bash
cd frontend
npm cache clean --force
npm install
```

### API Not Responding
- Make sure backend is running: `python main.py`
- Check if port 8000 is free
- Verify `.env` has correct API key

### PDF Upload Fails
- Ensure PDF is not corrupted
- Try a different PDF file
- Check file is less than 25MB

---

## 📚 API Endpoints

Your backend exposes these endpoints:

```
GET  /health              - Check if server is running
POST /upload              - Upload and embed PDF
POST /query               - Ask questions about PDFs
GET  /status              - Check if PDFs are embedded
```

Example query:
```javascript
fetch('http://localhost:8000/query', {
  method: 'POST',
  headers: { 'Content-Type': 'application/json' },
  body: JSON.stringify({ query: 'What is this document about?' })
})
```

---

## 🎨 UI Features

✅ **Professional Design**
- Gradient animated background
- Glass morphism cards
- Smooth animations
- Icon-based navigation

✅ **Responsive Layout**
- Works on desktop (1024px - 1440px+)
- Tablet view (768px - 1024px)
- Mobile view (< 768px)

✅ **User Experience**
- Real-time chat updates
- Loading states with animations
- Error messages with alerts
- Success confirmations

✅ **Accessibility**
- Keyboard navigation
- Color contrast compliant
- Readable font sizes
- Touch-friendly buttons

---

## 🔒 Security Notes

1. **API Key**: Never share your OpenRouter API key
2. **Environment Variables**: `.env` is in `.gitignore` for safety
3. **CORS**: Backend accepts frontend requests only
4. **File Validation**: PDFs are validated before processing

---

## 📊 Development Tools

- **Vite**: Lightning-fast frontend dev server (3000ms rebuild)
- **FastAPI**: Modern fast backend framework
- **React 18**: Latest React features
- **Hot Module Replacement (HMR)**: Changes reflect instantly

---

## 🛑 Stopping Servers

- **Backend**: Close the terminal or press `Ctrl + C`
- **Frontend**: Close the terminal or press `Ctrl + C`

---

## ✅ Checklist Before Using

- [ ] `.env` has correct OpenRouter API key
- [ ] Backend running on port 8000
- [ ] Frontend running on port 3000
- [ ] Browser shows "PDF Chat Pro" homepage
- [ ] Can drag files to upload area
- [ ] Backend responds to uploads

---

## 🎯 Next Steps

1. **Upload a PDF** - Test the full workflow
2. **Ask Questions** - See AI responses
3. **Explore Features** - Try different document types
4. **Customize** - Modify styling in `/frontend/src/App.css`

---

## 📱 Features You Can Customize

Edit these files to customize:

- **Colors**: `frontend/src/App.css` (--primary-color, --accent-color, etc.)
- **API**: `backend/main.py` (model selection, chunk size)
- **UI Text**: `frontend/src/App.jsx` (prompts, labels)
- **Styling**: `frontend/src/App.css` (fonts, sizes, animations)

---

## 🎓 Learning Resources

- **React Docs**: https://react.dev
- **FastAPI Docs**: https://fastapi.tiangolo.com
- **ChromaDB Docs**: https://docs.trychroma.com
- **OpenRouter API**: https://openrouter.ai/docs

---

## 💡 Pro Tips

1. Use multiple PDFs to build comprehensive knowledge base
2. Ask follow-up questions for deeper insights
3. Check sources to verify AI answers
4. Upload PDFs with clear text (not scanned images)
5. Adjust chunk size for better or faster processing

---

## 🎉 You're All Set!

Your professional PDF Chat Pro application is ready to use!

**Quick Start Command:**
```bash
start-dev.bat
```

Then open http://localhost:3000 in your browser.

---

**Questions? Check README.md for detailed documentation!**
