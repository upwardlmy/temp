import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'django_vue_jiudian.settings')
django.setup()

from dvjiudian.models import Guanli

# 检查是否已存在管理员
existing_admin = Guanli.objects.filter(username='admin').first()

if existing_admin:
    print(f"管理员已存在: 用户名={existing_admin.username}, 密码={existing_admin.password}")
else:
    # 创建管理员账户
    admin = Guanli.objects.create(
        username='admin',
        password='admin'
    )
    print(f"管理员账户创建成功！")
    print(f"用户名: admin")
    print(f"密码: admin")
    print(f"登录类型: 1 (管理员)")
