import requests
import pytest

class APIValidator:

    base_url = "https://jsonplaceholder.typicode.com"

    def get_url(self):
            response = requests.get(self.base_url + "/posts/")
            
            print("Status Code:", response.status_code)
            print(response.json())
            print("Response Time:", response.elapsed.total_seconds())
    
    
            if "id" in response.json():
                print("JSON Valid")
            return response

    def post_url(self):

        data = {
            "title": "Gokul",
            "body": "Learning API Testing",
            "userId": 1
        }

        response = requests.post(self.base_url + "/posts/",json=data)

        print("Status Code:", response.status_code)
        print(response.json())
        print("Response Time:", response.elapsed.total_seconds())


        if "id" in response.json():
            print("JSON added")
        return response

    def update_url(self):

        data = {
                 "title": "Gokul Updated",
                "body": "Learning PUT API",
                "userId": 1
                }
        
        response = requests.put(self.base_url + "/posts/1",json=data)

        print("Status Code:", response.status_code)
        print(response.json())
        print("Response Time:", response.elapsed.total_seconds())


        if "id" in response.json():
            print("JSON updated")
        return response

    def delete_url(self):

        response = requests.delete(self.base_url + "/posts/1")
        
        print("Status Code:", response.status_code)
        print(response.json())
        print("Response Time:", response.elapsed.total_seconds())


        if "id" not in response.json():
            print("JSON deleted")
        return response

obj = APIValidator()

def test_get():
    response = obj.get_url()
    assert response.status_code == 200
    # assert "id" in response.json()
    print("Response from get : Passed")

def test_post():
    response = obj.post_url()
    assert response.status_code == 201
    print("Response from post : Passed")
def test_update():
    response = obj.update_url()
    assert response.status_code == 200
    print("Response from put : Passed")
def test_delete():
    response = obj.delete_url()
    assert response.status_code == 200
    print("Response from delete : Passed")

