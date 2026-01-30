import requests
import json
from jsonschema import validate

# Для простоты используем дефолтный URL
BASE_URL = "https://jsonplaceholder.typicode.com"

# Загружаем схему
with open("schemas/post_schema.json") as f:
    POST_SCHEMA = json.load(f)

import pytest

@pytest.mark.api
def test_get_all_posts():
    response = requests.get(f"{BASE_URL}/posts")
    assert response.status_code == 200
    posts = response.json()
    # проверяем первый пост
    assert "userId" in posts[0]
    assert "id" in posts[0]
    assert "title" in posts[0]
    assert "body" in posts[0]
    # проверяем JSON-схему
    validate(instance=posts[0], schema=POST_SCHEMA)

@pytest.mark.api
@pytest.mark.smoke
def test_get_single_post():
    response = requests.get(f"{BASE_URL}/posts/1")
    assert response.status_code == 200
    post = response.json()
    # проверка полей
    for field in ["userId", "id", "title", "body"]:
        assert field in post
    validate(instance=post, schema=POST_SCHEMA)

@pytest.mark.api
def test_get_posts_by_user():
    response = requests.get(f"{BASE_URL}/posts", params={"userId": 1})
    assert response.status_code == 200
    posts = response.json()
    for post in posts:
        # проверка JSON-схемы каждого поста
        validate(instance=post, schema=POST_SCHEMA)
        assert post["userId"] == 1
