import requests
import json

base_url = "http://127.0.0.1:8000/django_vue_jiudian"

# 测试不同的接口
endpoints = [
    "/guanli/",
    "/cs/",
    "/gm/",
    "/fl/",
    "/dq/",
    "/jq/",
    "/dz/",
    "/dd/"
]

print("=== 测试各个接口 ===\n")

for endpoint in endpoints:
    url = base_url + endpoint
    try:
        response = requests.get(url)
        print(f"接口: {endpoint}")
        print(f"状态码: {response.status_code}")
        if response.status_code == 200:
            print(f"响应: {json.dumps(response.json(), ensure_ascii=False, indent=2)[:200]}...")
        else:
            print(f"错误响应: {response.text[:200]}")
        print("-" * 60)
    except Exception as e:
        print(f"接口: {endpoint}")
        print(f"请求异常: {e}")
        print("-" * 60)
