import requests
import json

base_url = "http://127.0.0.1:8000/django_vue_jiudian"

print("=" * 60)
print("测试收藏接口详细功能")
print("=" * 60)

# 1. 测试收藏列表
print("\n1. 测试收藏列表接口")
url = f"{base_url}/sc/?pageNum=1&pageSize=10"
response = requests.get(url)
print(f"   GET /sc/ -> {response.status_code}")
if response.status_code == 200:
    data = response.json()
    print(f"   收藏总数: {data.get('zs', 0)}")

# 2. 测试检查收藏状态
print("\n2. 测试检查收藏状态")
url = f"{base_url}/sc/1/?xiangqing_id=1&userInfoid=1"
response = requests.get(url)
print(f"   GET /sc/1/?xiangqing_id=1&userInfoid=1 -> {response.status_code}")
if response.status_code == 200:
    print(f"   响应: {response.json()}")

# 3. 测试添加收藏
print("\n3. 测试添加收藏")
url = f"{base_url}/sc/"
data = {"xiangqing_id": 1, "shui_id": 1}
response = requests.post(url, json=data)
print(f"   POST /sc/ -> {response.status_code}")
if response.status_code == 200:
    result = response.json()
    print(f"   响应: {result.get('message', 'success')}")

# 4. 测试取消收藏
print("\n4. 测试取消收藏")
url = f"{base_url}/sc/1/"
data = {"xiangqing_id": 1, "userInfoid": 1}
response = requests.put(url, json=data)
print(f"   PUT /sc/1/ -> {response.status_code}")
if response.status_code == 200:
    result = response.json()
    print(f"   响应: {result.get('message', 'success')}")

print("\n" + "=" * 60)
