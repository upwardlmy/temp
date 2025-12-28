import requests

base_url = "http://127.0.0.1:8000/django_vue_jiudian"

# 测试之前 404 的接口
test_urls = [
    (f"{base_url}/jqysh/?pageNum=1&pageSize=9", "已审核房源"),
    (f"{base_url}/lb/?pageNum=1&pageSize=9", "轮播图"),
    (f"{base_url}/xtgl/?pageNum=1&pageSize=9&userInfoid=1", "协同过滤推荐"),
]

print("=== 验证之前 404 的接口现在是否正常 ===\n")

all_ok = True
for url, name in test_urls:
    response = requests.get(url)
    status = "[OK]" if response.status_code == 200 else f"[FAIL {response.status_code}]"
    print(f"{name}: {status}")
    if response.status_code != 200:
        all_ok = False
        print(f"  错误详情: {response.text[:100]}")

if all_ok:
    print("\n所有接口都正常工作了！")
else:
    print("\n还有一些接口有问题")
