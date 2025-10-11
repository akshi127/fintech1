"""
Quick test to verify backend fixes are working
"""
import requests
import time

def test_backend():
    print("🔍 TESTING BACKEND STATUS...")
    print("=" * 50)

    # Wait a moment for server to start
    time.sleep(3)

    try:
        # Test basic connectivity
        response = requests.get("http://localhost:8000/api/levels", timeout=5)
        print(f"✅ Backend Status: {response.status_code}")

        if response.status_code == 401:
            print("✅ Backend is running (401 = authentication required)")
            print("✅ Server is responding correctly")
            return True
        else:
            print(f"❌ Unexpected status: {response.status_code}")
            return False

    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to backend server")
        print("💡 Make sure backend is running:")
        print("   cd c:\\Users\\akshi\\fintech1\\backend")
        print("   .\\venv\\Scripts\\python.exe -m uvicorn main:app --reload --host 0.0.0.0 --port 8000")
        return False
    except Exception as e:
        print(f"❌ Error: {e}")
        return False

if __name__ == "__main__":
    test_backend()
