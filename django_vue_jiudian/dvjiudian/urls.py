from django.urls import path,re_path
from . import views

urlpatterns = [
    # 登录接口
    path('logintest/', views.LoginView.as_view()),
    # 修改个人信息接口
    path('guanli/', views.GuanliApiview.as_view()),
    re_path(r'guanli/(?P<pk>\d+)/', views.GuanlidetailApiview.as_view()),
    # 老板管理
    path('cs/', views.Csview.as_view()),
    re_path(r'cs/(?P<pk>\d+)/', views.Csdetailview.as_view()),
    # 游客管理
    path('gm/', views.Gmview.as_view()),
    re_path(r'gm/(?P<pk>\d+)/', views.Gmdetailview.as_view()),
    # 分类管理
    path('fl/', views.Flview.as_view()),
    re_path(r'fl/(?P<pk>\d+)/', views.Fldetailview.as_view()),
    # 地区管理
    path('dq/', views.Dqview.as_view()),
    re_path(r'dq/(?P<pk>\d+)/', views.Dqdetailview.as_view()),

    # 管理
    # 全部接口
    path('jq/', views.Jqview.as_view()),
    re_path(r'jq/(?P<pk>\d+)/', views.Jqdetailview.as_view()),
    
    # 已审核房源（前台展示）
    path('jqysh/', views.Jqyshview.as_view()),

    # 热门房源（按浏览量排序）
    path('jqhot/', views.Jqhotview.as_view()),

    # 推荐房源（按收藏数排序）
    path('jqrating/', views.Jqratingview.as_view()),

    # 轮播图管理
    path('lb/', views.Lbview.as_view()),
    re_path(r'lb/(?P<pk>\d+)/', views.Lbdetailview.as_view()),
    
    # 协同过滤推荐
    path('xtgl/', views.Xtglview.as_view()),
    
    # 待审核房源
    path('jqdsh/', views.Jqdshview.as_view()),
    
    # 收藏管理
    path('sc/', views.Scview.as_view()),
    re_path(r'sc/(?P<pk>\d+)/', views.Scdetailview.as_view()),
    
    # 评论管理
    path('pl/', views.Plview.as_view()),
    re_path(r'pl/(?P<pk>\d+)/', views.Pldetailview.as_view()),
    path('plysh/', views.Plyshview.as_view()),  # 已审核评论
    path('qbpl/', views.Qbplview.as_view()),  # 全部评论

    # 地址管理
    path('dz/', views.Dzview.as_view()),
    re_path(r'dz/(?P<pk>\d+)/', views.Dzdetailview.as_view()),
    # 订单管理
    path('dd/', views.Ddview.as_view()),
    re_path(r'dd/(?P<pk>\d+)/', views.Dddetailview.as_view()),
    
    # 首页统计
    path('stats/', views.AdminStatsView.as_view()),

]