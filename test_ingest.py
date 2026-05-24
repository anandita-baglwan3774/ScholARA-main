import requests
import time

print('=== Waiting for server ===')
for _ in range(30):
    try:
        r = requests.get('http://localhost:8000/health')
        if r.status_code == 200: break
    except: pass
    time.sleep(1)

r = requests.post('http://localhost:8000/auth/login', json={'email': 'test@example.com', 'password': 'test123456'})
token = r.json()['access_token']

print('=== Uploading File ===')
with open('test_upload.txt', 'w') as f: f.write('This is a test document with some words to parse and chunk up into smaller pieces for machine learning embedding.')
headers = {'Authorization': f'Bearer {token}'}
r2 = requests.post('http://localhost:8000/documents/upload', files={'file': open('test_upload.txt', 'rb')}, headers=headers)
doc_id = r2.json()['id']

print('=== Waiting for processing ===')
for _ in range(15):
    time.sleep(1)
    r3 = requests.get('http://localhost:8000/documents/', headers=headers)
    docs = r3.json()
    for d in docs:
        if d['id'] == doc_id:
            print(f"Status: {d['status']}, Error: {d.get('error_message')}")
            if d['status'] in ['ready', 'error']:
                exit(0)
