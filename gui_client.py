#!/usr/bin/env python3
"""
NetChat GUI Client - Graphical User Interface for NetChat
A user-friendly GUI client using tkinter for the NetChat application
"""

import tkinter as tk
from tkinter import ttk, scrolledtext, messagebox, simpledialog
import socket
import threading
from datetime import datetime

class ChatGUI:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("NetChat - Multi-Client Chat")
        self.root.geometry("600x500")
        self.root.resizable(True, True)
        
        # Connection variables
        self.client_socket = None
        self.nickname = ""
        self.connected = False
        
        # Setup GUI
        self.setup_gui()
        
    def setup_gui(self):
        """Setup the GUI components"""
        # Main frame
        main_frame = ttk.Frame(self.root, padding="10")
        main_frame.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Configure grid weights
        self.root.columnconfigure(0, weight=1)
        self.root.rowconfigure(0, weight=1)
        main_frame.columnconfigure(0, weight=1)
        main_frame.rowconfigure(1, weight=1)
        
        # Connection frame
        conn_frame = ttk.LabelFrame(main_frame, text="Connection", padding="5")
        conn_frame.grid(row=0, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(0, 10))
        conn_frame.columnconfigure(1, weight=1)
        
        # Connection fields
        ttk.Label(conn_frame, text="Nickname:").grid(row=0, column=0, sticky=tk.W, padx=(0, 5))
        self.nickname_entry = ttk.Entry(conn_frame, width=15)
        self.nickname_entry.grid(row=0, column=1, sticky=(tk.W, tk.E), padx=(0, 10))
        
        ttk.Label(conn_frame, text="Host:").grid(row=0, column=2, sticky=tk.W, padx=(0, 5))
        self.host_entry = ttk.Entry(conn_frame, width=15)
        self.host_entry.insert(0, "localhost")
        self.host_entry.grid(row=0, column=3, sticky=(tk.W, tk.E), padx=(0, 10))
        
        ttk.Label(conn_frame, text="Port:").grid(row=0, column=4, sticky=tk.W, padx=(0, 5))
        self.port_entry = ttk.Entry(conn_frame, width=8)
        self.port_entry.insert(0, "12345")
        self.port_entry.grid(row=0, column=5, sticky=(tk.W, tk.E), padx=(0, 10))
        
        self.connect_btn = ttk.Button(conn_frame, text="Connect", command=self.connect_to_server)
        self.connect_btn.grid(row=0, column=6, padx=(5, 0))
        
        # Chat display area
        chat_frame = ttk.LabelFrame(main_frame, text="Chat Messages", padding="5")
        chat_frame.grid(row=1, column=0, columnspan=2, sticky=(tk.W, tk.E, tk.N, tk.S), pady=(0, 10))
        chat_frame.columnconfigure(0, weight=1)
        chat_frame.rowconfigure(0, weight=1)
        
        self.chat_display = scrolledtext.ScrolledText(chat_frame, wrap=tk.WORD, state=tk.DISABLED, height=15)
        self.chat_display.grid(row=0, column=0, sticky=(tk.W, tk.E, tk.N, tk.S))
        
        # Message input frame
        input_frame = ttk.Frame(main_frame)
        input_frame.grid(row=2, column=0, columnspan=2, sticky=(tk.W, tk.E))
        input_frame.columnconfigure(0, weight=1)
        
        self.message_entry = ttk.Entry(input_frame, state=tk.DISABLED)
        self.message_entry.grid(row=0, column=0, sticky=(tk.W, tk.E), padx=(0, 5))
        self.message_entry.bind("<Return>", self.send_message)
        
        self.send_btn = ttk.Button(input_frame, text="Send", command=self.send_message, state=tk.DISABLED)
        self.send_btn.grid(row=0, column=1)
        
        # Status bar
        self.status_var = tk.StringVar()
        self.status_var.set("Not connected")
        status_bar = ttk.Label(main_frame, textvariable=self.status_var, relief=tk.SUNKEN)
        status_bar.grid(row=3, column=0, columnspan=2, sticky=(tk.W, tk.E), pady=(10, 0))
        
        # Menu bar
        self.setup_menu()
        
    def setup_menu(self):
        """Setup the menu bar"""
        menubar = tk.Menu(self.root)
        self.root.config(menu=menubar)
        
        # File menu
        file_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="File", menu=file_menu)
        file_menu.add_command(label="Connect", command=self.connect_to_server)
        file_menu.add_command(label="Disconnect", command=self.disconnect_from_server)
        file_menu.add_separator()
        file_menu.add_command(label="Exit", command=self.on_closing)
        
        # Help menu
        help_menu = tk.Menu(menubar, tearoff=0)
        menubar.add_cascade(label="Help", menu=help_menu)
        help_menu.add_command(label="About", command=self.show_about)
        
    def connect_to_server(self):
        """Connect to the chat server"""
        if self.connected:
            messagebox.showwarning("Warning", "Already connected to server!")
            return
            
        # Get connection details
        nickname = self.nickname_entry.get().strip()
        host = self.host_entry.get().strip()
        port = self.port_entry.get().strip()
        
        # Validate inputs
        if not nickname:
            messagebox.showerror("Error", "Please enter a nickname!")
            return
        if not host:
            messagebox.showerror("Error", "Please enter a host!")
            return
        try:
            port = int(port)
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid port number!")
            return
            
        # Try to connect
        try:
            self.client_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            self.client_socket.connect((host, port))
            
            # Wait for NICK request
            message = self.client_socket.recv(1024).decode('utf-8')
            if message == 'NICK':
                self.client_socket.send(nickname.encode('utf-8'))
                self.nickname = nickname
                self.connected = True
                
                # Update GUI
                self.status_var.set(f"Connected as {nickname} to {host}:{port}")
                self.connect_btn.config(text="Disconnect")
                self.message_entry.config(state=tk.NORMAL)
                self.send_btn.config(state=tk.NORMAL)
                self.nickname_entry.config(state=tk.DISABLED)
                self.host_entry.config(state=tk.DISABLED)
                self.port_entry.config(state=tk.DISABLED)
                
                # Add welcome message
                self.add_message(f"🟢 Connected to NetChat server as {nickname}")
                
                # Start receiving messages
                receive_thread = threading.Thread(target=self.receive_messages)
                receive_thread.daemon = True
                receive_thread.start()
                
        except Exception as e:
            messagebox.showerror("Connection Error", f"Failed to connect: {e}")
            
    def disconnect_from_server(self):
        """Disconnect from the server"""
        if not self.connected:
            messagebox.showwarning("Warning", "Not connected to any server!")
            return
            
        self.connected = False
        if self.client_socket:
            try:
                self.client_socket.close()
            except:
                pass
            
        # Update GUI
        self.status_var.set("Disconnected")
        self.connect_btn.config(text="Connect")
        self.message_entry.config(state=tk.DISABLED)
        self.send_btn.config(state=tk.DISABLED)
        self.nickname_entry.config(state=tk.NORMAL)
        self.host_entry.config(state=tk.NORMAL)
        self.port_entry.config(state=tk.NORMAL)
        
        self.add_message("🔴 Disconnected from server")
        
    def receive_messages(self):
        """Continuously receive messages from server"""
        while self.connected:
            try:
                message = self.client_socket.recv(1024).decode('utf-8')
                if message:
                    self.add_message(message)
                else:
                    self.connected = False
                    self.add_message("❌ Connection lost!")
                    break
            except:
                if self.connected:
                    self.connected = False
                    self.add_message("❌ Connection error!")
                break
                
        # Update GUI when disconnected
        self.root.after(0, self.disconnect_from_server)
        
    def send_message(self, event=None):
        """Send a message to the server"""
        if not self.connected:
            return
            
        message = self.message_entry.get().strip()
        if not message:
            return
            
        try:
            self.client_socket.send(message.encode('utf-8'))
            self.message_entry.delete(0, tk.END)
        except:
            self.add_message("❌ Error sending message!")
            
    def add_message(self, message):
        """Add a message to the chat display"""
        self.chat_display.config(state=tk.NORMAL)
        
        # Add timestamp if not already present
        if not message.startswith('[') and not message.startswith('🟢') and not message.startswith('🔴') and not message.startswith('❌'):
            timestamp = datetime.now().strftime("%H:%M:%S")
            message = f"[{timestamp}] {message}"
            
        self.chat_display.insert(tk.END, message + "\n")
        self.chat_display.config(state=tk.DISABLED)
        self.chat_display.see(tk.END)
        
    def show_about(self):
        """Show about dialog"""
        messagebox.showinfo("About NetChat", 
                          "NetChat - Multi-Client Chat Application\n\n"
                          "A TCP socket-based chat application with GUI\n"
                          "Built for Computer Networks Project\n\n"
                          "Version: 1.0")
                          
    def on_closing(self):
        """Handle window closing event"""
        if self.connected:
            self.disconnect_from_server()
        self.root.destroy()
        
    def run(self):
        """Run the GUI application"""
        self.root.protocol("WM_DELETE_WINDOW", self.on_closing)
        self.root.mainloop()

def main():
    """Main function to run the GUI client"""
    try:
        app = ChatGUI()
        app.run()
    except Exception as e:
        print(f"Error running GUI client: {e}")

if __name__ == "__main__":
    main()
