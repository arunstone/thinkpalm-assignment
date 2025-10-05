import requests
import pytest
import os
import allure

def save_response(response, filename):
    with open(filename, "w", encoding="utf-8") as f:
        f.write(response.text)

@allure.step("GET /get")
def test_get(base_url, faker_instance, request):
    params = {"name": faker_instance.name(), "email": faker_instance.email()}
    response = requests.get(f"{base_url}/get", params=params)
    assert response.status_code == 200

    filename = os.path.join(request.config.screenshot_dir, "get_response.txt")
    save_response(response, filename)

@allure.step("POST /post")
def test_post(base_url, faker_instance, request):
    data = {"username": faker_instance.user_name(), "password": faker_instance.password()}
    response = requests.post(f"{base_url}/post", data=data)
    assert response.status_code == 200

    filename = os.path.join(request.config.screenshot_dir, "post_response.txt")
    save_response(response, filename)

@allure.step("PUT /put")
def test_put(base_url, faker_instance, request):
    data = {"key": faker_instance.word()}
    response = requests.put(f"{base_url}/put", data=data)
    assert response.status_code == 200

    filename = os.path.join(request.config.screenshot_dir, "put_response.txt")
    save_response(response, filename)

@allure.step("DELETE /delete")
def test_delete(base_url, request):
    response = requests.delete(f"{base_url}/delete")
    assert response.status_code == 200

    filename = os.path.join(request.config.screenshot_dir, "delete_response.txt")
    save_response(response, filename)
