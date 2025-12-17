import requests
import json

# 测试图片接口
base_url = "http://127.0.0.1:8000"

# 1. 测试房源接口，看图片URL
print("=== 测试房源图片 ===")
response = requests.get(f"{base_url}/django_vue_jiudian/jqysh/?pageNum=1&pageSize=9")
if response.status_code == 200:
    data = response.json()
    if data['data']:
        for room in data['data'][:3]:
            print(f"房源: {room['name']}")
            print(f"  图片URL: {room.get('img_url', 'None')}")
            # 测试图片是否能访问
            if room.get('img_url'):
                img_url = f"{base_url}/upimg/{room['img_url']}"
                img_response = requests.get(img_url)
                status = "OK" if img_response.status_code == 200 else f"FAIL {img_response.status_code}"
                print(f"  图片访问: {img_url} [{status}]")

# 2. 测试轮播图
print("\n=== 测试轮播图 ===")
response = requests.get(f"{base_url}/django_vue_jiudian/lb/?pageNum=1&pageSize=9")
if response.status_code == 200:
    data = response.json()
    if data['data']:
        for banner in data['data'][:3]:
            print(f"轮播图: {banner['title']}")
            print(f"  图片URL: {banner.get('img_url', 'None')}")
            if banner.get('img_url'):
                img_url = f"{base_url}/upimg/{banner['img_url']}"
                img_response = requests.get(img_url)
                status = "OK" if img_response.status_code == 200 else f"FAIL {img_response.status_code}"
                print(f"  图片访问: {img_url} [{status}]")
