import requests
import time

BASE_URL = "http://127.0.0.1:5001"

def test_homepage():
    print(f"Testing Homepage ({BASE_URL}/)...")
    try:
        response = requests.get(f"{BASE_URL}/")
        if response.status_code == 200 and "Un-Search" in response.text:
            print("✅ Homepage is up and running.")
        else:
            print(f"❌ Homepage failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Connection error: {e}")

def test_search():
    query = "How to build a rocket"
    print(f"Testing Search ({BASE_URL}/search?q={query})...")
    start = time.time()
    try:
        response = requests.get(f"{BASE_URL}/search", params={"q": query})
        duration = time.time() - start
        
        if response.status_code == 200:
            data = response.json()
            if "result" in data:
                print(f"✅ Search successful. Result: '{data['result']}'")
                print(f"⏱️  Artificial Latency: {duration:.2f}s (nice and slow!)")
            else:
                print("❌ Search response missing 'result' field.")
        else:
            print(f"❌ Search failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Connection error: {e}")

def test_lucky():
    print(f"Testing I'm Feeling Unlucky ({BASE_URL}/lucky)...")
    try:
        response = requests.get(f"{BASE_URL}/lucky", stream=True)
        if response.status_code == 200:
            content_length = len(response.content)
            print(f"✅ Download started. Size: {content_length} bytes.")
        else:
            print(f"❌ Lucky failed: {response.status_code}")
    except Exception as e:
        print(f"❌ Connection error: {e}")

if __name__ == "__main__":
    time.sleep(2) # Give Flask a moment to ensure it's fully up if just started
    test_homepage()
    print("-" * 20)
    test_search()
    print("-" * 20)
    test_lucky()
