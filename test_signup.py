"""
Test the signup functionality
"""
import requests
import json

def test_signup():
    print("🔍 TESTING SIGNUP FUNCTIONALITY")
    print("=" * 50)

    # Test data
    test_user = {
        "email": f"testuser_{int(__import__('time').time())}@example.com",
        "password": "testpassword123",
        "full_name": "Test User"
    }

    try:
        print(f"Testing signup with: {test_user['email']}")

        # Make signup request
        response = requests.post(
            "http://localhost:8000/api/auth/signup",
            json=test_user,
            timeout=10
        )

        print(f"Status Code: {response.status_code}")

        if response.status_code == 200:
            data = response.json()
            print("✅ Signup successful!"            print(f"   User ID: {data['id']}")
            print(f"   Email: {data['email']}")
            print(f"   Name: {data.get('full_name', 'N/A')}")

            # Test login with the new user
            print("\n🔑 Testing login...")
            login_response = requests.post(
                "http://localhost:8000/api/auth/login",
                data={
                    "username": test_user["email"],
                    "password": test_user["password"]
                },
                timeout=10
            )

            if login_response.status_code == 200:
                login_data = login_response.json()
                print("✅ Login successful!"                print(f"   Token received: {login_data['token_type']} {login_data['access_token'][:20]}...")

                # Test getting current user
                user_response = requests.get(
                    "http://localhost:8000/api/auth/me",
                    headers={"Authorization": f"Bearer {login_data['access_token']}"},
                    timeout=10
                )

                if user_response.status_code == 200:
                    user_data = user_response.json()
                    print("✅ Current user endpoint working!"                    print(f"   User: {user_data['email']}")
                else:
                    print(f"❌ Current user endpoint failed: {user_response.status_code}")
            else:
                print(f"❌ Login failed: {login_response.status_code}")
                print(f"   Response: {login_response.text}")

        elif response.status_code == 400:
            data = response.json()
            print(f"❌ Signup failed: {data.get('detail', 'Unknown error')}")
            print("💡 This might be expected if user already exists")

        else:
            print(f"❌ Unexpected error: {response.status_code}")
            print(f"   Response: {response.text}")

    except requests.exceptions.ConnectionError:
        print("❌ Cannot connect to backend server")
        print("💡 Make sure backend is running:")
        print("   cd c:\\Users\\akshi\\fintech1\\backend")
        print("   .\\venv\\Scripts\\python.exe -m uvicorn main:app --reload --host 0.0.0.0 --port 8000")
    except Exception as e:
        print(f"❌ Error: {e}")

    print("\n" + "=" * 50)

if __name__ == "__main__":
    test_signup()
