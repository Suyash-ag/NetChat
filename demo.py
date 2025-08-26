#!/usr/bin/env python3
"""
NetChat Demo Script
Quick demonstration of NetChat functionality for presentation purposes
"""

import os
import subprocess
import time
import sys

def print_banner():
    """Print demo banner"""
    banner = """
    ╔══════════════════════════════════════════════════════════════╗
    ║                    NetChat Demo Script                       ║
    ║              Multi-Client Chat Application                   ║
    ║                 Computer Networks Project                    ║
    ╚══════════════════════════════════════════════════════════════╝
    """
    print(banner)

def check_python():
    """Check if Python is available"""
    try:
        result = subprocess.run([sys.executable, '--version'], 
                              capture_output=True, text=True)
        print(f"✅ Python version: {result.stdout.strip()}")
        return True
    except Exception as e:
        print(f"❌ Python check failed: {e}")
        return False

def check_files():
    """Check if all required files exist"""
    required_files = [
        'server.py',
        'client.py', 
        'gui_client.py',
        'config.py',
        'test_netchat.py'
    ]
    
    missing_files = []
    for file in required_files:
        if os.path.exists(file):
            print(f"✅ Found: {file}")
        else:
            print(f"❌ Missing: {file}")
            missing_files.append(file)
    
    return len(missing_files) == 0

def run_tests():
    """Run the test suite"""
    print("\n" + "="*50)
    print("RUNNING TESTS")
    print("="*50)
    
    try:
        result = subprocess.run([sys.executable, 'test_netchat.py'], 
                              capture_output=True, text=True, timeout=30)
        print(result.stdout)
        if result.stderr:
            print("Errors:", result.stderr)
        
        return result.returncode == 0
    except subprocess.TimeoutExpired:
        print("❌ Tests timed out")
        return False
    except Exception as e:
        print(f"❌ Test execution failed: {e}")
        return False

def show_demo_instructions():
    """Show instructions for running the demo"""
    instructions = """
    🎮 DEMO INSTRUCTIONS
    ═══════════════════════════════════════════════════════════════
    
    To demonstrate NetChat:
    
    1️⃣  START SERVER (in one terminal):
        python server.py
        OR double-click: run_server.bat
    
    2️⃣  START CLIENTS (in separate terminals):
        
        GUI Client:
        python gui_client.py
        OR double-click: run_gui.bat
        
        CLI Client:
        python client.py
        OR double-click: run_client.bat
    
    3️⃣  DEMO SCENARIO:
        • Connect 2-3 clients with different nicknames
        • Send messages from each client
        • Observe real-time broadcasting
        • Disconnect one client and observe notifications
        • Try CLI commands like /help, /time
    
    💡 PRESENTATION TIPS:
        • Show server console for connection logs
        • Demonstrate both GUI and CLI clients
        • Explain TCP socket concepts during demo
        • Highlight multi-threading for concurrent clients
        • Show error handling by disconnecting clients
    
    📋 DEMO CHECKLIST:
        ☐ Server starts and listens on port
        ☐ Multiple clients can connect
        ☐ Messages broadcast to all clients
        ☐ Timestamps appear on messages  
        ☐ Join/leave notifications work
        ☐ GUI interface is user-friendly
        ☐ CLI commands function properly
        ☐ Graceful disconnection handling
    
    ═══════════════════════════════════════════════════════════════
    """
    print(instructions)

def main():
    """Main demo function"""
    print_banner()
    
    print("🔍 PRE-DEMO CHECKS")
    print("-" * 50)
    
    # Check Python
    if not check_python():
        print("❌ Python check failed. Please ensure Python 3.6+ is installed.")
        return
    
    print()
    
    # Check files
    if not check_files():
        print("❌ Missing required files. Please ensure all files are present.")
        return
    
    print("\n✅ All required files present!")
    
    # Ask if user wants to run tests
    print("\n🧪 TEST VERIFICATION")
    print("-" * 50)
    run_test = input("Run test suite before demo? (y/n): ").lower().strip()
    
    if run_test in ['y', 'yes']:
        if run_tests():
            print("✅ All tests passed!")
        else:
            print("⚠️  Some tests failed, but demo can still proceed.")
    
    # Show demo instructions
    show_demo_instructions()
    
    # Ask if user wants to start server
    print("🚀 QUICK START")
    print("-" * 50)
    start_server = input("Start server now? (y/n): ").lower().strip()
    
    if start_server in ['y', 'yes']:
        print("Starting NetChat server...")
        try:
            # Start server in a new process
            if os.name == 'nt':  # Windows
                subprocess.Popen(['python', 'server.py'], 
                               creationflags=subprocess.CREATE_NEW_CONSOLE)
            else:  # Unix-like
                subprocess.Popen(['python', 'server.py'])
            
            print("✅ Server started in new window!")
            print("💡 Now run clients to connect to the server.")
            
        except Exception as e:
            print(f"❌ Failed to start server: {e}")
            print("💡 Please start server manually: python server.py")
    
    print("\n🎉 Demo preparation complete!")
    print("📚 Refer to README.md for detailed documentation.")

if __name__ == "__main__":
    main()
