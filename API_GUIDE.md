# 🤖 EVILARMYGAMERS Bot API Guide

## 📋 Overview
Ei API diye tumi website ba external application theke bot er `/help` ar `/lw` (level up) command control korte parbe.

## 🚀 Setup

### 1. Install Dependencies
```bash
pip install -r requirements.txt
```

### 2. Start the API Server
```bash
python bot_api.py
```

API server run hobe: `http://localhost:5000`

## 📡 API Endpoints

### 1. **Home** - API Info
```
GET http://localhost:5000/
```

**Response:**
```json
{
  "status": "online",
  "message": "EVILARMYGAMERS Bot API",
  "version": "1.0",
  "endpoints": { ... }
}
```

---

### 2. **Help Command** - Get All Commands
```
GET http://localhost:5000/help
```

**Response:**
```json
{
  "status": "success",
  "commands": {
    "advanced": [
      {
        "command": "/lw [team code]",
        "description": "Start Level up bot",
        "example": "/lw 123456"
      },
      {
        "command": "/stop",
        "description": "Stop level up bot"
      }
    ]
  },
  "bot_info": {
    "developer": "EVILARMYGAMERS",
    "status": "ONLINE",
    "version": "ENHANCED V2"
  }
}
```

---

### 3. **Start Level Up Bot** - `/lw` Command
```
POST http://localhost:5000/lvlteamcode
Content-Type: application/json

{
  "team_code": "123456"
}
```

**Response (Success):**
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
  },
  "hint": "Use /stop endpoint to stop the bot"
}
```

**Response (Error - Already Running):**
```json
{
  "status": "error",
  "message": "Bot already running with team code: 123456",
  "hint": "Use /stop endpoint first"
}
```

---

### 4. **Stop Bot**
```
POST http://localhost:5000/stop
```

**Response:**
```json
{
  "status": "success",
  "message": "AUTO START BOT STOPPED!",
  "details": {
    "previous_team_code": "123456",
    "hint": "Use /lvlteamcode endpoint to start again"
  }
}
```

---

### 5. **Get Bot Status**
```
GET http://localhost:5000/status
```

**Response:**
```json
{
  "status": "success",
  "bot_state": {
    "is_running": true,
    "current_command": "/lw",
    "team_code": "123456",
    "last_message": "Started level up bot with team code: 123456"
  },
  "pending_commands": 0
}
```

---

### 6. **Get Command Queue** (Internal Use)
```
GET http://localhost:5000/commands/queue
```

Bot internally ei endpoint use korbe pending commands check korar jonno.

---

## 🌐 Website Integration Example

### HTML + JavaScript Example

```html
<!DOCTYPE html>
<html>
<head>
    <title>Bot Control Panel</title>
</head>
<body>
    <h1>EVILARMYGAMERS Bot Control</h1>
    
    <!-- Help Button -->
    <button onclick="getHelp()">Get Help</button>
    
    <!-- Start Bot -->
    <input type="text" id="teamCode" placeholder="Enter Team Code">
    <button onclick="startBot()">Start Bot</button>
    
    <!-- Stop Bot -->
    <button onclick="stopBot()">Stop Bot</button>
    
    <!-- Status -->
    <button onclick="getStatus()">Check Status</button>
    
    <div id="response"></div>

    <script>
        const API_URL = 'http://localhost:5000';
        
        async function getHelp() {
            const response = await fetch(`${API_URL}/help`);
            const data = await response.json();
            document.getElementById('response').innerHTML = 
                '<pre>' + JSON.stringify(data, null, 2) + '</pre>';
        }
        
        async function startBot() {
            const teamCode = document.getElementById('teamCode').value;
            const response = await fetch(`${API_URL}/lvlteamcode`, {
                method: 'POST',
                headers: {'Content-Type': 'application/json'},
                body: JSON.stringify({team_code: teamCode})
            });
            const data = await response.json();
            document.getElementById('response').innerHTML = 
                '<pre>' + JSON.stringify(data, null, 2) + '</pre>';
        }
        
        async function stopBot() {
            const response = await fetch(`${API_URL}/stop`, {
                method: 'POST'
            });
            const data = await response.json();
            document.getElementById('response').innerHTML = 
                '<pre>' + JSON.stringify(data, null, 2) + '</pre>';
        }
        
        async function getStatus() {
            const response = await fetch(`${API_URL}/status`);
            const data = await response.json();
            document.getElementById('response').innerHTML = 
                '<pre>' + JSON.stringify(data, null, 2) + '</pre>';
        }
    </script>
</body>
</html>
```

---

## 🔧 cURL Examples

### Get Help
```bash
curl http://localhost:5000/help
```

### Start Bot
```bash
curl -X POST http://localhost:5000/lvlteamcode \
  -H "Content-Type: application/json" \
  -d '{"team_code": "123456"}'
```

### Stop Bot
```bash
curl -X POST http://localhost:5000/stop
```

### Check Status
```bash
curl http://localhost:5000/status
```

---

## 🔐 Security Notes

1. **Production Use:** API te authentication add koro (JWT, API keys)
2. **CORS:** Production e specific domains allow koro
3. **Rate Limiting:** Abuse prevent korar jonno rate limiting add koro
4. **HTTPS:** Production e HTTPS use koro

---

## 📝 Notes

- API server ar bot (`levelup.py`) alada alada run korte hobe
- Bot er command queue check korar jonno `/commands/queue` endpoint use korte hobe
- Real-time integration er jonno WebSocket consider koro

---

## 🎯 Next Steps

1. Bot code e API integration add koro
2. Command queue polling implement koro
3. WebSocket support add koro (optional)
4. Authentication system implement koro

---

**Developer:** EVILARMYGAMERS  
**Version:** 1.0  
**Status:** ✅ Ready to Use
