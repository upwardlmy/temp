import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'django_vue_jiudian.settings')
django.setup()

from dvjiudian.models import Goumai

# 检查是否已存在游客账号
existing_guest = Goumai.objects.filter(username='guest').first()

if existing_guest:
    print(f"游客账号已存在: 用户名={existing_guest.username}, 密码={existing_guest.password}")
else:
    # 创建游客账户
    guest = Goumai.objects.create(
        username='guest',
        password='guest123'
    )
    print(f"游客账户创建成功！")
    print(f"用户名: guest")
    print(f"密码: guest123")
    print(f"登录类型: 3 (游客/租客)")

# 显示所有游客账户
print("\n=== 所有游客/租客账户 ===")
all_guests = Goumai.objects.all()
for user in all_guests:
    print(f"ID: {user.id}, 用户名: {user.username}, 密码: {user.password}")
