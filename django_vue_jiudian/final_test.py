import requests
import json

base_url = "http://127.0.0.1:8000/django_vue_jiudian"

print("=" * 60)
print("最终测试 - 所有接口")
print("=" * 60)

# 1. 测试列表接口
list_endpoints = {
    '/jq/': '房源管理（后台）',
    '/jqysh/': '已审核房源（前台）',
    '/lb/': '轮播图',
    '/xtgl/': '推荐算法',
    '/fl/': '分类',
    '/dq/': '地区',
    '/cs/': '房东',
    '/gm/': '游客',
}

print("\n[列表接口]")
for endpoint, desc in list_endpoints.items():
    url = base_url + endpoint + '?pageNum=1&pageSize=10'
    try:
        response = requests.get(url, timeout=3)
        status = "OK" if response.status_code == 200 else f"ERROR {response.status_code}"
        print(f"  {desc:20s} -> {status}")
    except Exception as e:
        print(f"  {desc:20s} -> EXCEPTION: {str(e)[:50]}")

# 2. 测试详情接口
print("\n[详情接口]")
try:
    # 获取一个房源ID
    response = requests.get(f"{base_url}/jqysh/?pageNum=1&pageSize=1")
    if response.status_code == 200:
        data = response.json()
        if data['data']:
            room_id = data['data'][0]['id']
            detail_url = f"{base_url}/jq/{room_id}/"
            detail_response = requests.get(detail_url)
            status = "OK" if detail_response.status_code == 200 else f"ERROR {detail_response.status_code}"
            print(f"  房源详情 (ID={room_id}) -> {status}")
            if detail_response.status_code == 200:
                result = detail_response.json()
                print(f"    包含推荐房源: {len(result.get('data2', []))} 个")
except Exception as e:
    print(f"  房源详情 -> EXCEPTION: {str(e)[:50]}")

# 3. 测试图片访问
print("\n[图片访问]")
test_images = ['11.jpg', '66.jpg']
for img in test_images:
    url = f"http://127.0.0.1:8000/upimg/{img}"
    try:
        response = requests.get(url, timeout=3)
        status = "OK" if response.status_code == 200 else f"ERROR {response.status_code}"
        print(f"  {img} -> {status}")
    except Exception as e:
        print(f"  {img} -> EXCEPTION")

# 4. 测试登录
print("\n[登录接口]")
login_url = f"{base_url}/logintest/"
login_data = {"username": "admin", "password": "admin", "value": "1"}
try:
    response = requests.post(login_url, json=login_data, timeout=3)
    status = "OK" if response.status_code == 200 else f"ERROR {response.status_code}"
    print(f"  管理员登录 -> {status}")
    if response.status_code == 200:
        result = response.json()
        if result.get('meta', {}).get('status') == 200:
            print(f"    认证成功: token已生成")
except Exception as e:
    print(f"  管理员登录 -> EXCEPTION: {str(e)[:50]}")

print("\n" + "=" * 60)
print("测试完成！")
print("=" * 60)
