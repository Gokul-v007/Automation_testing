
import requests

headers = {
    "Authorization": "Bearer demo-token-123",
    "Content-Type": "application/json"
}

get_url = "http://127.0.0.1:5001/api/accounts/101/balance"

get_response = requests.get(get_url, headers=headers)

print("\nGET API")
print("Status Code:", get_response.status_code)
print("Response:", get_response.text)

if get_response.status_code == 200:
    data = get_response.json()
    assert data["balance"] == 50000
    print("GET API TEST PASSED")
else:
    print("GET API TEST FAILED")

