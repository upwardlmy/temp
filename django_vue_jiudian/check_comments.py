import os
import django

os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'django_vue_jiudian.settings')
django.setup()

from dvjiudian.models import Pinglun

print('Total comments:', Pinglun.objects.count())
print('Pending comments:', Pinglun.objects.filter(is_shenhe='待审核').count())
print('Approved comments:', Pinglun.objects.filter(is_shenhe='已审核').count())
print('\nLatest 5 comments:')
for p in Pinglun.objects.all().order_by('-id')[:5]:
    print(f'  ID:{p.id}, Status:{p.is_shenhe}, User:{p.shui_id}, Content:{p.neirong[:30]}...')
