import re

# 从前端代码提取所有API路径
content = open('D:/Desktop/Program/django_vue_jiudian_front/src/utils/api.js', 'r', encoding='utf-8').read()
urls = re.findall(r"url: '/django_vue_jiudian/(\w+)/'", content)

unique_apis = sorted(set(urls))

print("前端使用的所有API路径：")
print("=" * 60)
for api in unique_apis:
    print(f"  /{api}/")

print("\n" + "=" * 60)
print(f"共 {len(unique_apis)} 个不同的API")
