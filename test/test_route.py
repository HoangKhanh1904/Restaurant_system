import sys
sys.path.insert(0, 'c:\\Restaurant_system')

from api.main import app

# Test using Flask test client
with app.test_client() as client:
    response = client.get('/')
    print('Test Client Status:', response.status_code)
    print('Content-Type:', response.content_type)
    if response.status_code == 200:
        print('✅ SUCCESS with test client!')
        content = response.get_data(as_text=True)
        print('Content preview:', content[:200])
    else:
        print('❌ Status:', response.status_code)
        print('Response:', response.get_data(as_text=True)[:200])
