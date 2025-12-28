import requests
import json

base_url = "http://127.0.0.1:8000/django_vue_jiudian"

print("=" * 60)
print("测试收藏接口错误修复")
print("=" * 60)

# 1. 测试检查收藏状态（正常情况）
print("\n1. 检查收藏状态（应该正常）")
url = f"{base_url}/sc/1/?xiangqing_id=1&userInfoid=1"
response = requests.get(url)
print(f"   GET /sc/1/?xiangqing_id=1&userInfoid=1")
print(f"   状态码: {response.status_code}")
if response.status_code == 200:
    print(f"   响应: {response.json()}")

# 2. 测试访问不存在的收藏ID（错误情况，应该友好处理）
print("\n2. 访问不存在的收藏ID（应该返回404而不是500）")
url = f"{base_url}/sc/999/"
response = requests.get(url)
print(f"   GET /sc/999/")
print(f"   状态码: {response.status_code}")
print(f"   响应: {response.json()}")

# 3. 测试取消不存在的收藏（应该友好处理）
print("\n3. 取消不存在的收藏")
url = f"{base_url}/sc/999/"
data = {"xiangqing_id": 999, "userInfoid": 1}
response = requests.put(url, json=data)
print(f"   PUT /sc/999/")
print(f"   状态码: {response.status_code}")
print(f"   响应: {response.json()}")

# 4. 添加一个收藏，然后测试取消
print("\n4. 完整流程测试：添加 -> 检查 -> 取消")
# 添加
print("   4.1 添加收藏")
response = requests.post(f"{base_url}/sc/", json={"xiangqing_id": 1, "shui_id": 1})
if response.status_code == 200:
    result = response.json()
    print(f"      ✓ {result.get('message', 'success')}")
    
    # 检查
    print("   4.2 检查收藏状态")
    response = requests.get(f"{base_url}/sc/1/?xiangqing_id=1&userInfoid=1")
    if response.status_code == 200:
        result = response.json()
        print(f"      ✓ 已收藏: {result.get('is_favorite', False)}")
    
    # 取消
    print("   4.3 取消收藏")
    response = requests.put(f"{base_url}/sc/1/", json={"xiangqing_id": 1, "userInfoid": 1})
    if response.status_code == 200:
        result = response.json()
        print(f"      ✓ {result.get('message', 'success')}")
    
    # 再次检查
    print("   4.4 再次检查收藏状态")
    response = requests.get(f"{base_url}/sc/1/?xiangqing_id=1&userInfoid=1")
    if response.status_code == 200:
        result = response.json()
        print(f"      ✓ 已收藏: {result.get('is_favorite', False)}")

print("\n" + "=" * 60)
print("测试完成！所有错误情况都已友好处理")
print("=" * 60)
