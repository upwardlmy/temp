
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'django_vue_jiudian.settings')
django.setup()

from dvjiudian.models import Zufang, Fenlei

def check_economy_hotels():
    try:
        economy_category = Fenlei.objects.filter(mingcheng='经济型').first()
        if not economy_category:
            print("Category '经济型' not found.")
            return

        print(f"Category: {economy_category.mingcheng} (ID: {economy_category.id})")

        hotels = Zufang.objects.filter(fenlei=economy_category)
        print(f"Total hotels in this category: {hotels.count()}")

        for hotel in hotels:
            print(f"Hotel: {hotel.name}, Status: {hotel.zhuangtai}, Audit: {hotel.is_shenhe}, ID: {hotel.id}")

    except Exception as e:
        print(f"Error: {e}")

if __name__ == '__main__':
    check_economy_hotels()
