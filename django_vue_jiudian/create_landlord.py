import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'django_vue_jiudian.settings')
django.setup()

from dvjiudian.models import Chushou

# 检查是否已存在房东账号
existing_landlord = Chushou.objects.filter(username='landlord').first()

if existing_landlord:
    print(f"房东账号已存在: 用户名={existing_landlord.username}, 密码={existing_landlord.password}")
else:
    # 创建房东账户
    landlord = Chushou.objects.create(
        username='landlord',
        password='landlord123',
        jianjie='房东',
        shouji='18888888888'
    )
    print(f"房东账户创建成功！")
    print(f"用户名: landlord")
    print(f"密码: landlord123")
    print(f"登录类型: 2 (房东/出售员)")

print("\n=== 所有账户总结 ===")
from dvjiudian.models import Guanli, Goumai

print("\n管理员账户:")
for user in Guanli.objects.all():
    print(f"  用户名: {user.username}, 密码: {user.password}, value: 1")

print("\n房东账户:")
for user in Chushou.objects.all():
    print(f"  用户名: {user.username}, 密码: {user.password}, value: 2")

print("\n游客/租客账户:")
for user in Goumai.objects.all():
    print(f"  用户名: {user.username}, 密码: {user.password}, value: 3")
