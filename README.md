# 🌐 NetChat - Multi-Client Chat Application

A **Computer Networks Project** implementing a real-time multi-client chat system using **TCP Sockets** in Python. This project demonstrates fundamental networking concepts including client-server architecture, socket programming, and concurrent connection handling.

## 🎯 Project Overview

NetChat is a comprehensive chat application that allows multiple clients to connect to a central server and exchange messages in real-time. The project includes both command-line and graphical user interface (GUI) clients, making it accessible for different user preferences.

### ✨ Key Features

- **Multi-Client Support**: Handle multiple simultaneous client connections
- **Real-Time Messaging**: Instant message delivery between clients
- **User Management**: Unique nicknames for each user
- **GUI Interface**: User-friendly graphical interface using Tkinter
- **Command-Line Interface**: Terminal-based client for advanced users
- **Message Broadcasting**: Messages sent to all connected clients
- **Join/Leave Notifications**: Real-time updates when users connect/disconnect
- **Timestamped Messages**: All messages include timestamps
- **Error Handling**: Robust error handling and connection management
- **Cross-Platform**: Works on Windows, macOS, and Linux

## 🏗️ Project Structure

```
NetChat/
├── server.py              # Main chat server implementation
├── client.py              # Command-line chat client
├── gui_client.py          # GUI chat client (Tkinter)
├── config.py              # Configuration and utility functions
├── test_netchat.py        # Test suite for validation
├── requirements.txt       # Project dependencies
├── run_server.bat         # Windows batch script to run server
├── run_client.bat         # Windows batch script to run CLI client
├── run_gui.bat           # Windows batch script to run GUI client
└── README.md             # Project documentation
```

## 🚀 Getting Started

### Prerequisites

- **Python 3.6+** (No external packages required - uses only standard library!)
- **Windows/macOS/Linux** operating system
- **Network connection** for multi-machine testing (optional)

### 📥 Installation

1. **Clone or download the repository**:
   ```bash
   git clone https://github.com/Suyash-ag/NetChat.git
   cd NetChat
   ```

2. **Verify Python installation**:
   ```bash
   python --version
   ```
   Should show Python 3.6 or higher.

3. **No additional packages needed!** The project uses only Python's standard library.

## 🎮 Usage

### Method 1: Using Batch Scripts (Windows)

1. **Start the Server**:
   - Double-click `run_server.bat` OR
   - Run in PowerShell: `.\run_server.bat`

2. **Start Client(s)**:
   - **GUI Client**: Double-click `run_gui.bat`
   - **CLI Client**: Double-click `run_client.bat`

### Method 2: Using Command Line

1. **Start the Server**:
   ```bash
   python server.py
   ```

2. **Start Clients** (in separate terminals):
   ```bash
   # GUI Client
   python gui_client.py
   
   # OR CLI Client
   python client.py
   ```

### 🔧 Configuration

When starting the server:
- **Host**: Default is `localhost` (for same-machine testing)
- **Port**: Default is `12345` (can be changed)

When starting clients:
- **Nickname**: Choose a unique username (2-20 characters)
- **Server Host**: Enter server IP address (`localhost` for local testing)
- **Server Port**: Must match the server port

## 💡 How It Works

### 🖥️ Server Architecture

1. **Socket Creation**: Creates a TCP socket and binds to specified host/port
2. **Listen for Connections**: Waits for incoming client connections
3. **Multi-Threading**: Each client connection handled in separate thread
4. **Message Broadcasting**: Relays messages from one client to all others
5. **Connection Management**: Handles client joins, leaves, and disconnections

### 👤 Client Architecture

1. **Server Connection**: Establishes TCP connection to server
2. **Nickname Registration**: Sends chosen nickname to server
3. **Dual Threading**: 
   - **Receive Thread**: Continuously listens for messages from server
   - **Send Thread**: Handles user input and sends messages
4. **Message Display**: Shows timestamped messages from other users

### 🔄 Communication Protocol

```
Client → Server: "NICK" request
Client → Server: Sends nickname
Server → All Clients: "User joined" notification
Client → Server: Chat messages
Server → All Clients: Broadcast messages with timestamps
Client disconnects: Server notifies all clients
```

## 🎨 User Interface Options

### 🖼️ GUI Client (`gui_client.py`)
- **Tkinter-based** graphical interface
- **Connection panel** for server details
- **Scrollable chat display** with automatic scrolling
- **Message input field** with Enter key support
- **Menu bar** with connection and help options
- **Status bar** showing connection status

### 💻 CLI Client (`client.py`)
- **Terminal-based** interface
- **Real-time chat** with colored output
- **Built-in commands**:
  - `/help` - Show available commands
  - `/quit` - Leave the chat
  - `/time` - Show current time
  - `/nick <newname>` - Change nickname

## 🔬 Technical Implementation

### Core Technologies
- **Socket Programming**: TCP/IP sockets for reliable communication
- **Threading**: Python threading for concurrent client handling
- **GUI Framework**: Tkinter for graphical user interface
- **Error Handling**: Comprehensive exception handling

### Network Concepts Demonstrated
- **Client-Server Model**: Central server coordinating multiple clients
- **TCP Sockets**: Reliable, connection-oriented communication
- **Port Binding**: Server listens on specific port for connections
- **Concurrent Connections**: Multiple clients handled simultaneously
- **Message Broadcasting**: One-to-many message distribution

### Key Python Modules Used
```python
import socket      # Network communication
import threading   # Concurrent connection handling  
import tkinter     # GUI development
import datetime    # Message timestamping
```

## 🧪 Testing

Run the test suite to verify functionality:

```bash
python test_netchat.py
```

**Test Coverage**:
- ✅ Nickname validation
- ✅ Port number validation
- ✅ Socket creation and binding
- ✅ Client-server connection
- ✅ Message echoing

## 🎯 Computer Networks Concepts

This project demonstrates several important networking concepts:

1. **TCP/IP Protocol Stack**: Reliable data transmission
2. **Socket API**: Programming interface for network communication
3. **Client-Server Architecture**: Centralized communication model
4. **Port Numbers**: Application-specific communication endpoints
5. **Concurrency**: Handling multiple simultaneous connections
6. **Message Broadcasting**: Efficient one-to-many communication
7. **Connection Management**: Handling connects, disconnects, and errors

## 🚀 Features Demonstration

### Multi-Client Chat
- Multiple users can join simultaneously
- Messages broadcast to all connected clients
- Real-time communication with timestamps

### Connection Management
- Graceful handling of client connections and disconnections
- Automatic cleanup of disconnected clients
- Join/leave notifications for all users

### User Experience
- Both GUI and command-line interfaces available
- Easy-to-use batch scripts for Windows users
- Comprehensive error messages and status updates

## 🔧 Customization Options

### Server Configuration
```python
# In server.py or config.py
DEFAULT_HOST = 'localhost'    # Change for network access
DEFAULT_PORT = 12345          # Change port number
MAX_CLIENTS = 10             # Maximum concurrent clients
```

### Message Formatting
```python
# In config.py
def format_message(message_type, content, nickname=None, timestamp=None):
    # Customize message formatting here
```

## 🐛 Troubleshooting

### Common Issues

**"Address already in use" error**:
```bash
# Solution: Wait a moment and try again, or change port
python server.py  # Try different port when prompted
```

**Client can't connect**:
- ✅ Verify server is running first
- ✅ Check host and port match server settings
- ✅ Ensure firewall allows the connection

**GUI doesn't start**:
- ✅ Verify Python has Tkinter support: `python -m tkinter`
- ✅ On Linux: `sudo apt-get install python3-tk`

## 📚 Educational Value

This project is excellent for learning:

### Networking Concepts
- Socket programming fundamentals
- TCP vs UDP protocols
- Client-server communication patterns
- Network error handling

### Programming Skills
- Multi-threading in Python
- GUI development with Tkinter
- Error handling and debugging
- Code organization and modularity

### Software Engineering
- Project structure and organization
- Documentation and commenting
- Testing and validation
- User interface design

## 🎓 Academic Applications

Perfect for:
- **Computer Networks coursework**
- **Socket programming assignments**
- **Distributed systems projects**
- **Python programming practice**
- **GUI development learning**

## 🛠️ Future Enhancements

Possible improvements to explore:
- **File sharing** capabilities
- **Private messaging** between users
- **Chat rooms/channels** support
- **User authentication** system
- **Message history** storage
- **Audio/video** chat features
- **Web-based interface** using Flask/Django
- **Mobile app** development

## 📄 License

This project is open-source and available for educational use. Feel free to modify and extend for your own learning purposes.

## 🤝 Contributing

Contributions are welcome! Areas for improvement:
- Enhanced error handling
- Additional GUI features
- Performance optimizations
- Cross-platform compatibility improvements
- Documentation enhancements

## 📞 Support

For questions or issues:
1. Check the troubleshooting section above
2. Review the test suite output
3. Examine the console output for error messages
4. Refer to Python socket documentation

---

**Project developed for Computer Networks course demonstrating TCP socket programming and multi-client server architecture.**

*Happy Chatting! 💬*