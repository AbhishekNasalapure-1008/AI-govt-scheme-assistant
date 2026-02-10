# 🚀 Complete Setup Guide - Government Scheme Chatbot

## ✅ What's Been Updated

The JavaScript now sends **real POST requests** to your backend server at `http://localhost:8000/chat`

### Request Format
```json
{
  "message": "user message text"
}
```

### Response Format
```json
{
  "reply": "bot response text"
}
```

## 📦 Installation

### Step 1: Install Dependencies

```bash
cd c:\Users\hp\Desktop\Govt
pip install -r requirements.txt
```

This installs:
- `flask` - Web framework
- `flask-cors` - Enable cross-origin requests from frontend

## 🎯 Running the Complete System

### Option 1: Two Terminal Windows (Recommended)

**Terminal 1 - Backend Server:**
```bash
cd c:\Users\hp\Desktop\Govt
python backend_server.py
```

You should see:
```
Government Scheme Chatbot - Backend Server
Server starting on http://localhost:8000
```

**Terminal 2 - Frontend:**
```bash
cd c:\Users\hp\Desktop\Govt
python -m http.server 3000
```

Then open: **http://localhost:3000**

### Option 2: Just Open HTML (If Backend is Running)

1. Start backend: `python backend_server.py`
2. Double-click `index.html`
3. Chat interface will connect to backend automatically

## 🧪 Testing the Connection

### Test 1: Health Check

Open browser and visit: http://localhost:8000/health

You should see:
```json
{
  "status": "healthy",
  "message": "Government Scheme Chatbot API is running"
}
```

### Test 2: Send a Test Message

Open the chat interface and type:
```
I am 28 years old
```

The backend should respond with:
```
What is your current occupation or profession?
```

### Test 3: Complete Conversation

Try this sequence:
1. "I am 28 years old"
2. "I am a farmer"
3. "I live in Maharashtra"
4. "My income is 1.5 lakh"

You should get scheme recommendations!

## 🔧 How It Works

```
User types message in browser
        ↓
JavaScript sends POST to http://localhost:8000/chat
        ↓
Flask backend receives request
        ↓
Calls chatbot_flow() from complete_demo.py
        ↓
Extracts info, checks eligibility, generates response
        ↓
Returns JSON with 'reply' field
        ↓
JavaScript displays bot message in chat
```

## 📁 File Structure

```
c:\Users\hp\Desktop\Govt\
├── index.html              # Chat interface
├── style.css               # Styling
├── script.js               # Frontend logic (NOW WITH FETCH API)
├── backend_server.py       # Flask API server (NEW)
├── requirements.txt        # Python dependencies (NEW)
├── complete_demo.py        # Chatbot logic
├── extract_info.py         # Info extraction
├── conversation_assistant.py
├── scheme_explainer.py
└── response_generator.py
```

## 🐛 Troubleshooting

### Error: "Connection refused" or "Failed to fetch"

**Problem:** Backend server is not running

**Solution:**
```bash
python backend_server.py
```

### Error: "No module named 'flask'"

**Problem:** Dependencies not installed

**Solution:**
```bash
pip install -r requirements.txt
```

### Error: "CORS policy" in browser console

**Problem:** CORS not enabled

**Solution:** Already handled! `flask-cors` is installed and configured in `backend_server.py`

### Messages not appearing

**Problem:** Check browser console (F12)

**Solution:** Look for errors and ensure:
- Backend is running on port 8000
- Frontend can access localhost:8000
- No firewall blocking the connection

## 🎨 Features Now Working

✅ **Real backend integration** - No more demo responses  
✅ **Fetch API** - Modern async/await requests  
✅ **Error handling** - User-friendly error messages  
✅ **Empty input validation** - Won't send blank messages  
✅ **Session management** - Maintains conversation state  
✅ **Typing indicator** - Shows while waiting for response  

## 🔐 API Endpoints

### POST /chat
Send chat messages
```bash
curl -X POST http://localhost:8000/chat \
  -H "Content-Type: application/json" \
  -d '{"message": "I am 28 years old"}'
```

### POST /reset
Reset conversation
```bash
curl -X POST http://localhost:8000/reset
```

### GET /health
Check server status
```bash
curl http://localhost:8000/health
```

## 🚀 Next Steps

### For Development
1. Add user authentication
2. Implement session IDs (cookies/tokens)
3. Add database for persistent storage
4. Add logging and analytics
5. Implement rate limiting

### For Production
1. Use production WSGI server (Gunicorn/uWSGI)
2. Set up HTTPS
3. Configure proper CORS origins
4. Add environment variables for config
5. Deploy to cloud (AWS, Azure, Heroku)

## 📝 Quick Commands

```bash
# Install dependencies
pip install -r requirements.txt

# Start backend
python backend_server.py

# Start frontend (separate terminal)
python -m http.server 3000

# Test health check
curl http://localhost:8000/health
```

## ✨ Success Checklist

- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] Backend running on port 8000
- [ ] Frontend opened in browser
- [ ] Can send messages
- [ ] Bot responds with real data
- [ ] Conversation flows naturally
- [ ] Scheme recommendations appear

---

**Status:** 🟢 Ready for testing!  
**Backend:** http://localhost:8000  
**Frontend:** http://localhost:3000 (or open index.html)
