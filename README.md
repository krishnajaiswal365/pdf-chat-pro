# 📄 PDF Chat Pro - AI-Powered Document Analysis

A professional, full-stack application that converts your PDFs into intelligent search and chat companions. Built with React + FastAPI + ChromaDB + OpenRouter AI.

## 🎯 Features

- **📤 Smart PDF Upload**: Drag-and-drop interface for easy PDF uploads
- **🧠 AI-Powered Chat**: Ask questions about your documents using GPT-3.5-turbo
- **🔍 Semantic Search**: Find relevant information using advanced embeddings
- **💾 Vector Storage**: Efficient document storage and retrieval with ChromaDB
- **🎨 Professional UI**: Beautiful, responsive interface built with React
- **⚡ Real-time Processing**: Fast file processing and query responses
- **📱 Mobile Friendly**: Works seamlessly on desktop and mobile devices

## 🏗️ Architecture

```
PDF Chat Pro
├── Backend (FastAPI)
│   ├── PDF Processing (pdfplumber)
│   ├── Text Embeddings (Sentence-Transformers)
│   ├── Vector Database (ChromaDB)
│   └── LLM Integration (OpenRouter)
└── Frontend (React + Vite)
    ├── Professional UI (Custom CSS)
    ├── Real-time Chat
    └── File Upload Management
```

## 🚀 Quick Start

### Prerequisites

- Python 3.8+
- Node.js 16+
- npm or yarn

### 1️⃣ Clone & Setup

```bash
# Navigate to project directory
cd chatbot

# Run setup script (Windows)
setup.bat

# Or for Linux/Mac
bash setup.sh
```

### 2️⃣ Install Backend Dependencies

```bash
cd backend
python -m venv venv

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate

pip install -r requirements.txt
```

### 3️⃣ Install Frontend Dependencies

```bash
cd frontend
npm install
```

### 4️⃣ Setup Environment Variables

Update `.env` file in the root directory:

```env
OPENROUTER_API_KEY=your_api_key_here
CHROMA_DB_DIR=./chroma_db
BACKEND_PORT=8000
FRONTEND_PORT=3000
VITE_API_URL=http://localhost:8000
```

## 🎮 Running the Application

### Option 1: Run Separately (Development)

**Terminal 1 - Backend:**
```bash
cd backend
source venv/bin/activate  # or venv\Scripts\activate on Windows
python main.py
```

**Terminal 2 - Frontend:**
```bash
cd frontend
npm run dev
```

### Option 2: Run with Concurrently (Recommended)

```bash
npm run dev:all
```

## 📚 API Documentation

The backend provides these endpoints:

### Health Check
```
GET /health
```

### Upload PDF
```
POST /upload
Content-Type: multipart/form-data

Response:
{
  "status": "success",
  "chunks_count": 45,
  "message": "Successfully stored 45 chunks in ChromaDB"
}
```

### Query Documents
```
POST /query
Content-Type: application/json

Request:
{
  "query": "What is the main topic?"
}

Response:
{
  "answer": "The main topic is...",
  "sources": [
    {
      "content": "...",
      "metadata": {}
    }
  ]
}
```

### Check Status
```
GET /status

Response:
{
  "has_embedded_pdfs": true
}
```

## 🛠️ Development

### Project Structure

```
chatbot/
├── backend/
│   ├── main.py           # FastAPI server
│   ├── requirements.txt   # Python dependencies
│   ├── venv/             # Virtual environment
│   └── chroma_db/        # Vector database storage
├── frontend/
│   ├── src/
│   │   ├── App.jsx       # Main React component
│   │   ├── App.css       # Professional styling
│   │   ├── main.jsx      # Entry point
│   │   └── index.css     # Base styles
│   ├── package.json      # NPM dependencies
│   ├── vite.config.js    # Vite configuration
│   └── index.html        # HTML template
├── .env                  # Environment variables
├── requirements.txt      # Root Python dependencies
├── .gitignore           # Git ignore rules
└── README.md            # This file
```

### Key Technologies

- **Frontend**: React 18, Vite, Lucide Icons
- **Backend**: FastAPI, Uvicorn, Pydantic
- **Database**: ChromaDB (Vector Store)
- **ML/AI**: Sentence-Transformers, OpenRouter API
- **Document Processing**: pdfplumber, LangChain

## 🔐 Security Best Practices

1. **Never commit `.env` file** - It contains sensitive API keys
2. **Use environment variables** - All secrets should be in `.env`
3. **CORS Enabled** - API accepts requests from frontend
4. **Input Validation** - File type checking and size limits

## 🐛 Troubleshooting

### Issue: Port already in use

```bash
# Check what's using the port (Windows)
netstat -ano | findstr :8000

# Kill process (Windows)
taskkill /PID <PID> /F

# Mac/Linux
lsof -i :8000
kill -9 <PID>
```

### Issue: Module not found errors

```bash
# Reinstall dependencies
cd backend
pip install -r requirements.txt --force-reinstall

cd ../frontend
npm install --force
```

### Issue: CORS errors

Ensure backend is running on `http://localhost:8000` and frontend environmental URLs are correct.

### Issue: PDF extraction fails

- Ensure PDF is not corrupted
- Try a different PDF file
- Check file permissions

## 📈 Performance Tips

1. **Chunk Size**: Adjust `chunk_size` in `backend/main.py` based on your use case
2. **Vector DB**: ChromaDB is optimized for <= 100k documents
3. **Model**: `all-MiniLM-L6-v2` is lightweight but accurate
4. **API Rate Limits**: Check OpenRouter API rate limits

## 🚀 Deployment

### Deploy Backend (Heroku/Railway/Render)

```bash
# Create Procfile
echo "web: uvicorn main:app --host 0.0.0.0 --port $PORT" > backend/Procfile

# Deploy to your chosen platform
```

### Deploy Frontend (Vercel/Netlify)

```bash
cd frontend
npm run build

# Deploy the dist/ folder to Vercel/Netlify
```

## 📝 Environment Variables Reference

| Variable | Description | Example |
|----------|-------------|---------|
| `OPENROUTER_API_KEY` | OpenRouter API key for LLM | `sk-or-v1-...` |
| `CHROMA_DB_DIR` | Vector database directory | `./chroma_db` |
| `BACKEND_HOST` | Backend server host | `0.0.0.0` |
| `BACKEND_PORT` | Backend server port | `8000` |
| `FRONTEND_PORT` | Frontend dev server port | `3000` |
| `VITE_API_URL` | Frontend API endpoint | `http://localhost:8000` |

## 🤝 Contributing

Contributions are welcome! Please feel free to submit issues or pull requests.

## 📄 License

This project is open source and available under the MIT License.

## 💡 Future Enhancements

- [ ] Multi-document comparison
- [ ] Custom LLM model selection
- [ ] Real-time collaboration
- [ ] Document annotation
- [ ] Export chat history
- [ ] Advanced analytics
- [ ] User authentication
- [ ] Persistent storage (PostgreSQL)

## 📞 Support

For issues or questions:
1. Check the Troubleshooting section
2. Review existing issues on GitHub
3. Create a new issue with detailed description

---

**Made with ❤️ using React, FastAPI, and AI**
