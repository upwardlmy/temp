import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'django_vue_jiudian.settings')
django.setup()

from dvjiudian.models import Zufang, Lunbotu

# 使用 upimg 目录下已存在的图片作为占位图

# 更新房源图片 - 使用已存在的图片
rooms = Zufang.objects.all()
room_images = [
    '11.jpg',  # 豪华海景房
    '12.jpg',  # 温馨两居室
    '13.jpg',  # 商务公寓
]

for idx, room in enumerate(rooms):
    if idx < len(room_images):
        room.img_url = room_images[idx]
        room.save()
        print(f"更新房源图片: {room.name} -> {room.img_url}")

# 更新轮播图 - 使用已存在的图片
banners = Lunbotu.objects.all()
banner_images = [
    '66.jpg',  # 轮播图1
    '67.jpg',  # 轮播图2
    '68.jpg',  # 轮播图3
]

for idx, banner in enumerate(banners):
    if idx < len(banner_images):
        banner.img_url = banner_images[idx]
        banner.save()
        print(f"更新轮播图: {banner.title} -> {banner.img_url}")

print("\n图片URL更新完成！")
print(f"房源图片: {Zufang.objects.count()} 条")
print(f"轮播图: {Lunbotu.objects.count()} 条")
