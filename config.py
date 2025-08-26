#!/usr/bin/env python3
"""
NetChat Configuration and Utilities
Configuration settings and utility functions for NetChat application
"""

# Default server configuration
DEFAULT_HOST = 'localhost'
DEFAULT_PORT = 12345
MAX_CLIENTS = 10
BUFFER_SIZE = 1024

# Message formatting
class MessageTypes:
    JOIN = "JOIN"
    LEAVE = "LEAVE"
    MESSAGE = "MESSAGE"
    NICK_REQUEST = "NICK"
    SYSTEM = "SYSTEM"

# Color codes for terminal output (ANSI)
class Colors:
    RED = '\033[91m'
    GREEN = '\033[92m'
    YELLOW = '\033[93m'
    BLUE = '\033[94m'
    PURPLE = '\033[95m'
    CYAN = '\033[96m'
    WHITE = '\033[97m'
    BOLD = '\033[1m'
    END = '\033[0m'

def format_message(message_type, content, nickname=None, timestamp=None):
    """Format messages with consistent styling"""
    from datetime import datetime
    
    if timestamp is None:
        timestamp = datetime.now().strftime("%H:%M:%S")
    
    if message_type == MessageTypes.JOIN:
        return f"🎉 {content}"
    elif message_type == MessageTypes.LEAVE:
        return f"👋 {content}"
    elif message_type == MessageTypes.MESSAGE:
        return f"[{timestamp}] {nickname}: {content}"
    elif message_type == MessageTypes.SYSTEM:
        return f"⚙️  {content}"
    else:
        return content

def validate_nickname(nickname):
    """Validate nickname format and length"""
    if not nickname or not nickname.strip():
        return False, "Nickname cannot be empty"
    
    nickname = nickname.strip()
    if len(nickname) > 20:
        return False, "Nickname must be 20 characters or less"
    
    if len(nickname) < 2:
        return False, "Nickname must be at least 2 characters"
    
    # Check for invalid characters
    invalid_chars = ['@', '#', '!', '$', '%', '^', '&', '*']
    if any(char in nickname for char in invalid_chars):
        return False, "Nickname contains invalid characters"
    
    return True, "Valid nickname"

def validate_port(port):
    """Validate port number"""
    try:
        port_num = int(port)
        if port_num < 1024 or port_num > 65535:
            return False, "Port must be between 1024 and 65535"
        return True, "Valid port"
    except ValueError:
        return False, "Port must be a number"

def get_local_ip():
    """Get local IP address"""
    import socket
    try:
        # Connect to a dummy address to get local IP
        s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        s.connect(("8.8.8.8", 80))
        local_ip = s.getsockname()[0]
        s.close()
        return local_ip
    except Exception:
        return "127.0.0.1"

def print_banner():
    """Print NetChat banner"""
    banner = f"""
{Colors.CYAN}{Colors.BOLD}
╔═══════════════════════════════════════════════════════════╗
║                       NetChat v1.0                       ║
║              Multi-Client Chat Application                ║
║                  Computer Networks Project                ║
╚═══════════════════════════════════════════════════════════╝
{Colors.END}"""
    print(banner)

# Server statistics class
class ServerStats:
    def __init__(self):
        self.total_connections = 0
        self.active_connections = 0
        self.messages_sent = 0
        self.start_time = None
    
    def client_connected(self):
        self.total_connections += 1
        self.active_connections += 1
    
    def client_disconnected(self):
        self.active_connections = max(0, self.active_connections - 1)
    
    def message_sent(self):
        self.messages_sent += 1
    
    def get_uptime(self):
        if self.start_time:
            from datetime import datetime
            uptime = datetime.now() - self.start_time
            return str(uptime).split('.')[0]  # Remove microseconds
        return "N/A"
    
    def get_stats(self):
        return {
            'total_connections': self.total_connections,
            'active_connections': self.active_connections,
            'messages_sent': self.messages_sent,
            'uptime': self.get_uptime()
        }
