"""
Test script to verify onboarding quiz endpoint
"""
import requests

# Test without authentication (should fail)
print("Testing onboarding quiz endpoint...")
print("=" * 50)

try:
    response = requests.get("http://localhost:8000/api/quiz/onboarding")
    print(f"Status Code: {response.status_code}")
    
    if response.status_code == 401:
        print("✓ Endpoint requires authentication (expected)")
    elif response.status_code == 200:
        data = response.json()
        print(f"✓ Endpoint works! Returned {len(data)} questions")
        if len(data) > 0:
            print(f"  First question: {data[0].get('question_text', 'N/A')}")
    else:
        print(f"✗ Unexpected status code: {response.status_code}")
        print(f"  Response: {response.text}")
        
except requests.exceptions.ConnectionError:
    print("✗ Cannot connect to backend server at http://localhost:8000")
    print("  Make sure the backend server is running")
except Exception as e:
    print(f"✗ Error: {e}")

print("=" * 50)
