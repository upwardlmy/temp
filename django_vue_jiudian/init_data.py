import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'django_vue_jiudian.settings')
django.setup()

from dvjiudian.models import Fenlei, Diqu

# 创建一些基础分类数据
categories = ['经济型', '舒适型', '豪华型', '商务型', '度假型']
for cat in categories:
    if not Fenlei.objects.filter(mingcheng=cat).exists():
        Fenlei.objects.create(mingcheng=cat)
        print(f"创建分类: {cat}")

# 创建一些地区数据
regions = ['北京', '上海', '广州', '深圳', '杭州', '成都', '西安', '南京']
for region in regions:
    if not Diqu.objects.filter(mingcheng=region).exists():
        Diqu.objects.create(mingcheng=region)
        print(f"创建地区: {region}")

print("\n基础数据初始化完成！")
print(f"分类总数: {Fenlei.objects.count()}")
print(f"地区总数: {Diqu.objects.count()}")
