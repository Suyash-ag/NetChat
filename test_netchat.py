#!/usr/bin/env python3
"""
NetChat Test Suite
Test script to verify the functionality of NetChat components
"""

import unittest
import socket
import threading
import time
from io import StringIO
import sys

# Import our modules
from config import validate_nickname, validate_port, MessageTypes

class TestNetChatComponents(unittest.TestCase):
    """Test cases for NetChat components"""
    
    def test_nickname_validation(self):
        """Test nickname validation function"""
        # Valid nicknames
        self.assertTrue(validate_nickname("Alice")[0])
        self.assertTrue(validate_nickname("Bob123")[0])
        self.assertTrue(validate_nickname("User_Name")[0])
        
        # Invalid nicknames
        self.assertFalse(validate_nickname("")[0])  # Empty
        self.assertFalse(validate_nickname("   ")[0])  # Whitespace only
        self.assertFalse(validate_nickname("A")[0])  # Too short
        self.assertFalse(validate_nickname("A" * 25)[0])  # Too long
        self.assertFalse(validate_nickname("User@Name")[0])  # Invalid char
        
    def test_port_validation(self):
        """Test port validation function"""
        # Valid ports
        self.assertTrue(validate_port("12345")[0])
        self.assertTrue(validate_port("8080")[0])
        self.assertTrue(validate_port("65535")[0])
        
        # Invalid ports
        self.assertFalse(validate_port("abc")[0])  # Non-numeric
        self.assertFalse(validate_port("123")[0])  # Too low
        self.assertFalse(validate_port("70000")[0])  # Too high
        self.assertFalse(validate_port("")[0])  # Empty
        
    def test_message_types(self):
        """Test message type constants"""
        self.assertEqual(MessageTypes.JOIN, "JOIN")
        self.assertEqual(MessageTypes.LEAVE, "LEAVE")
        self.assertEqual(MessageTypes.MESSAGE, "MESSAGE")
        self.assertEqual(MessageTypes.NICK_REQUEST, "NICK")

class TestNetworkComponents(unittest.TestCase):
    """Test network-related components"""
    
    def setUp(self):
        """Set up test fixtures"""
        self.test_host = 'localhost'
        self.test_port = 12346  # Different from default to avoid conflicts
        
    def test_socket_creation(self):
        """Test basic socket creation"""
        try:
            test_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            test_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            self.assertIsNotNone(test_socket)
            test_socket.close()
        except Exception as e:
            self.fail(f"Socket creation failed: {e}")
            
    def test_server_binding(self):
        """Test server socket binding"""
        try:
            server_socket = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            server_socket.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            server_socket.bind((self.test_host, self.test_port))
            server_socket.listen(1)
            server_socket.close()
        except Exception as e:
            self.fail(f"Server binding failed: {e}")

def run_connection_test():
    """Manual connection test between server and client"""
    print("\n" + "="*50)
    print("MANUAL CONNECTION TEST")
    print("="*50)
    
    print("1. Testing server startup...")
    
    # Simple echo server for testing
    def test_server():
        try:
            server = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
            server.setsockopt(socket.SOL_SOCKET, socket.SO_REUSEADDR, 1)
            server.bind(('localhost', 12347))
            server.listen(1)
            print("   ✅ Test server started successfully")
            
            # Accept one connection
            client, addr = server.accept()
            print(f"   ✅ Client connected from {addr}")
            
            # Echo back received message
            data = client.recv(1024).decode('utf-8')
            client.send(f"Echo: {data}".encode('utf-8'))
            
            client.close()
            server.close()
            print("   ✅ Test server completed successfully")
            
        except Exception as e:
            print(f"   ❌ Test server error: {e}")
    
    # Start server in a separate thread
    server_thread = threading.Thread(target=test_server)
    server_thread.daemon = True
    server_thread.start()
    
    # Give server time to start
    time.sleep(1)
    
    print("2. Testing client connection...")
    
    try:
        # Test client
        client = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
        client.connect(('localhost', 12347))
        print("   ✅ Client connected successfully")
        
        # Send test message
        test_message = "Hello, NetChat!"
        client.send(test_message.encode('utf-8'))
        
        # Receive echo
        response = client.recv(1024).decode('utf-8')
        print(f"   ✅ Received response: {response}")
        
        client.close()
        print("   ✅ Client test completed successfully")
        
        if f"Echo: {test_message}" == response:
            print("   ✅ Echo test PASSED")
        else:
            print("   ❌ Echo test FAILED")
            
    except Exception as e:
        print(f"   ❌ Client test error: {e}")
    
    # Wait for server thread to complete
    server_thread.join(timeout=2)

def main():
    """Run all tests"""
    print("NetChat Test Suite")
    print("=" * 50)
    
    # Run unit tests
    print("\nRunning Unit Tests...")
    unittest.main(argv=[''], verbosity=2, exit=False)
    
    # Run connection test
    run_connection_test()
    
    print("\n" + "="*50)
    print("TEST SUITE COMPLETED")
    print("="*50)

if __name__ == "__main__":
    main()
