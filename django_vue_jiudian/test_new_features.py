import requests
import json

base_url = "http://127.0.0.1:8000/django_vue_jiudian"

print("=" * 60)
print("测试新增功能接口")
print("=" * 60)

new_endpoints = {
    '/jqdsh/': '待审核房源',
    '/sc/': '收藏管理',
    '/pl/': '评论管理',
    '/plysh/': '已审核评论',
    '/qbpl/': '全部评论',
}

print("\n[新增接口测试]")
for endpoint, desc in new_endpoints.items():
    url = base_url + endpoint + '?pageNum=1&pageSize=10'
    try:
        response = requests.get(url, timeout=3)
        status = "OK" if response.status_code == 200 else f"ERROR {response.status_code}"
        print(f"  {desc:20s} -> {status}")
        if response.status_code == 200:
            data = response.json()
            print(f"    数据总数: {data.get('zs', 0)}")
    except Exception as e:
        print(f"  {desc:20s} -> EXCEPTION: {str(e)[:50]}")

print("\n" + "=" * 60)
