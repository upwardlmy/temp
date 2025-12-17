from django.db import models

# Create your models here.

# 管理表
class Guanli(models.Model):
    username = models.CharField(max_length=255)
    password = models.TextField()

# 房东
class Chushou(models.Model):
    # 姓名
    username = models.CharField(max_length=255,null=True,blank=True,unique=True)
    # 密码
    password = models.CharField(max_length=255,null=True,blank=True)
    img_url = models.CharField(max_length=255, null=True, blank=True)
    # 简介
    jianjie = models.CharField(max_length=255, default='房东', null=True, blank=True)
    shouji = models.CharField(max_length=255, default='18888888888')

# 租客
class Goumai(models.Model):
    # 姓名
    username = models.CharField(max_length=255,null=True,blank=True,unique=True)
    # 密码
    password = models.CharField(max_length=255,null=True,blank=True)
    img_url = models.CharField(max_length=255, null=True, blank=True)
    # 简介
    jianjie = models.CharField(max_length=255,default='租客',null=True,blank=True)
    shouji = models.CharField(max_length=255, default='16666666666')

# 分类
class Fenlei(models.Model):
    mingcheng = models.CharField(max_length=255)

# 地区
class Diqu(models.Model):
    mingcheng = models.CharField(max_length=255)


# 房子
class Zufang(models.Model):
    name = models.CharField(max_length=255) # 名称
    price = models.IntegerField() # 价格
    dizhi = models.CharField(max_length=255, null=True, blank=True) # 地址

    fbsj = models.DateField(null=True,blank=True,auto_now=True)
    chaoxiang = models.CharField(max_length=255, null=True, blank=True) # 朝向
    louceng = models.CharField(max_length=255, null=True, blank=True) # 楼层

    img_url = models.CharField(max_length=255,null=True,blank=True) # 照片
    jianjie = models.TextField() # 简介
    zhuangtai = models.CharField(max_length=255, null=True, blank=True, default='待上架') # 上架状态
    is_shenhe = models.CharField(max_length=255, null=True, blank=True, default='待审核') # 审核状态
    maijia = models.ForeignKey(Chushou, on_delete=models.CASCADE) # 发布人
    collect_num = models.CharField(max_length=255, null=True, blank=True, default='30')  # 浏览量
    fenlei = models.ForeignKey(Fenlei, on_delete=models.SET_NULL, null=True, blank=True)  # 分类
    diqu = models.ForeignKey(Diqu, on_delete=models.SET_NULL, null=True, blank=True)  # 地区
    dengji = models.CharField(max_length=255, null=True, blank=True)  # 等级

# 订单
class Dingdan(models.Model):
    # 买家
    shui = models.ForeignKey(Goumai, on_delete=models.CASCADE)
    # 什么时间
    gmsj = models.DateField(null=True,blank=True)
    # 卖家
    maijia = models.CharField(max_length=255, null=True, blank=True,default='cs1')
    # 买的哪个商品
    title = models.CharField(max_length=255, null=True, blank=True)
    # 图片
    img_url = models.CharField(max_length=255, null=True, blank=True)
    # 价格
    price = models.FloatField()
    # 支付状态
    zfzt = models.CharField(max_length=255, null=True, blank=True,default='待支付')
    phone = models.CharField(max_length=255, null=True, blank=True,default='')
    addr = models.CharField(max_length=255, null=True, blank=True,default='')

# 租客收货地址
class Addr(models.Model):
    shui = models.ForeignKey(Goumai, on_delete=models.CASCADE)
    username = models.CharField(max_length=255, null=True, blank=True)
    shouji = models.CharField(max_length=255, null=True, blank=True)
    addr = models.CharField(max_length=255, null=True, blank=True)

# 轮播图
class Lunbotu(models.Model):
    img_url = models.CharField(max_length=255, null=True, blank=True)
    title = models.CharField(max_length=255, null=True, blank=True)

# 收藏
class Shoucang(models.Model):
    shui = models.ForeignKey(Goumai, on_delete=models.CASCADE)  # 谁收藏的
    xiangqing_id = models.IntegerField()  # 收藏的房源ID
    
# 评论
class Pinglun(models.Model):
    shui = models.ForeignKey(Goumai, on_delete=models.CASCADE)  # 谁评论的
    xiangqing_id = models.IntegerField()  # 评论的房源ID
    neirong = models.TextField()  # 评论内容
    shijian = models.DateTimeField(auto_now_add=True)  # 评论时间
    is_shenhe = models.CharField(max_length=50, default='待审核')  # 审核状态