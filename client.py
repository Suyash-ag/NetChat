#!/usr/bin/env python3
"""
NetChat Client - Multi-Client Chat Application
A TCP socket-based chat client that connects to the NetChat server
"""

import socket
import threading
import sys
from datetime import datetime

class ChatClient:
    def __init__(self, host='localhost', port=12345):
        self.host = host
        self.port = port
        self.nickname = ""
        self.client_socket = None
        self.connected = False
        
    def connect_to_server(self):
        """Connect to the chat server"""
        try:
            self.client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.client_socket.connect((self.host, self.port))
            
            # Wait for NICK request from server
            message = self.client_socket.recv(1024).decode('utf-8')
            if message == 'NICK':
                self.client_socket.send(self.nickname.encode('utf-8'))
                self.connected = True
                return True
                
        except Exception as e:
            print(f"❌ Failed to connect to server: {e}")
            return False
    
    def receive_messages(self):
        """Continuously receive messages from server"""
        while self.connected:
            try:
                message = self.client_socket.recv(1024).decode('utf-8')
                if message:
                    print(f"\r{message}")
                    print(f"{self.nickname} > ", end="", flush=True)
                else:
                    print("❌ Connection lost!")
                    self.connected = False
                    break
            except:
                print("❌ Connection error!")
                self.connected = False
                break
    
    def send_messages(self):
        """Handle user input and send messages to server"""
        while self.connected:
            try:
                message = input(f"{self.nickname} > ")
                
                if message.lower() == '/quit':
                    print("👋 Leaving chat...")
                    self.connected = False
                    break
                elif message.lower() == '/help':
                    self.show_help()
                elif message.lower() == '/time':
                    current_time = datetime.now().strftime("%H:%M:%S")
                    print(f"🕒 Current time: {current_time}")
                elif message.lower().startswith('/nick '):
                    new_nick = message[6:].strip()
                    if new_nick:
                        old_nick = self.nickname
                        self.nickname = new_nick
                        self.client_socket.send(f"{old_nick} changed nickname to {new_nick}".encode('utf-8'))
                    else:
                        print("❌ Please provide a valid nickname!")
                elif message.strip():
                    self.client_socket.send(message.encode('utf-8'))
                    
            except:
                print("❌ Error sending message!")
                self.connected = False
                break
    
    def show_help(self):
        """Display available commands"""
        print("\n" + "=" * 40)
        print("📋 NetChat Commands:")
        print("=" * 40)
        print("/help     - Show this help menu")
        print("/quit     - Leave the chat")
        print("/time     - Show current time")
        print("/nick <name> - Change your nickname")
        print("=" * 40 + "\n")
    
    def start_chat(self):
        """Start the chat client"""
        if self.connect_to_server():
            print(f"✅ Connected to NetChat server!")
            print(f"👤 Welcome {self.nickname}!")
            print("💬 You can start chatting now. Type '/help' for commands.")
            print("-" * 50)
            
            # Start threads for receiving and sending messages
            receive_thread = threading.Thread(target=self.receive_messages)
            receive_thread.daemon = True
            receive_thread.start()
            
            send_thread = threading.Thread(target=self.send_messages)
            send_thread.daemon = True
            send_thread.start()
            
            # Wait for send thread to complete
            send_thread.join()
            
        # Cleanup
        self.disconnect()
    
    def disconnect(self):
        """Disconnect from server"""
        self.connected = False
        if self.client_socket:
            try:
                self.client_socket.close()
            except:
                pass
        print("🔴 Disconnected from server.")

def get_user_info():
    """Get user information for connection"""
    print("=" * 60)
    print("💬 NetChat Client - Multi-Client Chat Application")
    print("=" * 60)
    
    # Get nickname
    while True:
        nickname = input("Enter your nickname: ").strip()
        if nickname and len(nickname) <= 20:
            break
        print("❌ Please enter a valid nickname (max 20 characters)")
    
    # Get server details
    host = input("Enter server host (default: localhost): ").strip() or 'localhost'
    
    try:
        port_input = input("Enter server port (default: 12345): ").strip()
        port = int(port_input) if port_input else 12345
    except ValueError:
        print("❌ Invalid port number. Using default port 12345")
        port = 12345
    
    return nickname, host, port

def main():
    """Main function to run the client"""
    try:
        nickname, host, port = get_user_info()
        
        # Create and start client
        client = ChatClient(host, port)
        client.nickname = nickname
        client.start_chat()
        
    except KeyboardInterrupt:
        print("\n👋 Chat interrupted. Goodbye!")
    except Exception as e:
        print(f"❌ An error occurred: {e}")

if __name__ == "__main__":
    main()
