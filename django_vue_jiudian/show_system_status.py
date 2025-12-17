import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'django_vue_jiudian.settings')
django.setup()

from dvjiudian.models import Guanli, Chushou, Goumai, Fenlei, Diqu, Zufang, Lunbotu, Dingdan, Addr

print("=" * 60)
print("  酒店管理系统 - 数据统计")
print("=" * 60)

print("\n【账号信息】")
print(f"  管理员账户: {Guanli.objects.count()} 个")
for user in Guanli.objects.all():
    print(f"    - {user.username} / {user.password}")

print(f"\n  房东账户: {Chushou.objects.count()} 个")
for user in Chushou.objects.all():
    print(f"    - {user.username} / {user.password}")

print(f"\n  游客账户: {Goumai.objects.count()} 个")
for user in Goumai.objects.all():
    print(f"    - {user.username} / {user.password}")

print("\n【基础数据】")
print(f"  分类: {Fenlei.objects.count()} 个")
for item in Fenlei.objects.all():
    print(f"    - {item.mingcheng}")

print(f"\n  地区: {Diqu.objects.count()} 个")
for item in Diqu.objects.all()[:5]:
    print(f"    - {item.mingcheng}")
if Diqu.objects.count() > 5:
    print(f"    ... 共 {Diqu.objects.count()} 个")

print("\n【房源信息】")
print(f"  房源总数: {Zufang.objects.count()} 个")
for room in Zufang.objects.all():
    print(f"    - {room.name}")
    print(f"      价格: {room.price}元  状态: {room.zhuangtai}  审核: {room.is_shenhe}")
    print(f"      图片: {room.img_url}")

print(f"\n  轮播图: {Lunbotu.objects.count()} 个")
for banner in Lunbotu.objects.all():
    print(f"    - {banner.title} -> {banner.img_url}")

print(f"\n  订单: {Dingdan.objects.count()} 个")
print(f"  地址: {Addr.objects.count()} 个")

print("\n【访问地址】")
print("  后端: http://127.0.0.1:8000")
print("  前端: http://127.0.0.1:8080")
print("  API文档: http://127.0.0.1:8000/docs/")
print("  图片示例: http://127.0.0.1:8000/upimg/11.jpg")

print("\n" + "=" * 60)
