import requests
import json

base_url = "http://127.0.0.1:8000/django_vue_jiudian"

# 测试所有以 j 开头的接口
test_urls = [
    (f"{base_url}/jq/?pageNum=1&pageSize=10", "房源管理（后台）"),
    (f"{base_url}/jqysh/?pageNum=1&pageSize=9", "已审核房源（前台）"),
]

print("=== 测试可能出错的接口 ===\n")

for url, name in test_urls:
    print(f"测试: {name}")
    print(f"URL: {url}")
    try:
        response = requests.get(url, timeout=5)
        print(f"状态码: {response.status_code}")
        if response.status_code != 200:
            print(f"错误响应: {response.text[:500]}")
        else:
            data = response.json()
            print(f"成功: 返回 {data.get('zs', 0)} 条数据")
    except Exception as e:
        print(f"异常: {e}")
    print("-" * 60)
