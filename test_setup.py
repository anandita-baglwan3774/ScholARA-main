import requests
import time

def test_api():
    print("Testing backend health...")
    for _ in range(10):
        try:
            res = requests.get("http://localhost:8000/health")
            if res.status_code == 200:
                print("Backend is UP:", res.json())
                break
        except Exception as e:
            pass
        time.sleep(2)
    else:
        print("Backend is NOT UP after 20 seconds.")
        return

    print("\nCreating test user...")
    res = requests.post("http://localhost:8000/auth/register", json={
        "username": "testuser",
        "email": "test@example.com",
        "password": "password123",
        "full_name": "Test User"
    })
    
    if res.status_code in [200, 201]:
        print("Test user created:", res.json())
    elif res.status_code == 400 and "already registered" in res.text:
        print("Test user already exists.")
    else:
        print("Failed to create user:", res.status_code, res.text)

if __name__ == "__main__":
    test_api()
