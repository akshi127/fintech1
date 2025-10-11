"""
Quick backend test
"""
import requests
import time

def test_backend():
    print("🔍 TESTING BACKEND...")
    time.sleep(3)  # Wait for server to start

    try:
        response = requests.get("http://localhost:8000/", timeout=5)
        if response.status_code == 200:
            print("✅ Backend server running")
            print(f"   Response: {response.json()}")
            return True
        else:
            print(f"❌ Backend error: {response.status_code}")
            return False
    except:
        print("❌ Backend not accessible")
        print("💡 Try: cd backend && python -m uvicorn main:app --reload --host 0.0.0.0 --port 8000")
        return False

if __name__ == "__main__":
    test_backend()
