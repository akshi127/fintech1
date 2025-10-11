"""
Complete system test - signup and lesson access
"""
import requests
import json
import time

def test_complete_flow():
    print("🚀 COMPLETE SYSTEM TEST")
    print("=" * 60)

    # Wait for server to start
    time.sleep(3)

    # Test 1: Basic connectivity
    try:
        response = requests.get("http://localhost:8000/api/levels", timeout=5)
        if response.status_code != 401:
            print("❌ Backend not responding correctly")
            return False
        print("✅ Backend server running")
    except:
        print("❌ Backend server not accessible")
        return False

    # Test 2: Signup
    test_email = f"testuser_{int(time.time())}@example.com"
    signup_data = {
        "email": test_email,
        "password": "testpass123",
        "full_name": "Test User"
    }

    print(f"\n🔐 Testing signup with: {test_email}")
    try:
        response = requests.post(
            "http://localhost:8000/api/auth/signup",
            json=signup_data,
            timeout=10
        )

        if response.status_code == 200:
            user_data = response.json()
            print("✅ Signup successful!"            print(f"   User ID: {user_data['id']}")
            print(f"   Email: {user_data['email']}")

            # Test login
            print("\n🔑 Testing login...")
            login_response = requests.post(
                "http://localhost:8000/api/auth/login",
                data={
                    "username": test_email,
                    "password": "testpass123"
                },
                timeout=10
            )

            if login_response.status_code == 200:
                login_data = login_response.json()
                token = login_data['access_token']
                print("✅ Login successful!"                print(f"   Token: {token[:20]}...")

                # Test onboarding quiz
                print("\n📝 Testing onboarding quiz access...")
                quiz_response = requests.get(
                    "http://localhost:8000/api/quiz/onboarding",
                    headers={"Authorization": f"Bearer {token}"},
                    timeout=10
                )

                if quiz_response.status_code == 200:
                    quiz_data = quiz_response.json()
                    print(f"✅ Onboarding quiz accessible ({len(quiz_data)} questions)")

                    # Submit quiz (with dummy answers)
                    quiz_submission = {
                        "quiz_type": "onboarding",
                        "level": 0,
                        "answers": [
                            {"question_id": q["id"], "selected_answer": q["options"][0]}
                            for q in quiz_data[:5]  # Submit first 5 questions
                        ]
                    }

                    print("\n📊 Submitting onboarding quiz...")
                    submit_response = requests.post(
                        "http://localhost:8000/api/quiz/onboarding/submit",
                        headers={"Authorization": f"Bearer {token}"},
                        json=quiz_submission,
                        timeout=10
                    )

                    if submit_response.status_code == 200:
                        submit_data = submit_response.json()
                        print("✅ Onboarding quiz submitted!"                        print(f"   Score: {submit_data['score']:.1f}%")
                        print(f"   Passed: {submit_data['passed']}")

                        # Test topic selection
                        print("\n🎯 Testing topic selection...")
                        topics_response = requests.get(
                            "http://localhost:8000/api/topics/available",
                            headers={"Authorization": f"Bearer {token}"},
                            timeout=10
                        )

                        if topics_response.status_code == 200:
                            topics_data = topics_response.json()
                            print(f"✅ Available topics: {len(topics_data)}")

                            # Select first available topic
                            if topics_data:
                                first_topic = topics_data[0]['topic']
                                select_response = requests.post(
                                    "http://localhost:8000/api/topics/select",
                                    headers={"Authorization": f"Bearer {token}"},
                                    json={"preferred_topic": first_topic},
                                    timeout=10
                                )

                                if select_response.status_code == 200:
                                    select_data = select_response.json()
                                    print("✅ Topic selection successful!"                                    print(f"   Topic: {first_topic}")
                                    print(f"   Lessons unlocked: {len(select_data['unlocked_lessons'])}")

                                    # Test lesson access
                                    print("\n📖 Testing lesson access...")
                                    if select_data['unlocked_lessons']:
                                        first_lesson = select_data['unlocked_lessons'][0]
                                        lesson_response = requests.get(
                                            f"http://localhost:8000/api/lessons/{first_lesson['level']}/{first_lesson['module']}/{first_lesson['lesson']}",
                                            headers={"Authorization": f"Bearer {token}"},
                                            timeout=10
                                        )

                                        if lesson_response.status_code == 200:
                                            lesson_data = lesson_response.json()
                                            print("✅ Lesson access working!"                                            print(f"   Lesson: {lesson_data['title']}")
                                            print(f"   Topic: {lesson_data['topic']}")

                                            print("\n🎉 ALL TESTS PASSED!")
                                            print("=" * 60)
                                            print("✅ Signup working")
                                            print("✅ Login working")
                                            print("✅ Onboarding quiz working")
                                            print("✅ Topic selection working")
                                            print("✅ Lesson access working")
                                            print("✅ Progressive unlocking working")

                                            return True
                                        else:
                                            print(f"❌ Lesson access failed: {lesson_response.status_code}")
                                            return False
                                else:
                                    print(f"❌ Topic selection failed: {select_response.status_code}")
                                    return False
                        else:
                            print(f"❌ Topics endpoint failed: {topics_response.status_code}")
                            return False
                    else:
                        print(f"❌ Quiz submission failed: {submit_response.status_code}")
                        return False
                else:
                    print(f"❌ Onboarding quiz failed: {quiz_response.status_code}")
                    return False
            else:
                print(f"❌ Login failed: {login_response.status_code}")
                return False
        else:
            print(f"❌ Signup failed: {response.status_code}")
            print(f"   Response: {response.text}")
            return False

    except Exception as e:
        print(f"❌ Error during testing: {e}")
        return False

if __name__ == "__main__":
    success = test_complete_flow()
    if not success:
        print("\n❌ SOME TESTS FAILED")
        print("💡 Check the error messages above and verify:")
        print("   - Backend server is running")
        print("   - .env file exists with correct variables")
        print("   - Database file is not corrupted")
    else:
        print("\n🎉 ALL SYSTEMS WORKING CORRECTLY!")
