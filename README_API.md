# 🤖 EVILARMYGAMERS Bot - API Control System

## 🎯 Overview

Ei project e tumi **website ba external application theke** bot er commands control korte parbe. Duita main command:
1. `/help` - All commands dekha
2. `/lw [teamcode]` - Level up bot start kora

---

## 📁 Project Structure

```
├── bot_api.py                 # Main API server
├── bot_control_panel.html     # Web control panel (UI)
├── test_api.py               # API test script
├── API_GUIDE.md              # Detailed API documentation
├── QUICK_START.md            # Quick start guide
├── levelup.py                # Original bot (unchanged)
└── requirements.txt          # Dependencies
```

---

## 🚀 Quick Start

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Start API Server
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

### 3. Open Control Panel
Browser e open koro: **bot_control_panel.html**

### 4. Test API (Optional)
```bash
python test_api.py
```

---

## 🌐 API Endpoints

### 1. Get Help
```bash
GET http://localhost:5000/help
```

### 2. Start Level Up Bot
```bash
POST http://localhost:5000/lvlteamcode
Content-Type: application/json

{
  "team_code": "123456"
}
```

### 3. Stop Bot
```bash
POST http://localhost:5000/stop
```

### 4. Check Status
```bash
GET http://localhost:5000/status
```

---

## 💻 Usage Examples

### cURL
```bash
# Get help
curl http://localhost:5000/help

# Start bot
curl -X POST http://localhost:5000/lvlteamcode \
  -H "Content-Type: application/json" \
  -d '{"team_code": "123456"}'

# Stop bot
curl -X POST http://localhost:5000/stop

# Check status
curl http://localhost:5000/status
```

### JavaScript (Fetch API)
```javascript
// Start bot
async function startBot(teamCode) {
    const response = await fetch('http://localhost:5000/lvlteamcode', {
        method: 'POST',
        headers: {'Content-Type': 'application/json'},
        body: JSON.stringify({team_code: teamCode})
    });
    const data = await response.json();
    console.log(data);
}

startBot('123456');
```

### Python (Requests)
```python
import requests

# Start bot
response = requests.post(
    'http://localhost:5000/lvlteamcode',
    json={'team_code': '123456'}
)
print(response.json())
```

---

## 🎨 Web Control Panel Features

- ✅ Beautiful responsive UI
- ✅ Real-time API status check
- ✅ Get help menu
- ✅ Start/stop bot with team code
- ✅ Check bot status
- ✅ Error handling with colored responses
- ✅ Loading indicators

---

## 📱 Response Examples

### Success Response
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

## 🔧 Configuration

### Change API Port
Edit `bot_api.py`:
```python
port = int(os.environ.get('PORT', 5000))  # Change 5000
```

### Change API URL in HTML
Edit `bot_control_panel.html`:
```javascript
const API_URL = 'http://localhost:5000';  // Change URL
```

---

## 🧪 Testing

Run automated tests:
```bash
python test_api.py
```

Tests include:
- ✅ API connectivity
- ✅ Help endpoint
- ✅ Start bot with valid team code
- ✅ Stop bot
- ✅ Status check
- ✅ Invalid team code validation
- ✅ Missing team code validation

---

## 🔐 Security (Production)

### 1. Add Authentication
```python
@app.before_request
def check_api_key():
    api_key = request.headers.get('X-API-Key')
    if api_key != 'your_secret_key':
        return jsonify({"error": "Unauthorized"}), 401
```

### 2. Rate Limiting
```python
from flask_limiter import Limiter

limiter = Limiter(app, key_func=lambda: request.remote_addr)

@app.route('/lvlteamcode', methods=['POST'])
@limiter.limit("5 per minute")
def start_level_up():
    # ...
```

### 3. HTTPS
```bash
# Use gunicorn with SSL
gunicorn --certfile=cert.pem --keyfile=key.pem bot_api:app
```

---

## 🌍 Deployment

### Heroku
```bash
heroku create your-bot-api
git push heroku main
```

### Railway
1. Connect GitHub repo
2. Deploy automatically

### Render
1. Connect GitHub repo
2. Set start command: `python bot_api.py`

---

## 📚 Documentation

- **API_GUIDE.md** - Detailed API documentation
- **QUICK_START.md** - Quick start guide
- **Readme.txt** - Original bot documentation

---

## 🎯 Features

✅ RESTful API for bot control  
✅ Web-based control panel  
✅ Real-time status monitoring  
✅ Command validation  
✅ Error handling  
✅ CORS enabled  
✅ Automated testing  
✅ Production-ready structure  

---

## 🐛 Troubleshooting

### API not connecting
```bash
# Check if running
curl http://localhost:5000/

# Restart API
python bot_api.py
```

### CORS errors
- API already has CORS enabled
- Clear browser cache
- Check API URL in HTML

### Bot not responding
```bash
# Check status
curl http://localhost:5000/status

# Restart API
python bot_api.py
```

---

## 📞 Support

- **Telegram:** https://t.me/+_12rhVJU7yxkOWE1
- **Developer:** EVILARMYGAMERS
- **Version:** ENHANCED V2

---

## ⚠️ Important Notes

1. API server ar original bot (`levelup.py`) alada alada run korte hobe
2. Production e authentication use koro
3. Rate limiting add koro abuse prevent korar jonno
4. HTTPS use koro production e

---

## 🎉 Credits

- **Original Bot:** HEXOZENTA
- **API System:** EVILARMYGAMERS
- **Version:** ENHANCED V2

---

## 📝 License

Use at your own risk. Educational purposes only.

---

**Status:** ✅ Ready to Use  
**Last Updated:** 2024
