import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'django_vue_jiudian.settings')
django.setup()

from dvjiudian.models import Zufang, Lunbotu, Chushou

# 创建一些示例房源
landlord = Chushou.objects.first()
if landlord:
    sample_rooms = [
        {
            'name': '豪华海景房',
            'price': 888,
            'dizhi': '北京市朝阳区',
            'chaoxiang': '南向',
            'louceng': '18层',
            'jianjie': '豪华装修，配备全套家电，视野开阔',
            'zhuangtai': '已上架',
            'is_shenhe': '已审核',
            'collect_num': '156',
        },
        {
            'name': '温馨两居室',
            'price': 500,
            'dizhi': '上海市浦东新区',
            'chaoxiang': '东南向',
            'louceng': '10层',
            'jianjie': '交通便利，周边配套齐全',
            'zhuangtai': '已上架',
            'is_shenhe': '已审核',
            'collect_num': '89',
        },
        {
            'name': '商务公寓',
            'price': 666,
            'dizhi': '广州市天河区',
            'chaoxiang': '南向',
            'louceng': '25层',
            'jianjie': '临近CBD，适合商务人士',
            'zhuangtai': '已上架',
            'is_shenhe': '已审核',
            'collect_num': '120',
        },
    ]
    
    for room in sample_rooms:
        if not Zufang.objects.filter(name=room['name']).exists():
            Zufang.objects.create(**room, maijia=landlord)
            print(f"创建房源: {room['name']}")

# 创建轮播图
sample_banners = [
    {'title': '豪华酒店特惠', 'img_url': 'banner1.jpg'},
    {'title': '商务出行首选', 'img_url': 'banner2.jpg'},
    {'title': '温馨家庭公寓', 'img_url': 'banner3.jpg'},
]

for banner in sample_banners:
    if not Lunbotu.objects.filter(title=banner['title']).exists():
        Lunbotu.objects.create(**banner)
        print(f"创建轮播图: {banner['title']}")

print(f"\n示例数据创建完成！")
print(f"房源总数: {Zufang.objects.count()}")
print(f"轮播图总数: {Lunbotu.objects.count()}")
