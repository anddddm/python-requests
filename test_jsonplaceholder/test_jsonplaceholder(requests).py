import requests
import pytest
url='https://jsonplaceholder.typicode.com'

def test_status_code_and_list():
    response=requests.get(f'{url}/posts')
    assert response.status_code==200 #проверка что статус-код=200
    posts = response.json()
    assert isinstance(posts, list) #проверка что мы получили список
    assert len(posts) == 100 #проверка что в списке 100 постов

def test_one_post():
    response=requests.get(f'{url}/posts/1')
    assert response.status_code==200 #проверка что статус-код=200
    response_data = response.json()
    assert isinstance(response_data, dict) #проверка что ответ является словарем
    assert 'id' in response_data #проверка что ключ id есть в ответе
    assert 'title' in response_data #проверка что ключ title есть в ответе
    assert 'body' in response_data #проверка что ключ body есть в ответе
    assert 'userId' in response_data #проверка что ключ userId есть в ответе
    assert response_data ['id'] == 1 #проверка что ключ id=1

def test_new_post():
    new_post_data = {"title": "Тестовый пост","body": "Содержимое", "userId": 1}
    response=requests.post(f'{url}/posts',  headers={"Content-Type": "application/json; charset=UTF-8"}, 
    json=new_post_data)
    assert response.status_code==201 #проверка что статус-код=201 (Created)
    assert 'id' in response.json() #проверка что ключ id есть в ответе
    assert isinstance(response.json()['id'], int) #проверка что id - целое число
    assert response.json()['title'] == new_post_data['title']  #проверка что title совпадает с отправленным значением
    assert response.json()['body'] == new_post_data['body']  #проверка что body совпадает с отправленным значением
    assert response.json()['userId'] == new_post_data['userId']  #проверка что userId совпадает с отправленным значением

def test_put():
    updated_data = {"title": "Тестовый пост обновлено","body": "Содержимое обновлено", "userId": 1}
    response=requests.put(f'{url}/posts/1',  headers={"Content-Type": "application/json; charset=UTF-8"}, 
    json=updated_data)
    assert response.status_code==200 #проверка что статус-код=200 
    assert response.json()['title'] ==  updated_data['title']  #проверка что title совпадает с отправленным значением
    assert response.json()['body'] ==  updated_data['body']  #проверка что body совпадает с отправленным значением
    assert response.json()['userId'] ==  updated_data['userId']  #проверка что userId совпадает с отправленным значением

def test_delete():
    response=requests.get(f'{url}/posts/1')
    assert response.status_code==200 #проверка что статус-код=200 