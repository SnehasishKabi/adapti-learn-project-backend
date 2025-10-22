#!/usr/bin/env python3
"""
Test script for content endpoints
"""
import requests
import json

BASE_URL = "http://localhost:8000"

def test_register_and_login():
    """Register a user and login to get token"""
    # Register
    register_data = {
        "username": "testuser_content",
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
        "username": "testuser_content",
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
    """Set a learning style first"""
    url = f"{BASE_URL}/set_style"
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    data = {
        "style": "Visual"
    }
    
    try:
        response = requests.post(url, json=data, headers=headers)
        print(f"Set Style Status: {response.status_code}")
        if response.status_code == 200:
            print(f"Set Style Response: {response.json()}")
            return True
        else:
            print(f"Set Style Response: {response.text}")
            return False
    except Exception as e:
        print(f"Set Style Error: {e}")
        return False

def test_get_content(token):
    """Test getting personalized content"""
    url = f"{BASE_URL}/get_content"
    headers = {
        "Authorization": f"Bearer {token}"
    }
    
    try:
        response = requests.get(url, headers=headers)
        print(f"Get Content Status: {response.status_code}")
        print(f"Get Content Response: {response.text}")
        return response.status_code == 200
    except Exception as e:
        print(f"Get Content Error: {e}")
        return False

def test_get_content_without_auth():
    """Test content endpoint without authentication (should fail)"""
    url = f"{BASE_URL}/get_content"
    
    try:
        response = requests.get(url)
        print(f"Get Content (no auth) Status: {response.status_code}")
        print(f"Get Content (no auth) Response: {response.text}")
        return response.status_code == 401 or response.status_code == 403  # Should be unauthorized
    except Exception as e:
        print(f"Get Content (no auth) Error: {e}")
        return False

def test_get_content_without_style():
    """Test getting content without setting a learning style first"""
    # Register and login a new user
    register_data = {
        "username": "testuser_no_style",
        "password": "testpass123"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/auth/register", json=register_data)
        if response.status_code != 200:
            print(f"Register for no-style test failed: {response.text}")
            return False
    except Exception as e:
        print(f"Register for no-style test error: {e}")
        return False
    
    # Login
    login_data = {
        "username": "testuser_no_style",
        "password": "testpass123"
    }
    
    try:
        response = requests.post(f"{BASE_URL}/auth/login", json=login_data)
        if response.status_code == 200:
            token_data = response.json()
            token = token_data.get("access_token")
        else:
            print(f"Login for no-style test failed: {response.text}")
            return False
    except Exception as e:
        print(f"Login for no-style test error: {e}")
        return False
    
    # Try to get content without setting style
    url = f"{BASE_URL}/get_content"
    headers = {
        "Authorization": f"Bearer {token}"
    }
    
    try:
        response = requests.get(url, headers=headers)
        print(f"Get Content (no style) Status: {response.status_code}")
        print(f"Get Content (no style) Response: {response.text}")
        return response.status_code == 200  # Should work with default style
    except Exception as e:
        print(f"Get Content (no style) Error: {e}")
        return False

if __name__ == "__main__":
    print("Testing AdaptiLearn Backend Content Endpoints...")
    print("=" * 60)
    
    print("\n1. Testing Authentication (Register + Login):")
    token = test_register_and_login()
    
    if not token:
        print("❌ Authentication failed. Cannot test content endpoints.")
        exit(1)
    
    print(f"\n✅ Got token: {token[:20]}...")
    
    print("\n2. Testing Set Learning Style:")
    set_style_ok = test_set_style(token)
    
    print("\n3. Testing Get Content (with style):")
    get_content_ok = test_get_content(token)
    
    print("\n4. Testing Get Content (without auth - should fail):")
    no_auth_ok = test_get_content_without_auth()
    
    print("\n5. Testing Get Content (without setting style):")
    no_style_ok = test_get_content_without_style()
    
    print("\n" + "=" * 60)
    print("Test Results:")
    print(f"Authentication: {'✓' if token else '✗'}")
    print(f"Set Style: {'✓' if set_style_ok else '✗'}")
    print(f"Get Content (with style): {'✓' if get_content_ok else '✗'}")
    print(f"Get Content (no auth): {'✓' if no_auth_ok else '✗'}")
    print(f"Get Content (no style): {'✓' if no_style_ok else '✗'}")
    
    if all([token, set_style_ok, get_content_ok, no_auth_ok, no_style_ok]):
        print("\n🎉 All content endpoint tests passed!")
    else:
        print("\n❌ Some tests failed. Check the output above.")
