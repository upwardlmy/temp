import requests
import json

base_url = "http://127.0.0.1:8000/django_vue_jiudian"

# 测试所有常用接口
endpoints = {
    '/jq/': '房源列表（后台）',
    '/jqysh/': '已审核房源（前台）',
    '/lb/': '轮播图',
    '/xtgl/': '推荐算法',
    '/fl/': '分类',
    '/dq/': '地区',
    '/cs/': '房东',
    '/gm/': '游客',
    '/guanli/': '管理员',
    '/dd/': '订单',
    '/dz/': '地址',
}

print("=" * 60)
print("测试所有接口状态")
print("=" * 60)

all_ok = True
for endpoint, desc in endpoints.items():
    url = base_url + endpoint + '?pageNum=1&pageSize=10'
    try:
        response = requests.get(url, timeout=3)
        status = "[OK]" if response.status_code == 200 else f"[ERROR {response.status_code}]"
        print(f"{desc:20s} {endpoint:20s} {status}")
        if response.status_code != 200:
            all_ok = False
            error_text = response.text[:200] if len(response.text) > 200 else response.text
            print(f"  错误详情: {error_text}")
    except Exception as e:
        print(f"{desc:20s} {endpoint:20s} [EXCEPTION]")
        print(f"  异常: {str(e)[:100]}")
        all_ok = False

print("=" * 60)
if all_ok:
    print("✓ 所有接口正常")
else:
    print("✗ 部分接口有问题")
print("=" * 60)
