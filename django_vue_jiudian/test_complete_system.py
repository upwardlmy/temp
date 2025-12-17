import requests

base_url = "http://127.0.0.1:8000/django_vue_jiudian"

# 所有API接口
all_endpoints = {
    # 认证
    'logintest': ('POST', '用户登录'),
    
    # 用户管理
    'guanli': ('GET', '管理员列表'),
    'cs': ('GET', '房东列表'),
    'gm': ('GET', '游客列表'),
    
    # 基础数据
    'fl': ('GET', '分类列表'),
    'dq': ('GET', '地区列表'),
    
    # 房源管理
    'jq': ('GET', '房源列表（后台全部）'),
    'jqysh': ('GET', '已审核房源（前台展示）'),
    'jqdsh': ('GET', '待审核房源'),
    
    # 推荐
    'xtgl': ('GET', '协同过滤推荐'),
    'lb': ('GET', '轮播图'),
    
    # 交互功能
    'sc': ('GET', '收藏列表'),
    'pl': ('GET', '评论列表'),
    'plysh': ('GET', '已审核评论'),
    'qbpl': ('GET', '全部评论'),
    
    # 订单相关
    'dd': ('GET', '订单列表'),
    'dz': ('GET', '地址列表'),
}

print("=" * 70)
print(" " * 20 + "Django+Vue 酒店管理系统")
print(" " * 25 + "完整接口测试")
print("=" * 70)

success_count = 0
fail_count = 0

for endpoint, (method, desc) in all_endpoints.items():
    url = f"{base_url}/{endpoint}/"
    if method == 'GET':
        url += '?pageNum=1&pageSize=10'
    
    try:
        if method == 'POST':
            # 登录接口特殊处理
            data = {"username": "admin", "password": "admin", "value": "1"}
            response = requests.post(url, json=data, timeout=3)
        else:
            response = requests.get(url, timeout=3)
        
        if response.status_code == 200:
            result = response.json()
            status_code = result.get('code', result.get('meta', {}).get('status', 200))
            if status_code == 200:
                print(f"[OK]  /{endpoint:15s} - {desc}")
                success_count += 1
            else:
                print(f"[ERR] /{endpoint:15s} - {desc} (业务错误: {status_code})")
                fail_count += 1
        else:
            print(f"[ERR] /{endpoint:15s} - {desc} (HTTP {response.status_code})")
            fail_count += 1
    except Exception as e:
        print(f"[EXC] /{endpoint:15s} - {desc} ({str(e)[:30]})")
        fail_count += 1

print("=" * 70)
print(f"测试完成: 成功 {success_count}/{len(all_endpoints)}, 失败 {fail_count}")
if fail_count == 0:
    print("状态: 所有接口正常运行")
else:
    print(f"状态: {fail_count} 个接口需要检查")
print("=" * 70)
