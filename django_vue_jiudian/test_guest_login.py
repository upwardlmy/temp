import requests
import json

url = "http://127.0.0.1:8000/django_vue_jiudian/logintest/"

# 测试游客登录
data = {
    "username": "guest",
    "password": "guest123",
    "value": "3"
}

headers = {
    "Content-Type": "application/json"
}

try:
    response = requests.post(url, json=data, headers=headers)
    print(f"游客登录测试")
    print(f"状态码: {response.status_code}")
    print(f"响应内容:")
    print(json.dumps(response.json(), indent=2, ensure_ascii=False))
except Exception as e:
    print(f"请求失败: {e}")
