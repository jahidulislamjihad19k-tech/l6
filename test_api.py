#!/usr/bin/env python3
"""
Test script for Bot API
Tests all endpoints and displays results
"""

import requests
import json
import time
from colorama import init, Fore, Style

# Initialize colorama for colored output
init(autoreset=True)

API_URL = "http://localhost:5000"

def print_header(text):
    """Print colored header"""
    print(f"\n{Fore.CYAN}{'='*60}")
    print(f"{Fore.YELLOW}{text}")
    print(f"{Fore.CYAN}{'='*60}\n")

def print_success(text):
    """Print success message"""
    print(f"{Fore.GREEN}✓ {text}")

def print_error(text):
    """Print error message"""
    print(f"{Fore.RED}✗ {text}")

def print_info(text):
    """Print info message"""
    print(f"{Fore.BLUE}ℹ {text}")

def print_response(response):
    """Print formatted JSON response"""
    try:
        data = response.json()
        print(f"{Fore.WHITE}{json.dumps(data, indent=2)}")
    except:
        print(f"{Fore.WHITE}{response.text}")

def test_api_home():
    """Test API home endpoint"""
    print_header("TEST 1: API Home")
    try:
        response = requests.get(f"{API_URL}/")
        if response.status_code == 200:
            print_success("API is online!")
            print_response(response)
            return True
        else:
            print_error(f"API returned status code: {response.status_code}")
            return False
    except Exception as e:
        print_error(f"Cannot connect to API: {e}")
        print_info("Make sure bot_api.py is running!")
        return False

def test_help_endpoint():
    """Test help endpoint"""
    print_header("TEST 2: Help Endpoint")
    try:
        response = requests.get(f"{API_URL}/help")
        if response.status_code == 200:
            print_success("Help endpoint working!")
            print_response(response)
            return True
        else:
            print_error(f"Help endpoint failed: {response.status_code}")
            return False
    except Exception as e:
        print_error(f"Error: {e}")
        return False

def test_start_bot():
    """Test start bot endpoint"""
    print_header("TEST 3: Start Bot")
    team_code = "123456"
    print_info(f"Starting bot with team code: {team_code}")
    
    try:
        response = requests.post(
            f"{API_URL}/lvlteamcode",
            json={"team_code": team_code},
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 200:
            print_success("Bot started successfully!")
            print_response(response)
            return True
        elif response.status_code == 409:
            print_info("Bot already running (expected if running)")
            print_response(response)
            return True
        else:
            print_error(f"Start bot failed: {response.status_code}")
            print_response(response)
            return False
    except Exception as e:
        print_error(f"Error: {e}")
        return False

def test_status_endpoint():
    """Test status endpoint"""
    print_header("TEST 4: Status Endpoint")
    try:
        response = requests.get(f"{API_URL}/status")
        if response.status_code == 200:
            print_success("Status endpoint working!")
            print_response(response)
            return True
        else:
            print_error(f"Status endpoint failed: {response.status_code}")
            return False
    except Exception as e:
        print_error(f"Error: {e}")
        return False

def test_stop_bot():
    """Test stop bot endpoint"""
    print_header("TEST 5: Stop Bot")
    try:
        response = requests.post(f"{API_URL}/stop")
        
        if response.status_code == 200:
            print_success("Bot stopped successfully!")
            print_response(response)
            return True
        elif response.status_code == 400:
            print_info("No bot running (expected if not started)")
            print_response(response)
            return True
        else:
            print_error(f"Stop bot failed: {response.status_code}")
            print_response(response)
            return False
    except Exception as e:
        print_error(f"Error: {e}")
        return False

def test_invalid_team_code():
    """Test with invalid team code"""
    print_header("TEST 6: Invalid Team Code (Should Fail)")
    try:
        response = requests.post(
            f"{API_URL}/lvlteamcode",
            json={"team_code": "abc123"},  # Invalid: contains letters
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 400:
            print_success("Validation working! Invalid team code rejected.")
            print_response(response)
            return True
        else:
            print_error("Validation failed! Invalid team code accepted.")
            return False
    except Exception as e:
        print_error(f"Error: {e}")
        return False

def test_missing_team_code():
    """Test with missing team code"""
    print_header("TEST 7: Missing Team Code (Should Fail)")
    try:
        response = requests.post(
            f"{API_URL}/lvlteamcode",
            json={},  # Empty body
            headers={"Content-Type": "application/json"}
        )
        
        if response.status_code == 400:
            print_success("Validation working! Missing team code rejected.")
            print_response(response)
            return True
        else:
            print_error("Validation failed! Missing team code accepted.")
            return False
    except Exception as e:
        print_error(f"Error: {e}")
        return False

def run_all_tests():
    """Run all tests"""
    print(f"\n{Fore.MAGENTA}{'='*60}")
    print(f"{Fore.MAGENTA}🧪 EVILARMYGAMERS Bot API Test Suite")
    print(f"{Fore.MAGENTA}{'='*60}\n")
    
    tests = [
        ("API Home", test_api_home),
        ("Help Endpoint", test_help_endpoint),
        ("Start Bot", test_start_bot),
        ("Status Check", test_status_endpoint),
        ("Stop Bot", test_stop_bot),
        ("Invalid Team Code", test_invalid_team_code),
        ("Missing Team Code", test_missing_team_code),
    ]
    
    results = []
    
    for test_name, test_func in tests:
        result = test_func()
        results.append((test_name, result))
        time.sleep(0.5)  # Small delay between tests
    
    # Print summary
    print_header("TEST SUMMARY")
    passed = sum(1 for _, result in results if result)
    total = len(results)
    
    for test_name, result in results:
        if result:
            print_success(f"{test_name}")
        else:
            print_error(f"{test_name}")
    
    print(f"\n{Fore.CYAN}{'='*60}")
    if passed == total:
        print(f"{Fore.GREEN}✓ All tests passed! ({passed}/{total})")
    else:
        print(f"{Fore.YELLOW}⚠ Some tests failed ({passed}/{total})")
    print(f"{Fore.CYAN}{'='*60}\n")

if __name__ == "__main__":
    try:
        run_all_tests()
    except KeyboardInterrupt:
        print(f"\n\n{Fore.YELLOW}Tests interrupted by user")
    except Exception as e:
        print(f"\n{Fore.RED}Unexpected error: {e}")
