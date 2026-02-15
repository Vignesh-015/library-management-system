import requests
import json
import time

BASE_URL = "http://127.0.0.1:5000"

def test_home():
    print("Testing Home Page...")
    try:
        response = requests.get(BASE_URL)
        if response.status_code == 200:
            print("✅ Home page is accessible.")
        else:
            print(f"❌ Home page returned status code: {response.status_code}")
    except Exception as e:
        print(f"❌ Failed to connect to home page: {e}")

def test_query(query, expected_title=None):
    print(f"\nTesting Query: '{query}'...")
    headers = {'Content-Type': 'application/json'}
    data = {'query': query}
    
    try:
        response = requests.post(f"{BASE_URL}/api/query", headers=headers, json=data)
        if response.status_code == 200:
            result = response.json()
            print("✅ Query successful.")
            print(f"   Answer: {result.get('answer')}")
            
            books = result.get('results', [])
            if books:
                top_book = books[0]['title']
                print(f"   Top Result: {top_book}")
                if expected_title and expected_title not in [b['title'] for b in books]:
                     print(f"❌ Expected '{expected_title}' but found {[b['title'] for b in books]}")
                elif expected_title:
                     print(f"✅ Found expected book: {expected_title}")
            else:
                print("   No results found.")
        else:
            print(f"❌ Query failed with status code: {response.status_code}")
            print(response.text)
    except Exception as e:
        print(f"❌ Failed to perform query: {e}")

def test_add_book():
    print("\nTesting Add Book...")
    new_book = {
        "title": "The Art of War",
        "author": "Sun Tzu",
        "description": "An ancient Chinese military treatise dating from the Late Spring and Autumn Period. The work, which is attributed to the ancient Chinese military strategist Sun Tzu, is composed of 13 chapters."
    }
    
    headers = {'Content-Type': 'application/json'}
    try:
        # Add the book
        response = requests.post(f"{BASE_URL}/api/add", headers=headers, json=new_book)
        if response.status_code == 200:
            print("✅ Book added successfully.")
        else:
            print(f"❌ Failed to add book. Status: {response.status_code}")
            print(response.text)
            return

        # Verify it can be found
        time.sleep(1) # Give it a moment (though it should be instant)
        test_query("ancient chinese strategy", expected_title="The Art of War")
        
    except Exception as e:
        print(f"❌ Failed to add book test: {e}")

if __name__ == "__main__":
    test_home()
    test_query("software craftsmanship", expected_title="Clean Code")
    test_add_book()
