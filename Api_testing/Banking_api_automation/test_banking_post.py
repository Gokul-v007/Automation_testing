import requests

url = "http://127.0.0.1:5001/api/beneficiaries"

headers = {
    "Authorization": "Bearer demo-token-123"
}

payload = {
    "name": "Gokul",
    "account_number": "1234567890"
}

response = requests.post(url, headers=headers, json=payload)

print("Status Code:", response.status_code)
print("Response:", response.text)

if response.status_code == 201:
    data = response.json()

    print("Beneficiary ID:", data["id"])
    print("Name:", data["name"])
    print("Account Number:", data["account_number"])

    assert data["name"] == "Gokul"
    assert data["account_number"] == "1234567890"

    print("ADD BENEFICIARY API TEST PASSED")
else:
    print("ADD BENEFICIARY API TEST FAILED")