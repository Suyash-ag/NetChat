#!/usr/bin/env python3
"""
NetChat Server - Multi-Client Chat Application
A TCP socket-based chat server that handles multiple concurrent clients
"""

import socket
import threading
import time
from datetime import datetime

class ChatServer:
    def __init__(self, host='localhost', port=12345):
        self.host = host
        self.port = port
        self.clients = []  # List of client sockets
        self.nicknames = []  # List of client nicknames
        self.server = None
        
    def start_server(self):
        """Initialize and start the chat server"""
        try:
            self.server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            self.server.bind((self.host, self.port))
            self.server.listen(5)
            
            print(f"🟢 NetChat Server started on {self.host}:{self.port}")
            print("⏳ Waiting for clients to connect...")
            print("-" * 50)
            
            # Accept incoming connections
            while True:
                client_socket, client_address = self.server.accept()
                print(f"📱 New connection from {client_address}")
                
                # Request nickname from client
                client_socket.send("NICK".encode('utf-8'))
                nickname = client_socket.recv(1024).decode('utf-8')
                
                # Add client to lists
                self.nicknames.append(nickname)
                self.clients.append(client_socket)
                
                print(f"👤 Client '{nickname}' joined the chat!")
                
                # Broadcast join message
                join_message = f"🎉 {nickname} joined the chat!"
                self.broadcast_message(join_message.encode('utf-8'))
                
                # Start handling thread for client
                thread = threading.Thread(target=self.handle_client, args=(client_socket,))
                thread.daemon = True
                thread.start()
                
        except Exception as e:
            print(f"❌ Error starting server: {e}")
        finally:
            if self.server:
                self.server.close()
    
    def broadcast_message(self, message):
        """Send message to all connected clients"""
        for client in self.clients:
            try:
                client.send(message)
            except:
                # Remove broken connections
                self.remove_client(client)
    
    def handle_client(self, client):
        """Handle messages from a specific client"""
        while True:
            try:
                # Receive message from client
                message = client.recv(1024)
                if message:
                    # Get timestamp
                    timestamp = datetime.now().strftime("%H:%M:%S")
                    # Get sender's nickname
                    index = self.clients.index(client)
                    nickname = self.nicknames[index]
                    
                    # Format message with timestamp and nickname
                    formatted_message = f"[{timestamp}] {nickname}: {message.decode('utf-8')}"
                    print(formatted_message)
                    
                    # Broadcast to all clients
                    self.broadcast_message(formatted_message.encode('utf-8'))
                else:
                    # Client disconnected
                    self.remove_client(client)
                    break
                    
            except:
                # Handle client disconnect
                self.remove_client(client)
                break
    
    def remove_client(self, client):
        """Remove a client from the server"""
        if client in self.clients:
            index = self.clients.index(client)
            nickname = self.nicknames[index]
            
            # Remove from lists
            self.clients.remove(client)
            self.nicknames.remove(nickname)
            
            # Close connection
            client.close()
            
            # Broadcast leave message
            leave_message = f"👋 {nickname} left the chat!"
            print(leave_message)
            self.broadcast_message(leave_message.encode('utf-8'))
    
    def shutdown_server(self):
        """Gracefully shutdown the server"""
        print("\n🔴 Shutting down server...")
        for client in self.clients:
            client.close()
        if self.server:
            self.server.close()

def main():
    """Main function to run the server"""
    print("=" * 60)
    print("🌐 NetChat Server - Multi-Client Chat Application")
    print("=" * 60)
    
    # Get server configuration
    try:
        host = input("Enter server host (default: localhost): ").strip() or 'localhost'
        port_input = input("Enter server port (default: 12345): ").strip()
        port = int(port_input) if port_input else 12345
    except ValueError:
        print("❌ Invalid port number. Using default port 12345")
        port = 12345
        host = 'localhost'
    
    # Create and start server
    server = ChatServer(host, port)
    
    try:
        server.start_server()
    except KeyboardInterrupt:
        server.shutdown_server()
        print("Server stopped.")

if __name__ == "__main__":
    main()
