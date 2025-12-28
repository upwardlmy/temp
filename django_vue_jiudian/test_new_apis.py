import requests
import json

base_url = "http://127.0.0.1:8000/django_vue_jiudian"

# 测试新增的接口
endpoints = {
    '/jqysh/': '已审核房源（前台展示）',
    '/lb/': '轮播图列表',
    '/xtgl/': '协同过滤推荐',
}

print("=== 测试新增接口 ===\n")

for endpoint, desc in endpoints.items():
    url = base_url + endpoint + '?pageNum=1&pageSize=9'
    try:
        response = requests.get(url)
        print(f"接口: {endpoint}")
        print(f"描述: {desc}")
        print(f"状态码: {response.status_code}")
        if response.status_code == 200:
            data = response.json()
            print(f"数据总数: {data.get('zs', 0)}")
            print(f"返回条数: {len(data.get('data', []))}")
            if data.get('data'):
                print(f"示例数据: {json.dumps(data['data'][0], ensure_ascii=False, indent=2)[:200]}...")
        else:
            print(f"错误: {response.text[:200]}")
        print("-" * 60)
    except Exception as e:
        print(f"接口: {endpoint}")
        print(f"异常: {e}")
        print("-" * 60)
