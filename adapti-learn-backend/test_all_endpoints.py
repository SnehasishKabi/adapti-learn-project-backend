#!/usr/bin/env python3
"""
Comprehensive test script for all AdaptiLearn Backend endpoints
"""
import requests
import json

BASE_URL = "http://localhost:8000"

def test_health():
    """Test health endpoint"""
    try:
        response = requests.get(f"{BASE_URL}/health")
        print(f"Health Status: {response.status_code}")
        print(f"Health Response: {response.json()}")
        return response.status_code == 200
    except Exception as e:
        print(f"Health Error: {e}")
        return False

def test_register_and_login():
    """Register a user and login to get token"""
    # Register
    register_data = {
        "username": "testuser_all",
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
        "username": "testuser_all",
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
        "style": "Visual"
    }
    
    try:
        response = requests.post(url, json=data, headers=headers)
        print(f"Set Style Status: {response.status_code}")
        print(f"Set Style Response: {response.json()}")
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
        print(f"Get Style Response: {response.json()}")
        return response.status_code == 200
    except Exception as e:
        print(f"Get Style Error: {e}")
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
        print(f"Get Content Response: {response.json()}")
        return response.status_code == 200
    except Exception as e:
        print(f"Get Content Error: {e}")
        return False

def test_chatbot(token):
    """Test chatbot endpoint"""
    url = f"{BASE_URL}/chatbot"
    headers = {
        "Authorization": f"Bearer {token}",
        "Content-Type": "application/json"
    }
    data = {
        "question": "What is machine learning?"
    }
    
    try:
        response = requests.post(url, json=data, headers=headers)
        print(f"Chatbot Status: {response.status_code}")
        print(f"Chatbot Response: {response.json()}")
        return response.status_code == 200
    except Exception as e:
        print(f"Chatbot Error: {e}")
        return False

def test_endpoints_without_auth():
    """Test all endpoints without authentication (should fail)"""
    endpoints = [
        ("/set_style", "POST", {"style": "Visual"}),
        ("/get_style", "GET", None),
        ("/get_content", "GET", None),
        ("/chatbot", "POST", {"question": "Hello"})
    ]
    
    results = []
    for endpoint, method, data in endpoints:
        url = f"{BASE_URL}{endpoint}"
        try:
            if method == "POST":
                response = requests.post(url, json=data)
            else:
                response = requests.get(url)
            
            print(f"{endpoint} (no auth) Status: {response.status_code}")
            print(f"{endpoint} (no auth) Response: {response.text}")
            # Should be 401 or 403 (unauthorized)
            results.append(response.status_code in [401, 403])
        except Exception as e:
            print(f"{endpoint} (no auth) Error: {e}")
            results.append(False)
    
    return all(results)

if __name__ == "__main__":
    print("Testing All AdaptiLearn Backend Endpoints...")
    print("=" * 70)
    
    # Test health endpoint
    print("\n1. Testing Health Endpoint:")
    health_ok = test_health()
    
    # Test authentication
    print("\n2. Testing Authentication (Register + Login):")
    token = test_register_and_login()
    
    if not token:
        print("❌ Authentication failed. Cannot test protected endpoints.")
        exit(1)
    
    print(f"\n✅ Got token: {token[:20]}...")
    
    # Test all protected endpoints
    print("\n3. Testing Set Learning Style:")
    set_style_ok = test_set_style(token)
    
    print("\n4. Testing Get Learning Style:")
    get_style_ok = test_get_style(token)
    
    print("\n5. Testing Get Content:")
    get_content_ok = test_get_content(token)
    
    print("\n6. Testing Chatbot:")
    chatbot_ok = test_chatbot(token)
    
    print("\n7. Testing All Endpoints Without Authentication (should fail):")
    no_auth_ok = test_endpoints_without_auth()
    
    print("\n" + "=" * 70)
    print("FINAL TEST RESULTS:")
    print(f"Health: {'✓' if health_ok else '✗'}")
    print(f"Authentication: {'✓' if token else '✗'}")
    print(f"Set Style: {'✓' if set_style_ok else '✗'}")
    print(f"Get Style: {'✓' if get_style_ok else '✗'}")
    print(f"Get Content: {'✓' if get_content_ok else '✗'}")
    print(f"Chatbot: {'✓' if chatbot_ok else '✗'}")
    print(f"Security (no auth): {'✓' if no_auth_ok else '✗'}")
    
    all_tests = [health_ok, token, set_style_ok, get_style_ok, get_content_ok, chatbot_ok, no_auth_ok]
    
    if all(all_tests):
        print("\n🎉 ALL TESTS PASSED! Your AdaptiLearn backend is working perfectly!")
    else:
        print(f"\n❌ {sum(all_tests)}/{len(all_tests)} tests passed. Check the output above for details.")
