# 🚀 Quick Start Guide - Bot API Control

## ✅ Tumi Ki Pabe?

Ei setup diye tumi:
1. **Website theke** bot control korte parbe
2. **API call** diye `/help` ar `/lw` command run korte parbe
3. **Remote control** - kono website ba app theke bot chalate parbe

---

## 📦 Installation

### Step 1: Install Dependencies
```bash
pip install -r requirements.txt
```

---

## 🎯 Usage

### Method 1: API Server (Recommended)

#### 1. Start API Server
```bash
python bot_api.py
```

Output:
```
🚀 Starting Bot Control API on port 5000
📡 API Endpoints:
   - GET  http://localhost:5000/
   - GET  http://localhost:5000/help
   - POST http://localhost:5000/lvlteamcode
   - POST http://localhost:5000/stop
   - GET  http://localhost:5000/status
```

#### 2. Open Control Panel
Browser e open koro: `bot_control_panel.html`

Tumi dekhbe ekta beautiful control panel jeta diye:
- ✅ Help menu dekha jabe
- ✅ Team code diye bot start kora jabe
- ✅ Bot stop kora jabe
- ✅ Status check kora jabe

---

### Method 2: Direct API Calls

#### Get Help
```bash
curl http://localhost:5000/help
```

#### Start Bot
```bash
curl -X POST http://localhost:5000/lvlteamcode \
  -H "Content-Type: application/json" \
  -d '{"team_code": "123456"}'
```

#### Stop Bot
```bash
curl -X POST http://localhost:5000/stop
```

#### Check Status
```bash
curl http://localhost:5000/status
```

---

## 🌐 Website Integration

### Simple JavaScript Example

```javascript
// Get Help
async function getHelp() {
    const response = await fetch('http://localhost:5000/help');
    const data = await response.json();
    console.log(data);
}

// Start Bot
async function startBot(teamCode) {
    const response = await fetch('http://localhost:5000/lvlteamcode', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({team_code: teamCode})
    });
    const data = await response.json();
    console.log(data);
}

// Stop Bot
async function stopBot() {
    const response = await fetch('http://localhost:5000/stop', {
        method: 'POST'
    });
    const data = await response.json();
    console.log(data);
}

// Usage
getHelp();
startBot('123456');
stopBot();
```

---

## 📱 API Response Examples

### Success Response (Start Bot)
```json
{
  "status": "success",
  "message": "AUTO START BOT ACTIVATED!",
  "details": {
    "team_code": "123456",
    "action": "Join → Start → Wait → Leave → Repeat",
    "start_spam_duration": "18 seconds",
    "wait_time": "20 seconds",
    "loop": "Continuous 24x7"
  }
}
```

### Error Response
```json
{
  "status": "error",
  "message": "Bot already running with team code: 123456",
  "hint": "Use /stop endpoint first"
}
```

---

## 🔧 Troubleshooting

### Problem: API not connecting
**Solution:**
```bash
# Check if API is running
curl http://localhost:5000/

# If not, start it
python bot_api.py
```

### Problem: CORS error in browser
**Solution:** API te already CORS enabled ache. Browser cache clear koro.

### Problem: Bot not responding
**Solution:** 
1. Check API status: `curl http://localhost:5000/status`
2. Restart API: `python bot_api.py`

---

## 🎨 Customization

### Change API Port
```python
# bot_api.py line 165
port = int(os.environ.get('PORT', 5000))  # Change 5000 to your port
```

### Change API URL in HTML
```javascript
// bot_control_panel.html line 213
const API_URL = 'http://localhost:5000';  // Change to your URL
```

---

## 🔐 Production Deployment

### 1. Add Authentication
```python
# Example: API Key authentication
@app.before_request
def check_api_key():
    api_key = request.headers.get('X-API-Key')
    if api_key != 'your_secret_key':
        return jsonify({"error": "Unauthorized"}), 401
```

### 2. Use HTTPS
```bash
# Use gunicorn with SSL
gunicorn --certfile=cert.pem --keyfile=key.pem bot_api:app
```

### 3. Deploy to Cloud
```bash
# Heroku
heroku create your-bot-api
git push heroku main

# Or use Railway, Render, etc.
```

---

## 📚 Full Documentation

Detailed documentation: `API_GUIDE.md`

---

## 🎯 Next Steps

1. ✅ API server run koro
2. ✅ Control panel open koro
3. ✅ Test koro commands
4. ✅ Tomar website e integrate koro

---

## 💡 Tips

- API ar bot (`levelup.py`) alada alada run korte hobe
- Production e authentication use koro
- Rate limiting add koro abuse prevent korar jonno
- WebSocket use koro real-time updates er jonno

---

**Developer:** EVILARMYGAMERS  
**Version:** 1.0  
**Status:** ✅ Ready to Use

**Support:** Join Telegram - https://t.me/+_12rhVJU7yxkOWE1
