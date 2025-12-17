import requests
import json

# 先登录获取 token
login_url = "http://127.0.0.1:8000/django_vue_jiudian/logintest/"
login_data = {
    "username": "admin",
    "password": "admin",
    "value": "1"
}

response = requests.post(login_url, json=login_data)
token = response.json()['data']['token']
print(f"获取到 token: {token[:50]}...")

# 使用 token 访问 gm 接口
gm_url = "http://127.0.0.1:8000/django_vue_jiudian/gm/?pageNum=1&pageSize=10"
headers = {
    "Authorization": f"Bearer {token}",
    "Content-Type": "application/json"
}

print("\n测试 /gm/ 接口（需要token）：")
try:
    response = requests.get(gm_url, headers=headers)
    print(f"状态码: {response.status_code}")
    print(f"响应: {response.text[:500]}")
except Exception as e:
    print(f"错误: {e}")

# 测试 /cs/ 接口
cs_url = "http://127.0.0.1:8000/django_vue_jiudian/cs/?pageNum=1&pageSize=10"
print("\n测试 /cs/ 接口（需要token）：")
try:
    response = requests.get(cs_url, headers=headers)
    print(f"状态码: {response.status_code}")
    print(f"响应: {response.text[:500]}")
except Exception as e:
    print(f"错误: {e}")
