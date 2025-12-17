"""django_vue_jiudian URL Configuration

The `urlpatterns` list routes URLs to views. For more information please see:
    https://docs.djangoproject.com/en/3.2/topics/http/urls/
Examples:
Function views
    1. Add an import:  from my_app import views
    2. Add a URL to urlpatterns:  path('', views.home, name='home')
Class-based views
    1. Add an import:  from other_app.views import Home
    2. Add a URL to urlpatterns:  path('', Home.as_view(), name='home')
Including another URLconf
    1. Import the include() function: from django.urls import include, path
    2. Add a URL to urlpatterns:  path('blog/', include('blog.urls'))
"""
from django.urls import path,re_path,include
from django.contrib import admin
from rest_framework.documentation import include_docs_urls
from django.conf import settings
from django.conf.urls.static import static
from dvjiudian import views

urlpatterns = [
    # 接口文档
    path('docs/', include_docs_urls(title='jiudian')),
    path('admin/', admin.site.urls),
    path('django_vue_jiudian/', include('dvjiudian.urls'),name='dvjiudian'),
    # 图片上传接口
    path('img_upload/', views.ImageUploadView.as_view(), name='img_upload'),
]

# 添加媒体文件访问路由
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)