import requests
import json

base_url = "http://127.0.0.1:8000/django_vue_jiudian"

# 测试详情接口
print("=== 测试详情接口 ===\n")

# 1. 先获取房源ID
response = requests.get(f"{base_url}/jqysh/?pageNum=1&pageSize=1")
if response.status_code == 200:
    data = response.json()
    if data['data']:
        room_id = data['data'][0]['id']
        print(f"获取到房源ID: {room_id}")
        
        # 测试详情接口
        detail_url = f"{base_url}/jq/{room_id}/"
        print(f"\n测试详情接口: {detail_url}")
        try:
            detail_response = requests.get(detail_url)
            print(f"状态码: {detail_response.status_code}")
            if detail_response.status_code == 200:
                print(f"成功: {json.dumps(detail_response.json(), ensure_ascii=False, indent=2)[:500]}")
            else:
                print(f"错误: {detail_response.text}")
        except Exception as e:
            print(f"异常: {e}")
