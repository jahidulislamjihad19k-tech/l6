from flask import Flask, jsonify, request, send_file
from flask_cors import CORS
import asyncio
import json
import os

app = Flask(__name__)
CORS(app)  # Enable CORS for all routes

# Global variables to store bot state
bot_state = {
    "is_running": False,
    "current_command": None,
    "team_code": None,
    "last_message": None,
    "bot_online": False,
    "bot_uid": None,
    "bot_name": None,
    "login_time": None
}

# Command queue to send commands to the bot
command_queue = []

@app.route('/')
def home():
    """API Home - Basic info"""
    return jsonify({
        "status": "online",
        "message": "EVILARMYGAMERS Bot API",
        "version": "1.0",
        "endpoints": {
            "/help": "GET - Get help menu",
            "/lvlteamcode": "POST - Start level up bot with team code",
            "/stop": "POST - Stop the bot",
            "/status": "GET - Get bot status",
            "/panel": "GET - Open control panel"
        }
    })

@app.route('/panel')
def control_panel():
    """Serve the control panel HTML"""
    try:
        return send_file('bot_control_panel.html')
    except:
        return jsonify({
            "error": "Control panel not found",
            "hint": "Make sure bot_control_panel.html is in the same directory"
        }), 404

@app.route('/example')
def example_panel():
    """Serve the example website HTML"""
    try:
        return send_file('example_website.html')
    except:
        return jsonify({
            "error": "Example website not found",
            "hint": "Make sure example_website.html is in the same directory"
        }), 404

@app.route('/monitor')
def status_monitor():
    """Serve the bot status monitor HTML"""
    try:
        return send_file('bot_status.html')
    except:
        return jsonify({
            "error": "Status monitor not found",
            "hint": "Make sure bot_status.html is in the same directory"
        }), 404

@app.route('/help', methods=['GET'])
def get_help():
    """Get help menu - Returns all available commands"""
    help_menu = {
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
                },
                {
                    "command": "/bundle [code]",
                    "description": "Equip Rare Bundle"
                }
            ]
        },
        "bot_info": {
            "developer": "EVILARMYGAMERS",
            "status": "ONLINE",
            "version": "ENHANCED V2"
        }
    }
    
    # Add command to queue for bot to process
    import time
    command_queue.append({
        "type": "help",
        "timestamp": time.time()
    })
    
    return jsonify(help_menu)

@app.route('/lvlteamcode', methods=['POST'])
def start_level_up():
    """Start level up bot with team code"""
    try:
        data = request.get_json()
        
        if not data or 'team_code' not in data:
            return jsonify({
                "status": "error",
                "message": "Missing team_code in request body",
                "example": {"team_code": "123456"}
            }), 400
        
        team_code = str(data['team_code'])
        
        # Validate team code
        if not team_code.isdigit():
            return jsonify({
                "status": "error",
                "message": "Team code must be numbers only",
                "example": {"team_code": "123456"}
            }), 400
        
        # Check if bot is already running
        if bot_state["is_running"]:
            return jsonify({
                "status": "error",
                "message": f"Bot already running with team code: {bot_state['team_code']}",
                "hint": "Use /stop endpoint first"
            }), 409
        
        # Update bot state
        bot_state["is_running"] = True
        bot_state["current_command"] = "/lw"
        bot_state["team_code"] = team_code
        bot_state["last_message"] = f"Started level up bot with team code: {team_code}"
        
        # Add command to queue
        import time
        command_queue.append({
            "type": "lw",
            "team_code": team_code,
            "timestamp": time.time()
        })
        
        return jsonify({
            "status": "success",
            "message": "AUTO START BOT ACTIVATED!",
            "details": {
                "team_code": team_code,
                "action": "Join → Start → Wait → Leave → Repeat",
                "start_spam_duration": "18 seconds",
                "wait_time": "20 seconds",
                "loop": "Continuous 24x7"
            },
            "hint": "Use /stop endpoint to stop the bot"
        })
        
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500

@app.route('/stop', methods=['POST'])
def stop_bot():
    """Stop the running bot"""
    try:
        if not bot_state["is_running"]:
            return jsonify({
                "status": "error",
                "message": "No bot is currently running"
            }), 400
        
        # Store previous team code for response
        previous_team_code = bot_state["team_code"]
        
        # Update bot state
        bot_state["is_running"] = False
        bot_state["current_command"] = None
        bot_state["team_code"] = None
        bot_state["last_message"] = "Bot stopped"
        
        # Add stop command to queue
        import time
        command_queue.append({
            "type": "stop",
            "timestamp": time.time()
        })
        
        return jsonify({
            "status": "success",
            "message": "AUTO START BOT STOPPED!",
            "details": {
                "previous_team_code": previous_team_code,
                "hint": "Use /lvlteamcode endpoint to start again"
            }
        })
        
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500

@app.route('/status', methods=['GET'])
def get_status():
    """Get current bot status"""
    import time
    
    # Calculate uptime if bot is online
    uptime = None
    if bot_state["bot_online"] and bot_state["login_time"]:
        uptime_seconds = int(time.time() - bot_state["login_time"])
        hours = uptime_seconds // 3600
        minutes = (uptime_seconds % 3600) // 60
        seconds = uptime_seconds % 60
        uptime = f"{hours}h {minutes}m {seconds}s"
    
    return jsonify({
        "status": "success",
        "bot_state": bot_state,
        "pending_commands": len(command_queue),
        "uptime": uptime,
        "timestamp": time.time()
    })

@app.route('/bot/update', methods=['POST'])
def update_bot_status():
    """Update bot status (called by levelup.py)"""
    try:
        data = request.get_json()
        
        if 'bot_online' in data:
            bot_state['bot_online'] = data['bot_online']
        if 'bot_uid' in data:
            bot_state['bot_uid'] = data['bot_uid']
        if 'bot_name' in data:
            bot_state['bot_name'] = data['bot_name']
        if 'login_time' in data:
            bot_state['login_time'] = data['login_time']
            
        return jsonify({
            "status": "success",
            "message": "Bot status updated"
        })
    except Exception as e:
        return jsonify({
            "status": "error",
            "message": str(e)
        }), 500

@app.route('/commands/queue', methods=['GET'])
def get_command_queue():
    """Get pending commands in queue (for bot to consume)"""
    global command_queue
    
    if not command_queue:
        return jsonify({
            "status": "success",
            "commands": [],
            "count": 0
        })
    
    # Return and clear the queue
    commands = command_queue.copy()
    command_queue.clear()
    
    return jsonify({
        "status": "success",
        "commands": commands,
        "count": len(commands)
    })

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 1001))
    print(f"🚀 Starting Bot Control API on port {port}")
    print(f"📡 API Endpoints:")
    print(f"   - GET  http://localhost:{port}/")
    print(f"   - GET  http://localhost:{port}/help")
    print(f"   - POST http://localhost:{port}/lvlteamcode")
    print(f"   - POST http://localhost:{port}/stop")
    print(f"   - GET  http://localhost:{port}/status")
    print(f"   - GET  http://localhost:{port}/commands/queue")
    print(f"")
    print(f"🌐 Web Panels:")
    print(f"   - Control Panel: http://localhost:{port}/panel")
    print(f"   - Simple Example: http://localhost:{port}/example")
    print(f"   - Status Monitor: http://localhost:{port}/monitor")
    print(f"")
    app.run(host='0.0.0.0', port=port, debug=True)
