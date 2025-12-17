import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'django_vue_jiudian.settings')
django.setup()

from dvjiudian.models import Guanli, Chushou, Goumai

print("=== 管理员账户 (Guanli) ===")
guanli_users = Guanli.objects.all()
if guanli_users.exists():
    for user in guanli_users:
        print(f"ID: {user.id}, 用户名: {user.username}, 密码: {user.password}")
else:
    print("没有管理员账户")

print("\n=== 出售员账户 (Chushou) ===")
chushou_users = Chushou.objects.all()
if chushou_users.exists():
    for user in chushou_users:
        print(f"ID: {user.id}, 用户名: {user.username}, 密码: {user.password}")
else:
    print("没有出售员账户")

print("\n=== 购买用户账户 (Goumai) ===")
goumai_users = Goumai.objects.all()
if goumai_users.exists():
    for user in goumai_users:
        print(f"ID: {user.id}, 用户名: {user.username}, 密码: {user.password}")
else:
    print("没有购买用户账户")
