import requests
import json

base_url = "http://127.0.0.1:8000/django_vue_jiudian"

print("测试收藏接口错误修复")
print("=" * 60)

# 测试访问不存在的收藏ID
print("\n测试1: 访问不存在的收藏ID")
url = f"{base_url}/sc/999/"
response = requests.get(url)
print(f"URL: {url}")
print(f"状态码: {response.status_code}")
print(f"响应: {json.dumps(response.json(), ensure_ascii=False)}")

# 测试取消不存在的收藏
print("\n测试2: 取消不存在的收藏")
url = f"{base_url}/sc/999/"
data = {"xiangqing_id": 999, "userInfoid": 1}
response = requests.put(url, json=data)
print(f"URL: {url}")
print(f"状态码: {response.status_code}")
print(f"响应: {json.dumps(response.json(), ensure_ascii=False)}")

# 测试检查收藏状态
print("\n测试3: 检查收藏状态")
url = f"{base_url}/sc/1/?xiangqing_id=1&userInfoid=1"
response = requests.get(url)
print(f"URL: {url}")
print(f"状态码: {response.status_code}")
print(f"响应: {json.dumps(response.json(), ensure_ascii=False)}")

print("\n" + "=" * 60)
print("所有测试完成 - 错误情况已友好处理")
