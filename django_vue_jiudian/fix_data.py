
import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'django_vue_jiudian.settings')
django.setup()

from dvjiudian.models import Zufang

def fix_economy_hotel():
    try:
        # ID 4 is the one we found
        hotel = Zufang.objects.get(id=4)
        hotel.is_shenhe = '已审核'
        hotel.zhuangtai = '已上架'
        hotel.save()
        print(f"Updated Hotel ID {hotel.id}: Status set to Approved/Listed.")

    except Exception as e:
        print(f"Error: {e}")

if __name__ == '__main__':
    fix_economy_hotel()
