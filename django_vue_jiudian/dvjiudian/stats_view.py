
# 首页统计数据
class AdminStatsView(APIView):
    authentication_classes = []
    
    def get(self, request):
        from django.db.models import Count
        
        # 基础统计数据
        hotel_count = Zufang.objects.count()
        guest_count = Goumai.objects.count()
        category_count = Fenlei.objects.count()
        comment_count = Pinglun.objects.count()
        
        # 分类图表数据
        category_data = Zufang.objects.values('fenlei__mingcheng').annotate(count=Count('id'))
        categories = [item['fenlei__mingcheng'] for item in category_data if item['fenlei__mingcheng']]
        category_counts = [item['count'] for item in category_data if item['fenlei__mingcheng']]
        
        # 地区图表数据
        region_data = Zufang.objects.values('diqu__mingcheng').annotate(count=Count('id'))
        regions = [{'value': item['count'], 'name': item['diqu__mingcheng']} for item in region_data if item['diqu__mingcheng']]
        
        data = {
            'hotel_count': hotel_count,
            'guest_count': guest_count,
            'category_count': category_count,
            'comment_count': comment_count,
            'chart_data': {
                'categories': categories,
                'category_counts': category_counts,
                'regions': regions
            }
        }
        
        return Response(data={'code': 200, 'data': data})
