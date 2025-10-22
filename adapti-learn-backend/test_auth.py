#!/usr/bin/env python3
"""
Test script for authentication endpoints
"""
import requests
import json

BASE_URL = "http://localhost:8000"

def test_register():
    """Test user registration"""
    url = f"{BASE_URL}/auth/register"
    data = {
        "username": "testuser",
        "password": "testpass123"
    }
    
    try:
        response = requests.post(url, json=data)
        print(f"Register Status: {response.status_code}")
        print(f"Register Response: {response.json()}")
        return response.status_code == 200
    except Exception as e:
        print(f"Register Error: {e}")
        return False

def test_login():
    """Test user login"""
    url = f"{BASE_URL}/auth/login"
    data = {
        "username": "testuser",
        "password": "testpass123"
    }
    
    try:
        response = requests.post(url, json=data)
        print(f"Login Status: {response.status_code}")
        print(f"Login Response: {response.json()}")
        return response.status_code == 200
    except Exception as e:
        print(f"Login Error: {e}")
        return False

def test_health():
    """Test health endpoint"""
    url = f"{BASE_URL}/health"
    
    try:
        response = requests.get(url)
        print(f"Health Status: {response.status_code}")
        print(f"Health Response: {response.json()}")
        return response.status_code == 200
    except Exception as e:
        print(f"Health Error: {e}")
        return False

if __name__ == "__main__":
    print("Testing AdaptiLearn Backend Authentication...")
    print("=" * 50)
    
    print("\n1. Testing Health Endpoint:")
    health_ok = test_health()
    
    print("\n2. Testing User Registration:")
    register_ok = test_register()
    
    print("\n3. Testing User Login:")
    login_ok = test_login()
    
    print("\n" + "=" * 50)
    print("Test Results:")
    print(f"Health: {'✓' if health_ok else '✗'}")
    print(f"Register: {'✓' if register_ok else '✗'}")
    print(f"Login: {'✓' if login_ok else '✗'}")
    
    if all([health_ok, register_ok, login_ok]):
        print("\n🎉 All tests passed!")
    else:
        print("\n❌ Some tests failed. Check the output above.")
