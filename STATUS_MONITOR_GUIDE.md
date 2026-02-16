# 📊 Bot Status Monitor Guide

## 🎯 Overview

Ekhon tumi **real-time** website e dekhte parbe:
- ✅ Bot online ache naki offline
- ✅ Kon UID login kora ache
- ✅ Bot er name ki
- ✅ Koto time dhore online ache (uptime)
- ✅ Current command ki running ache

---

## 🚀 How to Use

### Step 1: Start API Server
```bash
python bot_api.py
```

### Step 2: Start Bot
```bash
python levelup.py
```

Bot login hole automatically API te status update hobe!

### Step 3: Open Status Monitor
Browser e open koro:
```
http://localhost:5000/monitor
```

---

## 📱 What You'll See

### When Bot is Online ✅
```
🟢 Bot Online
🆔 Bot UID: 4509659995
👤 Bot Name: Your Account Name
⚡ Current Command: /lw
🎯 Team Code: 123456
⏱️ Uptime: 2h 15m 30s
```

### When Bot is Offline ❌
```
🔴 Bot Offline
🆔 Bot UID: Not logged in
👤 Bot Name: Not logged in
⚡ Current Command: None
🎯 Team Code: None
⏱️ Uptime: Not running
```

---

## 🔄 Auto-Refresh

Status page automatically refresh hoy every 3 seconds!

**Toggle Auto-Refresh:**
- ✅ Checked = Auto-refresh ON (default)
- ❌ Unchecked = Manual refresh only

**Manual Refresh:**
Click "🔄 Refresh Now" button

---

## 🌐 All Web Panels

| Panel | URL | Purpose |
|-------|-----|---------|
| Control Panel | http://localhost:5000/panel | Control bot commands |
| Simple Example | http://localhost:5000/example | Simple control interface |
| Status Monitor | http://localhost:5000/monitor | Real-time bot status |

---

## 📊 Status Information

### Bot Online Status
- **🟢 Online** - Bot successfully logged in to Free Fire
- **🔴 Offline** - Bot not running or not logged in

### Bot UID
- Shows the UID from `credentials.txt`
- Updates when bot logs in
- Shows "Not logged in" when offline

### Bot Name
- Shows account name from Free Fire
- Updates automatically on login
- Shows "Not logged in" when offline

### Current Command
- Shows active command (e.g., /lw, /stop)
- Shows "None" when no command running

### Team Code
- Shows team code if bot is running with /lw
- Shows "None" when not active

### Uptime
- Shows how long bot has been online
- Format: Hours, Minutes, Seconds
- Resets when bot restarts

---

## 🔧 How It Works

```
┌─────────────────┐
│  levelup.py     │
│  (Bot)          │
└────────┬────────┘
         │
         │ On Login: Send status
         ▼
┌─────────────────┐
│  bot_api.py     │
│  (API Server)   │
└────────┬────────┘
         │
         │ Provides status
         ▼
┌─────────────────┐
│  bot_status.html│
│  (Web Page)     │
└─────────────────┘
```

### Flow:
1. Bot logs in to Free Fire
2. Bot sends status to API: `POST /bot/update`
3. API stores bot status
4. Web page requests status: `GET /status`
5. API returns current status
6. Web page displays status
7. Auto-refresh every 3 seconds

---

## 🎨 Features

✅ Real-time status updates  
✅ Auto-refresh every 3 seconds  
✅ Beautiful gradient UI  
✅ Animated status indicator  
✅ Uptime calculator  
✅ Manual refresh button  
✅ Responsive design  
✅ Error handling  

---

## 🐛 Troubleshooting

### Problem: Status shows "API Offline"
**Solution:**
```bash
# Make sure API is running
python bot_api.py
```

### Problem: Bot shows "Offline" but bot is running
**Solution:**
```bash
# Restart bot to update status
# Stop bot (Ctrl+C)
python levelup.py
```

### Problem: Status not updating
**Solution:**
- Check auto-refresh is enabled (checkbox)
- Click "Refresh Now" button
- Check browser console for errors

### Problem: UID/Name shows "Not logged in"
**Solution:**
- Make sure bot successfully logged in
- Check credentials.txt is correct
- Restart bot

---

## 📝 API Endpoint

### Update Bot Status (Internal)
```bash
POST http://localhost:5000/bot/update
Content-Type: application/json

{
  "bot_online": true,
  "bot_uid": "4509659995",
  "bot_name": "Account Name",
  "login_time": 1234567890
}
```

### Get Bot Status
```bash
GET http://localhost:5000/status

Response:
{
  "status": "success",
  "bot_state": {
    "bot_online": true,
    "bot_uid": "4509659995",
    "bot_name": "Account Name",
    "is_running": true,
    "current_command": "/lw",
    "team_code": "123456"
  },
  "uptime": "2h 15m 30s",
  "pending_commands": 0
}
```

---

## 🎯 Use Cases

### 1. Monitor Bot Health
Check if bot is online and working properly

### 2. Check Current Activity
See what command is currently running

### 3. Verify Login
Confirm correct account is logged in

### 4. Track Uptime
See how long bot has been running

### 5. Remote Monitoring
Check bot status from any device on network

---

## 🌍 Remote Access

### Local Network
```
http://YOUR_IP:5000/monitor
```

Find your IP:
```bash
# Windows
ipconfig

# Linux/Mac
ifconfig
```

### Internet (Advanced)
Use ngrok or similar service:
```bash
ngrok http 5000
```

Then access:
```
https://your-ngrok-url.ngrok.io/monitor
```

---

## 💡 Tips

1. **Keep API Running** - API must be running for status to work
2. **Auto-Refresh** - Leave it enabled for real-time updates
3. **Multiple Tabs** - Open multiple tabs to monitor from different views
4. **Mobile Friendly** - Works on mobile browsers too
5. **Bookmark It** - Save the URL for quick access

---

## 🎨 Customization

### Change Refresh Interval
Edit `bot_status.html` line 330:
```javascript
autoRefreshInterval = setInterval(fetchStatus, 3000);  // 3000ms = 3 seconds
```

### Change Colors
Edit CSS in `bot_status.html`:
```css
background: linear-gradient(135deg, #1e3c72 0%, #2a5298 100%);
```

---

## ✅ Quick Checklist

- [ ] API server running (`python bot_api.py`)
- [ ] Bot running (`python levelup.py`)
- [ ] Status monitor open (`http://localhost:5000/monitor`)
- [ ] Auto-refresh enabled
- [ ] Bot shows online status
- [ ] UID and name displayed correctly

---

**Status:** ✅ Ready to Use  
**Version:** 1.0  
**Auto-Refresh:** Every 3 seconds
