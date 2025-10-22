#!/usr/bin/env python3
"""
Test script for style endpoints
"""
import requests
import json

BASE_URL = "http://localhost:8000"

def test_register_and_login():
    """Register a user and login to get token"""
    # Register
    register_data = {
        "username": "testuser_style",
        "password": "testpass123"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/auth/register", json=register_data)
        print(f"Register Status: {response.status_code}")
        if response.status_code != 200:
            print(f"Register Response: {response.text}")
    except Exception as e:
        print(f"Register Error: {e}")
    
    # Login
    login_data = {
        "username": "testuser_style",
        "password": "testpass123"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/auth/login", json=login_data)
        print(f"Login Status: {response.status_code}")
        if response.status_code == 200:
            token_data = response.json()
            return token_data.get("access_token")
        else:
            print(f"Login Response: {response.text}")
            return None
    except Exception as e:
        print(f"Login Error: {e}")
        return None

def test_set_style(token):
    """Test setting learning style"""
    url = f"{BASE_URL}/set_style"
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    data = {
        "style": "visual"
    }
    
    try:
        response = requests.post(url, json=data, headers=headers)
        print(f"Set Style Status: {response.status_code}")
        print(f"Set Style Response: {response.text}")
        return response.status_code == 200
    except Exception as e:
        print(f"Set Style Error: {e}")
        return False

def test_get_style(token):
    """Test getting learning style"""
    url = f"{BASE_URL}/get_style"
    headers = {
        "Authorization": f"Bearer {token}"
    }
    
    try:
        response = requests.get(url, headers=headers)
        print(f"Get Style Status: {response.status_code}")
        print(f"Get Style Response: {response.text}")
        return response.status_code == 200
    except Exception as e:
        print(f"Get Style Error: {e}")
        return False

def test_style_without_auth():
    """Test style endpoint without authentication (should fail)"""
    url = f"{BASE_URL}/set_style"
    data = {
        "style": "visual"
    }
    
    try:
        response = requests.post(url, json=data)
        print(f"Set Style (no auth) Status: {response.status_code}")
        print(f"Set Style (no auth) Response: {response.text}")
        return response.status_code == 401  # Should be unauthorized
    except Exception as e:
        print(f"Set Style (no auth) Error: {e}")
        return False

if __name__ == "__main__":
    print("Testing AdaptiLearn Backend Style Endpoints...")
    print("=" * 60)
    
    print("\n1. Testing Authentication (Register + Login):")
    token = test_register_and_login()
    
    if not token:
        print("❌ Authentication failed. Cannot test style endpoints.")
        exit(1)
    
    print(f"\n✅ Got token: {token[:20]}...")
    
    print("\n2. Testing Set Style (with auth):")
    set_ok = test_set_style(token)
    
    print("\n3. Testing Get Style (with auth):")
    get_ok = test_get_style(token)
    
    print("\n4. Testing Set Style (without auth - should fail):")
    no_auth_ok = test_style_without_auth()
    
    print("\n" + "=" * 60)
    print("Test Results:")
    print(f"Authentication: {'✓' if token else '✗'}")
    print(f"Set Style (with auth): {'✓' if set_ok else '✗'}")
    print(f"Get Style (with auth): {'✓' if get_ok else '✗'}")
    print(f"Set Style (no auth): {'✓' if no_auth_ok else '✗'}")
    
    if all([token, set_ok, get_ok, no_auth_ok]):
        print("\n🎉 All style endpoint tests passed!")
    else:
        print("\n❌ Some tests failed. Check the output above.")
