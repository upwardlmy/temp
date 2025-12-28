from .TokenAuthtication import TokenAuthtication
from rest_framework.response import Response
from django.core.paginator import Paginator
from rest_framework.views import APIView
from django.views import View
from django.http import HttpResponse,JsonResponse
from django_vue_jiudian import settings
from .Serializer import *
from .models import *
import datetime
import jwt
import os

# 前台后台登录接口
class LoginView(APIView):
    def post(self, request):
        ret = {
            "data": {},
            "meta": {
                "status": 200,
                "message": ""
            }
        }
        try:
            username = request.data["username"]
            password = request.data["password"]
            value = int(request.data["value"])

            if value == 1:
                user = Guanli.objects.filter(username=username,password=password)
                print(username,password,value,user)
                if user.count == 0:
                    ret["meta"]["status"] = 500
                    ret["meta"]["message"] = "用户不存在或密码错误"
                    return Response(ret)
                elif user and user.first().password:
                    dict = {
                        "exp": datetime.datetime.now() + datetime.timedelta(days=1),  # 过期时间
                        "iat": datetime.datetime.now(),  # 开始时间
                        "id": user.first().id,
                        "username": user.first().username,
                    }
                    token = jwt.encode(dict, settings.SECRET_KEY, algorithm="HS256")
                    ret["data"]["token"] = token
                    ret["data"]["username"] = user.first().username
                    ret["data"]["user_id"] = user.first().id
                    # 这里需要根据数据库判断是不是管理员
                    ret["data"]["isAdmin"] = 1
                    ret["meta"]["status"] = 200
                    ret["meta"]["message"] = "登录成功"
                    print(ret,type(ret))
                    return Response(ret)
                else:
                    ret["meta"]["status"] = 500
                    ret["meta"]["message"] = "用户不存在或密码错误"
                    return Response(ret)
            elif value ==2:
                print(username,password,type(username),type(password))
                user = Chushou.objects.filter(username=username,password=password)
                print(user)
                if user.count == 0:
                    ret["meta"]["status"] = 500
                    ret["meta"]["message"] = "用户不存在或密码错误"
                    return Response(ret)
                elif user and user.first().password:
                    dict = {
                        "exp": datetime.datetime.now() + datetime.timedelta(days=1),  # 过期时间
                        "iat": datetime.datetime.now(),  # 开始时间
                        "id": user.first().id,
                        "username": user.first().username,
                    }
                    token = jwt.encode(dict, settings.SECRET_KEY, algorithm="HS256")
                    ret["data"]["token"] = token
                    ret["data"]["username"] = user.first().username
                    ret["data"]["user_id"] = user.first().id
                    # 这里需要根据数据库判断是不是管理员
                    ret["data"]["isAdmin"] = 2
                    ret["meta"]["status"] = 200
                    ret["meta"]["message"] = "登录成功"
                    print(ret, type(ret))
                    return Response(ret)
                else:
                    ret["meta"]["status"] = 500
                    ret["meta"]["message"] = "用户不存在或密码错误"
                    return Response(ret)
            else:
                user = Goumai.objects.filter(username=username, password=password)
                # print(user)
                if user.count == 0:
                    ret["meta"]["status"] = 500
                    ret["meta"]["message"] = "用户不存在或密码错误"
                    return Response(ret)
                elif user and user.first().password:
                    dict = {
                        "exp": datetime.datetime.now() + datetime.timedelta(days=1),  # 过期时间
                        "iat": datetime.datetime.now(),  # 开始时间
                        "id": user.first().id,
                        "username": user.first().username,
                    }
                    token = jwt.encode(dict, settings.SECRET_KEY, algorithm="HS256")
                    ret["data"]["token"] = token
                    ret["data"]["username"] = user.first().username
                    ret["data"]["jianjie"] = user.first().jianjie
                    ret["data"]["img_url"] = user.first().img_url
                    ret["data"]["user_id"] = user.first().id
                    # 这里需要根据数据库判断是不是管理员
                    ret["data"]["isAdmin"] = 3
                    ret["meta"]["status"] = 200
                    ret["meta"]["message"] = "登录成功"
                    print(ret, type(ret))
                    return Response(ret)
                else:
                    ret["meta"]["status"] = 500
                    ret["meta"]["message"] = "用户不存在或密码错误"
                    return Response(ret)
        except Exception as error:
            print(error)
            ret["meta"]["status"] = 500
            ret["meta"]["message"] = "用户不存在或密码错误"
            return Response(ret)

# 管理员
class GuanliApiview(APIView):
    # 单个禁用 token 验证
    authentication_classes = []
    def get(self, request):
        isAdmin=request.GET.get('isAdmin', '')
        nickName=request.GET.get('nickName', '')
        # 获取数据集（学生模型对象）
        if isAdmin=='1':
            guanli_data = Guanli.objects.filter(username=nickName)
            ser = GuanliModelSerializers(instance=guanli_data, many=True)
            data = ser.data
            # print(data,type(data))
            return Response(data={'code': 200, 'data': data})

        elif isAdmin=='2':
            teach_data = Chushou.objects.filter(username=nickName)
            ser = CsModelSerializers(instance=teach_data, many=True)
            data = ser.data
            return Response(data={'code': 200, 'data': data})
        else:
            student_data = Goumai.objects.filter(username=nickName)
            ser = GmModelSerializers(instance=student_data, many=True)
            data = ser.data
            return Response(data={'code': 200, 'data': data})
class GuanlidetailApiview(APIView):
    # 获取一个学生的信息
    # authentication_classes = [TokenAuthtication, ]
    authentication_classes = []
    # 修改一个学生的信息
    def put(self, request, pk):
        print(request.data)
        # 通过拿过来的字段信息判断当前想修改的是谁 ??????
        id_obj = request.data.get('id','')
        isAdmin = request.data.get('isAdmin','')
        userInfoid = request.data.get('userInfoid','')
        img_url = request.data.get('img_url','')
        jianjie = request.data.get('jianjie','')
        password = request.data.get('password','')

        print(isAdmin,type(isAdmin))

        # 如果有contact字段就是 老师表
        if isAdmin:
            if isAdmin=='2':
                print(password,jianjie,id_obj,'qqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqqq')
                Chushou.objects.filter(pk=id_obj).update(password=password,jianjie=jianjie)
                return Response(data={'code': 200, 'message': '卖家信息修改成功',"data":{'img_url':img_url}})
            elif isAdmin=='3':
                Goumai.objects.filter(pk=id_obj).update(password=password,img_url=img_url,jianjie=jianjie)
                return Response(data={'code': 200, 'message': '买家信息修改成功',"data":{'img_url':img_url,'jianjie':jianjie}})

        instance = Guanli.objects.get(pk=pk)
        ser = GuanliModelSerializers(instance=instance, data=request.data)
        if not ser.is_valid():
            return Response(data={'code': 500,'message': ser.errors})
        ser.save()
        return Response(data={'code': 200,'message':'修改成功','data': ser.data})

# 风景区发布人管理
class Csview(APIView):
    # 单个禁用 token 验证
    authentication_classes = []

    def get(self, request):
        # 获取数据集（学生模型对象）
        students_data = Chushou.objects.all()
        pageNum = request.GET.get('pageNum', '1')
        pageSize = request.GET.get('pageSize', '10')
        # 过滤
        search_nick_term = request.GET.get('username', '')
        if search_nick_term:
            search_nick_term = search_nick_term.strip()
            students_data = students_data.filter(username__icontains=search_nick_term)
        # 自定义分页 过滤后再次分页
        paginator = Paginator(students_data, pageSize)
        page_obj = paginator.get_page(pageNum)
        # 拿到分页对象
        page_obj_dq = page_obj.object_list
        # 拿到总数
        page_obj_zs = paginator.count
        # 实例化序列化器，得到序列化器对象
        # 分页对象进行序列化
        ser = CsModelSerializers(instance=page_obj_dq, many=True)
        # 调用序列化器对象的data属性方法获取转换后的数据
        data = ser.data

        # 响应数据
        return Response(data={'code': 200, 'zs': page_obj_zs, 'data': data})

    def post(self, request):
        print(request.data)
        # 反序列化数据
        student = CsModelSerializers(data=request.data)
        # 校验不通过
        if not student.is_valid():
            # 返回错误信息
            return Response(data={'code': 500, 'data': student.errors})
        # 校验通过，保存数据
        student.save()
        # 响应数据
        return Response(data={'code': 200, 'message': '增加成功', 'data': student.data})
class Csdetailview(APIView):
    authentication_classes = []

    def get(self, request, pk):
        student = Chushou.objects.get(pk=pk)
        ser = CsModelSerializers(instance=student)
        return Response(ser.data)

    # 修改一个学生的信息
    def put(self, request, pk):
        print(request.data)
        instance = Chushou.objects.get(pk=pk)
        ser = CsModelSerializers(instance=instance, data=request.data)
        if not ser.is_valid():
            return Response(data={'code': 500, 'message': ser.errors})
        ser.save()
        return Response(data={'code': 200, 'message': '修改成功', 'data': ser.data})

    # 删除一个学生的信息
    def delete(self, request, pk):
        Chushou.objects.get(pk=pk).delete()
        return Response(data={'code': 200, 'message': '删除成功'})

# 风景区买票人管理
class Gmview(APIView):
    # 单个禁用 token 验证
    authentication_classes = []

    def get(self, request):
        # 获取数据集（学生模型对象）
        students_data = Goumai.objects.all()
        pageNum = request.GET.get('pageNum', '1')
        pageSize = request.GET.get('pageSize', '10')
        # 过滤
        search_nick_term = request.GET.get('username', '')
        if search_nick_term:
            search_nick_term = search_nick_term.strip()
            students_data = students_data.filter(username__icontains=search_nick_term)
        # 自定义分页 过滤后再次分页
        paginator = Paginator(students_data, pageSize)
        page_obj = paginator.get_page(pageNum)
        # 拿到分页对象
        page_obj_dq = page_obj.object_list
        # 拿到总数
        page_obj_zs = paginator.count
        # 实例化序列化器，得到序列化器对象
        # 分页对象进行序列化
        ser = GmModelSerializers(instance=page_obj_dq, many=True)
        # 调用序列化器对象的data属性方法获取转换后的数据
        data = ser.data

        # 响应数据
        return Response(data={'code': 200, 'zs': page_obj_zs, 'data': data})

    def post(self, request):
        print(request.data)
        # 反序列化数据
        student = GmModelSerializers(data=request.data)
        # 校验不通过
        if not student.is_valid():
            # 返回错误信息
            return Response(data={'code': 500, 'data': student.errors})
        # 校验通过，保存数据
        student.save()
        # 响应数据
        return Response(data={'code': 200, 'message': '增加成功', 'data': student.data})
class Gmdetailview(APIView):
    authentication_classes = []

    def get(self, request, pk):
        student = Goumai.objects.get(pk=pk)
        ser = GmModelSerializers(instance=student)
        return Response(ser.data)

    # 修改一个学生的信息
    def put(self, request, pk):
        print(request.data)
        instance = Goumai.objects.get(pk=pk)
        ser = GmModelSerializers(instance=instance, data=request.data)
        if not ser.is_valid():
            return Response(data={'code': 500, 'message': ser.errors})
        ser.save()
        return Response(data={'code': 200, 'message': '修改成功', 'data': ser.data})

    # 删除一个学生的信息
    def delete(self, request, pk):
        Goumai.objects.get(pk=pk).delete()
        return Response(data={'code': 200, 'message': '删除成功'})

# 景区分类管理
class Flview(APIView):
    # 单个禁用 token 验证
    # authentication_classes = [TokenAuthtication]
    authentication_classes = []

    def get(self, request):
        # 获取数据集（学生模型对象）
        students_data = Fenlei.objects.all()
        pageNum = request.GET.get('pageNum', '1')
        pageSize = request.GET.get('pageSize', '10')
        # 过滤
        search_nick_term = request.GET.get('mingcheng', '')
        if search_nick_term:
            search_nick_term = search_nick_term.strip()
            students_data = students_data.filter(mingcheng__icontains=search_nick_term)
        # 自定义分页 过滤后再次分页
        paginator = Paginator(students_data, pageSize)
        page_obj = paginator.get_page(pageNum)
        # 拿到分页对象
        page_obj_dq = page_obj.object_list
        # 拿到总数
        page_obj_zs = paginator.count
        # 实例化序列化器，得到序列化器对象
        # 分页对象进行序列化
        ser = EsflModelSerializers(instance=page_obj_dq, many=True)
        # 调用序列化器对象的data属性方法获取转换后的数据
        data = ser.data

        # 响应数据
        return Response(data={'code': 200, 'zs': page_obj_zs, 'data': data})

    def post(self, request):
        print(request.data)
        # 反序列化数据
        student = EsflModelSerializers(data=request.data)
        # 校验不通过
        if not student.is_valid():
            # 返回错误信息
            return Response(data={'code': 500, 'data': student.errors})
        # 校验通过，保存数据
        student.save()
        # 响应数据
        return Response(data={'code': 200, 'message': '增加成功', 'data': student.data})
class Fldetailview(APIView):
    # authentication_classes = [TokenAuthtication]
    authentication_classes = []

    def get(self, request, pk):
        student = Fenlei.objects.get(pk=pk)
        ser = EsflModelSerializers(instance=student)
        return Response(ser.data)

    # 修改一个学生的信息
    def put(self, request, pk):
        print(request.data)
        instance = Fenlei.objects.get(pk=pk)
        ser = EsflModelSerializers(instance=instance, data=request.data)
        if not ser.is_valid():
            return Response(data={'code': 500, 'message': ser.errors})
        ser.save()
        return Response(data={'code': 200, 'message': '修改成功', 'data': ser.data})

    # 删除一个学生的信息
    def delete(self, request, pk):
        Fenlei.objects.get(pk=pk).delete()
        return Response(data={'code': 200, 'message': '删除成功'})

# 景区地区管理
class Dqview(APIView):
    # 单个禁用 token 验证
    # authentication_classes = [TokenAuthtication]
    authentication_classes = []

    def get(self, request):
        # 获取数据集（学生模型对象）
        students_data = Diqu.objects.all()
        pageNum = request.GET.get('pageNum', '1')
        pageSize = request.GET.get('pageSize', '10')
        # 过滤
        search_nick_term = request.GET.get('mingcheng', '')
        if search_nick_term:
            search_nick_term = search_nick_term.strip()
            students_data = students_data.filter(mingcheng__icontains=search_nick_term)
        # 自定义分页 过滤后再次分页
        paginator = Paginator(students_data, pageSize)
        page_obj = paginator.get_page(pageNum)
        # 拿到分页对象
        page_obj_dq = page_obj.object_list
        # 拿到总数
        page_obj_zs = paginator.count
        # 实例化序列化器，得到序列化器对象
        # 分页对象进行序列化
        ser = EsdqModelSerializers(instance=page_obj_dq, many=True)
        # 调用序列化器对象的data属性方法获取转换后的数据
        data = ser.data

        # 响应数据
        return Response(data={'code': 200, 'zs': page_obj_zs, 'data': data})

    def post(self, request):
        print(request.data)
        # 反序列化数据
        student = EsdqModelSerializers(data=request.data)
        # 校验不通过
        if not student.is_valid():
            # 返回错误信息
            return Response(data={'code': 500, 'data': student.errors})
        # 校验通过，保存数据
        student.save()
        # 响应数据
        return Response(data={'code': 200, 'message': '增加成功', 'data': student.data})
class Dqdetailview(APIView):
    # authentication_classes = [TokenAuthtication]
    authentication_classes = []

    def get(self, request, pk):
        student = Diqu.objects.get(pk=pk)
        ser = EsdqModelSerializers(instance=student)
        return Response(ser.data)

    # 修改一个学生的信息
    def put(self, request, pk):
        print(request.data)
        instance = Diqu.objects.get(pk=pk)
        ser = EsdqModelSerializers(instance=instance, data=request.data)
        if not ser.is_valid():
            return Response(data={'code': 500, 'message': ser.errors})
        ser.save()
        return Response(data={'code': 200, 'message': '修改成功', 'data': ser.data})

    # 删除一个学生的信息
    def delete(self, request, pk):
        Diqu.objects.get(pk=pk).delete()
        return Response(data={'code': 200, 'message': '删除成功'})

# 景区管理
# 景区所有
class Jqview(APIView):
    # 单个禁用 token 验证
    authentication_classes = []
    def get(self, request):
        # 获取数据集（学生模型对象）
        students_data = Zufang.objects.all()
        pageNum = request.GET.get('pageNum', '1')
        pageSize = request.GET.get('pageSize', '10')
        # 后台过滤
        search_nick_term = request.GET.get('name', '')
        if search_nick_term:
            search_nick_term = search_nick_term.strip()
            students_data = students_data.filter(name__icontains=search_nick_term)
        # 自定义分页 过滤后再次分页
        paginator = Paginator(students_data, pageSize)
        page_obj = paginator.get_page(pageNum)
        # 拿到分页对象
        page_obj_dq = page_obj.object_list
        # 拿到总数
        page_obj_zs = paginator.count
        # 实例化序列化器，得到序列化器对象
        # 分页对象进行序列化
        ser = JqModelSerializers(instance=page_obj_dq, many=True)
        # 调用序列化器对象的data属性方法获取转换后的数据
        data = ser.data
        # 响应数据
        return Response(data={'code': 200, 'zs': page_obj_zs, 'data': data})

    def post(self, request):
        print(request.data)
        # 反序列化数据
        student = JqModelSerializers(data=request.data)
        # 校验不通过
        if not student.is_valid():
            # 返回错误信息
            return Response(data={'code': 500, 'data': student.errors})
        # 校验通过，保存数据
        student.save()
        # 响应数据
        return Response(data={'code': 200, 'message': '增加成功', 'data': student.data})
class Jqdetailview(APIView):
    authentication_classes = []

    def get(self, request, pk):
        student = Zufang.objects.get(pk=pk)
        ser = JqModelSerializers(instance=student)

        # 拿到相关推荐房源（同一个房东的其他房源）
        shangpin_fenlei = Zufang.objects.filter(maijia=student.maijia, is_shenhe='已审核').exclude(pk=pk)[:3]
        ser2 = JqModelSerializers(instance=shangpin_fenlei, many=True)

        return Response(data={'code': 200, 'data': ser.data,'data2':ser2.data})

    # 修改一个学生的信息
    def put(self, request, pk):
        sp_id = request.data.get('id', '')
        shenp_status = request.data.get('status', '')

        idleStatus = request.data.get('idleStatus', '')
        if shenp_status:
            if shenp_status == 1:
                Zufang.objects.filter(pk=sp_id).update(is_shenhe="已审核")
            else:
                Zufang.objects.filter(pk=sp_id).update(is_shenhe="未通过")
            return Response(data={'code': 200, 'message': '已审批'})

        if idleStatus:
            if idleStatus == 1:
                Zufang.objects.filter(pk=pk).update(zhuangtai="下架")
            else:
                Zufang.objects.filter(pk=pk).update(zhuangtai="上架")
            return Response(data={'code': 200, 'message': '已做处理'})

        instance = Zufang.objects.get(pk=pk)
        ser = JqModelSerializers(instance=instance, data=request.data)
        if not ser.is_valid():
            return Response(data={'code': 500, 'message': ser.errors})
        ser.save()
        return Response(data={'code': 200, 'message': '修改成功', 'data': ser.data})

    # 删除一个学生的信息
    def delete(self, request, pk):
        Zufang.objects.get(pk=pk).delete()
        return Response(data={'code': 200, 'message': '删除成功'})
# 地址
class Dzview(APIView):
    # 单个禁用 token 验证
    authentication_classes = []

    def get(self, request):
        # 获取数据集（学生模型对象）
        students_data = Addr.objects.all()
        pageNum = request.GET.get('pageNum', '1')
        pageSize = request.GET.get('pageSize', '10')

        # 前台地址过滤
        # userinfo = request.GET.get('username', '')
        # if userinfo:
        #     students_data = students_data.filter(username__icontains=userinfo)
        userInfoid = request.GET.get('userInfoid', '')
        if userInfoid:
            students_data = students_data.filter(shui_id=userInfoid)

        # 过滤
        search_nick_term = request.GET.get('title', '')
        if search_nick_term:
            search_nick_term = search_nick_term.strip()
            students_data = students_data.filter(title__icontains=search_nick_term)
        # 自定义分页 过滤后再次分页
        paginator = Paginator(students_data, pageSize)
        page_obj = paginator.get_page(pageNum)
        # 拿到分页对象
        page_obj_dq = page_obj.object_list
        # 拿到总数
        page_obj_zs = paginator.count
        # 实例化序列化器，得到序列化器对象
        # 分页对象进行序列化
        ser = DzModelSerializers(instance=page_obj_dq, many=True)
        # 调用序列化器对象的data属性方法获取转换后的数据
        data = ser.data

        # 响应数据
        return Response(data={'code': 200, 'zs': page_obj_zs, 'data': data})

    def post(self, request):
        print(request.data)
        # 反序列化数据
        student = DzModelSerializers(data=request.data)
        # 校验不通过
        if not student.is_valid():
            # 返回错误信息
            return Response(data={'code': 500, 'data': student.errors})
        # 校验通过，保存数据
        student.save()
        # 响应数据
        return Response(data={'code': 200, 'message': '增加成功', 'data': student.data})
class Dzdetailview(APIView):
    authentication_classes = []

    def get(self, request, pk):
        student = Addr.objects.get(pk=pk)
        ser = DzModelSerializers(instance=student)
        return Response(ser.data)

    # 修改一个学生的信息
    def put(self, request, pk):
        print(request.data)
        instance = Addr.objects.get(pk=pk)
        ser = DzModelSerializers(instance=instance, data=request.data)
        if not ser.is_valid():
            return Response(data={'code': 500, 'message': ser.errors})
        ser.save()
        return Response(data={'code': 200, 'message': '修改成功', 'data': ser.data})

    # 删除一个学生的信息
    def delete(self, request, pk):
        Addr.objects.get(pk=pk).delete()
        return Response(data={'code': 200, 'message': '删除成功'})

# 订单管理
class Ddview(APIView):
    # 单个禁用 token 验证
    authentication_classes = []

    def get(self, request):
        # 获取数据集（学生模型对象）
        students_data = Dingdan.objects.all()
        pageNum = request.GET.get('pageNum', '1')
        pageSize = request.GET.get('pageSize', '10')

        # 前台过滤-买家
        userInfoid = request.GET.get('userInfoid', '')
        order_mj_status = request.GET.get('order_mj_status', '')
        if userInfoid:
            students_data = students_data.filter(shui_id=userInfoid)

        # # 前台过滤-买家
        # userInfoid = request.GET.get('userInfoid', '')
        # order_mj_status = request.GET.get('order_mj_status', '')
        # if userInfoid:
        #     if order_mj_status == '3':
        #         students_data = students_data.filter(shui_id=userInfoid,fhzt='待发货')
        #     elif order_mj_status == '2':
        #         students_data = students_data.filter(shui_id=userInfoid,fhzt='待付款')
        #     elif order_mj_status == '4':
        #         students_data = students_data.filter(shui_id=userInfoid,fhzt='待收货')
        #     elif order_mj_status == '5':
        #         students_data = students_data.filter(shui_id=userInfoid,fhzt='已收货')
        #     elif order_mj_status == '6':
        #         students_data = students_data.filter(shui_id=userInfoid, fhzt='已退款')
        #
        # # 前台过滤卖家 待发货 已发货 已收货
        # maijia_mingcheng = request.GET.get('maijia_mingcheng', '')
        # order_status = request.GET.get('order_status', '')
        # if maijia_mingcheng:
        #     if order_status == '3':
        #         students_data = students_data.filter(maijia=maijia_mingcheng,fhzt='待发货')
        #     elif order_status == '4':
        #         students_data = students_data.filter(maijia=maijia_mingcheng,fhzt='待收货')
        #     elif order_status == '5':
        #         students_data = students_data.filter(maijia=maijia_mingcheng,fhzt='已收货')

        # 过滤
        search_nick_term = request.GET.get('title', '')
        if search_nick_term:
            search_nick_term = search_nick_term.strip()
            students_data = students_data.filter(title__icontains=search_nick_term)
        # 自定义分页 过滤后再次分页
        paginator = Paginator(students_data, pageSize)
        page_obj = paginator.get_page(pageNum)
        # 拿到分页对象
        page_obj_dq = page_obj.object_list
        # 拿到总数
        page_obj_zs = paginator.count
        # 实例化序列化器，得到序列化器对象
        # 分页对象进行序列化
        ser = DdModelSerializers(instance=page_obj_dq, many=True)
        # 调用序列化器对象的data属性方法获取转换后的数据
        data = ser.data

        # 响应数据
        return Response(data={'code': 200, 'zs': page_obj_zs, 'data': data})

    def post(self, request):
        print(request.data)
        
        # 检查库存
        zufang_id = request.data.get('zufang_id')
        title = request.data.get('title')
        
        zufang = None
        if zufang_id:
            try:
                zufang = Zufang.objects.get(pk=zufang_id)
            except Zufang.DoesNotExist:
                pass
        
        if not zufang and title:
            # 尝试通过标题查找（后备方案）
            zufang = Zufang.objects.filter(name=title).first()
            
        if zufang:
            if zufang.quantity <= 0:
                return Response(data={'code': 500, 'message': '手慢了，房间已订完！'})
            
            # 扣减库存
            zufang.quantity -= 1
            zufang.save()
            
            # 如果请求中没有zufang_id但我们找到了，最好补上（虽然前端Confirm.vue还未发送它，但后续会改）
            if not request.data.get('zufang_id'):
                request.data['zufang_id'] = zufang.id
        
        # 反序列化数据
        student = DdModelSerializers(data=request.data)
        # 校验不通过
        if not student.is_valid():
            # 返回错误信息
            return Response(data={'code': 500, 'data': student.errors})
        # 校验通过，保存数据
        student.save()
        # 响应数据
        return Response(data={'code': 200, 'message': '增加成功', 'data': student.data})
class Dddetailview(APIView):
    authentication_classes = []

    def get(self, request, pk):
        student = Dingdan.objects.get(pk=pk)
        ser = DdModelSerializers(instance=student)
        return Response(data={'code': 200, 'message': '消息如下', 'data': ser.data})

    # 修改一个学生的信息
    def put(self, request, pk):
        print(request.data)

        # 前台卖家发货
        idleStatus = request.data.get('idleStatus', '')
        order_cs_id = request.data.get('order_cs_id', '')

        # 前台修改订单状态
        order_id = request.data.get('order_id', '')
        orderStatus = request.data.get('orderStatus', '')
        phone = request.data.get('phone', '')
        addr = request.data.get('addr', '')

        # 这里是确认购买的时候需要把订单修改为待发货 前台提交来的 orderStatus 2
        if orderStatus:
            if orderStatus == 2:
                Dingdan.objects.filter(pk=order_id).update(fhzt='待发货',phone=phone,addr=addr)
                return Response(data={'code': 200, 'message': '已付款成功'})
            else:
                return Response(data={'code': 200, 'message': '已付款成功'})
        elif idleStatus:
            print(idleStatus,type(idleStatus))
            if idleStatus == 4:
                Dingdan.objects.filter(pk=order_cs_id).update(fhzt='待收货')
                return Response(data={'code': 200, 'message': '已发货'})
            elif idleStatus == 5:
                Dingdan.objects.filter(pk=order_cs_id).update(fhzt='已收货')
                # 交易完成，也算是一种结束，如果需要退房功能（比如完成入住后房间释放），可以在这里处理。
                # 但通常"退房"是指 check-out，房间变回可用。
                # 如果这里的"已收货"意味着入住结束，那么应该释放库存。
                # 假设"已收货" = "已入住/交易完成"，如果想实现循环利用，可以在这里 +1。
                # 但根据描述"不可能无限下单"，说明是总量控制。如果是酒店，应该是日期段控制。
                # 既然是简单数量，我们假设"已退款"或者是新增的"已退房"状态才释放。
                # 既然用户明确要求"退房的功能"，我们可以在"已收货"后提供"退房"按钮，或者直接用"已退款"逻辑。
                # 这里先把"已退款"作为释放库存的触发点。
                return Response(data={'code': 200, 'message': '已收货'})
            elif idleStatus == 6:
                Dingdan.objects.filter(pk=order_cs_id).update(fhzt='已退款')
                # 退款/退房 -> 释放库存
                order = Dingdan.objects.get(pk=order_cs_id)
                if order.zufang_id:
                     Zufang.objects.filter(pk=order.zufang_id).update(quantity=models.F('quantity') + 1)
                elif order.title:
                     Zufang.objects.filter(name=order.title).update(quantity=models.F('quantity') + 1)
                     
                return Response(data={'code': 200, 'message': '已退款/退房'})
            else:
                return Response(data={'code': 200, 'message': '已发货'})
        else:
            instance = Dingdan.objects.get(pk=pk)
            ser = DdModelSerializers(instance=instance, data=request.data)
            if not ser.is_valid():
                return Response(data={'code': 500, 'message': ser.errors})
            ser.save()
            return Response(data={'code': 200, 'message': '修改成功', 'data': ser.data})

    # 删除一个学生的信息
    def delete(self, request, pk):
        Dingdan.objects.get(pk=pk).delete()
        return Response(data={'code': 200, 'message': '删除成功'})

# 已审核房源（前台展示）
class Jqyshview(APIView):
    authentication_classes = []
    
    def get(self, request):
        students_data = Zufang.objects.filter(is_shenhe='已审核', zhuangtai='已上架')
        pageNum = request.GET.get('pageNum', '1')
        pageSize = request.GET.get('pageSize', '9')

        # 分类筛选（使用 fl 参数）
        fl = request.GET.get('fl', '')
        if fl and fl != '0':
            students_data = students_data.filter(fenlei_id=fl)

        # 地区筛选（使用 dq 参数）
        dq = request.GET.get('dq', '')
        if dq and dq != '0':
            students_data = students_data.filter(diqu_id=dq)

        # 名称搜索
        name = request.GET.get('name', '')
        if name:
            students_data = students_data.filter(name__icontains=name)

        paginator = Paginator(students_data, pageSize)
        page_obj = paginator.get_page(pageNum)
        page_obj_dq = page_obj.object_list
        page_obj_zs = paginator.count

        ser = JqModelSerializers(instance=page_obj_dq, many=True)
        data = ser.data

        return Response(data={'code': 200, 'zs': page_obj_zs, 'data': data})

# 热门景区（按浏览量排序）
class Jqhotview(APIView):
    authentication_classes = []

    def get(self, request):
        # 获取已审核且已上架的景区，按浏览量倒序排序
        students_data = Zufang.objects.filter(is_shenhe='已审核', zhuangtai='已上架').order_by('-collect_num')
        pageNum = request.GET.get('pageNum', '1')
        pageSize = request.GET.get('pageSize', '9')

        paginator = Paginator(students_data, pageSize)
        page_obj = paginator.get_page(pageNum)
        page_obj_dq = page_obj.object_list
        page_obj_zs = paginator.count

        ser = JqModelSerializers(instance=page_obj_dq, many=True)
        data = ser.data

        return Response(data={'code': 200, 'zs': page_obj_zs, 'data': data})

# 推荐景区（按收藏数排序）
class Jqratingview(APIView):
    authentication_classes = []

    def get(self, request):
        from django.db.models import Count, Q

        # 获取已审核且已上架的景区
        students_data = Zufang.objects.filter(is_shenhe='已审核', zhuangtai='已上架')

        # 手动统计每个景区的收藏数并排序
        jq_list = []
        for jq in students_data:
            collect_count = Shoucang.objects.filter(xiangqing_id=jq.id).count()
            jq.collect_count = collect_count
            jq_list.append(jq)

        # 按收藏数降序排序
        jq_list.sort(key=lambda x: x.collect_count, reverse=True)

        pageNum = int(request.GET.get('pageNum', '1'))
        pageSize = int(request.GET.get('pageSize', '9'))

        paginator = Paginator(jq_list, pageSize)
        page_obj = paginator.get_page(pageNum)
        page_obj_dq = page_obj.object_list
        page_obj_zs = paginator.count

        ser = JqModelSerializers(instance=page_obj_dq, many=True)
        data = ser.data

        return Response(data={'code': 200, 'zs': page_obj_zs, 'data': data})

# 轮播图管理
class Lbview(APIView):
    authentication_classes = []

    def get(self, request):
        students_data = Lunbotu.objects.all()
        pageNum = request.GET.get('pageNum', '1')
        pageSize = request.GET.get('pageSize', '10')
        
        paginator = Paginator(students_data, pageSize)
        page_obj = paginator.get_page(pageNum)
        page_obj_dq = page_obj.object_list
        page_obj_zs = paginator.count
        
        ser = LunbotuModelSerializers(instance=page_obj_dq, many=True)
        data = ser.data
        
        return Response(data={'code': 200, 'zs': page_obj_zs, 'data': data})
    
    def post(self, request):
        ser = LunbotuModelSerializers(data=request.data)
        if not ser.is_valid():
            return Response(data={'code': 500, 'data': ser.errors})
        ser.save()
        return Response(data={'code': 200, 'message': '增加成功', 'data': ser.data})

class Lbdetailview(APIView):
    authentication_classes = []
    
    def get(self, request, pk):
        student = Lunbotu.objects.get(pk=pk)
        ser = LunbotuModelSerializers(instance=student)
        return Response(ser.data)
    
    def put(self, request, pk):
        instance = Lunbotu.objects.get(pk=pk)
        ser = LunbotuModelSerializers(instance=instance, data=request.data)
        if not ser.is_valid():
            return Response(data={'code': 500, 'message': ser.errors})
        ser.save()
        return Response(data={'code': 200, 'message': '修改成功', 'data': ser.data})
    
    def delete(self, request, pk):
        Lunbotu.objects.get(pk=pk).delete()
        return Response(data={'code': 200, 'message': '删除成功'})

# 协同过滤推荐算法
class Xtglview(APIView):
    authentication_classes = []
    
    def get(self, request):
        # 简单推荐：返回浏览量最高的房源
        students_data = Zufang.objects.filter(is_shenhe='已审核', zhuangtai='已上架').order_by('-collect_num')
        pageNum = request.GET.get('pageNum', '1')
        pageSize = request.GET.get('pageSize', '9')
        userInfoid = request.GET.get('userInfoid', '')
        
        paginator = Paginator(students_data, pageSize)
        page_obj = paginator.get_page(pageNum)
        page_obj_dq = page_obj.object_list
        page_obj_zs = paginator.count
        
        ser = JqModelSerializers(instance=page_obj_dq, many=True)
        data = ser.data
        
        return Response(data={'code': 200, 'zs': page_obj_zs, 'data': data})

# 待审核房源
class Jqdshview(APIView):
    authentication_classes = []
    
    def get(self, request):
        students_data = Zufang.objects.filter(is_shenhe='待审核')
        pageNum = request.GET.get('pageNum', '1')
        pageSize = request.GET.get('pageSize', '10')
        
        paginator = Paginator(students_data, pageSize)
        page_obj = paginator.get_page(pageNum)
        page_obj_dq = page_obj.object_list
        page_obj_zs = paginator.count
        
        ser = JqModelSerializers(instance=page_obj_dq, many=True)
        data = ser.data
        
        return Response(data={'code': 200, 'zs': page_obj_zs, 'data': data})

# 收藏管理
class Scview(APIView):
    authentication_classes = []
    
    def get(self, request):
        students_data = Shoucang.objects.all()
        pageNum = request.GET.get('pageNum', '1')
        pageSize = request.GET.get('pageSize', '10')
        userInfoid = request.GET.get('userInfoid', '')
        
        if userInfoid:
            students_data = students_data.filter(shui_id=userInfoid)
        
        paginator = Paginator(students_data, pageSize)
        page_obj = paginator.get_page(pageNum)
        page_obj_dq = page_obj.object_list
        page_obj_zs = paginator.count
        
        ser = ShoucangModelSerializers(instance=page_obj_dq, many=True)
        data = ser.data
        
        return Response(data={'code': 200, 'zs': page_obj_zs, 'data': data})
    
    def post(self, request):
        ser = ShoucangModelSerializers(data=request.data)
        if not ser.is_valid():
            return Response(data={'code': 500, 'data': ser.errors})
        ser.save()
        return Response(data={'code': 200, 'message': '收藏成功', 'data': ser.data})

class Scdetailview(APIView):
    authentication_classes = []
    
    def get(self, request, pk):
        # 检查收藏状态
        xiangqing_id = request.GET.get('xiangqing_id', '')
        userInfoid = request.GET.get('userInfoid', '')
        
        if xiangqing_id and userInfoid:
            exists = Shoucang.objects.filter(xiangqing_id=xiangqing_id, shui_id=userInfoid).exists()
            return Response(data={'code': 200, 'is_favorite': exists})
        
        try:
            student = Shoucang.objects.get(pk=pk)
            ser = ShoucangModelSerializers(instance=student)
            return Response(ser.data)
        except Shoucang.DoesNotExist:
            return Response(data={'code': 404, 'message': '收藏不存在'})
    
    def put(self, request, pk):
        # 取消收藏
        xiangqing_id = request.data.get('xiangqing_id', '')
        userInfoid = request.data.get('userInfoid', '')
        
        if xiangqing_id and userInfoid:
            deleted_count = Shoucang.objects.filter(xiangqing_id=xiangqing_id, shui_id=userInfoid).delete()[0]
            if deleted_count > 0:
                return Response(data={'code': 200, 'message': '取消收藏成功'})
            else:
                return Response(data={'code': 200, 'message': '收藏不存在或已取消'})
        
        return Response(data={'code': 500, 'message': '参数错误'})
    
    def delete(self, request, pk):
        try:
            Shoucang.objects.get(pk=pk).delete()
            return Response(data={'code': 200, 'message': '删除成功'})
        except Shoucang.DoesNotExist:
            return Response(data={'code': 404, 'message': '收藏不存在'})

# 评论管理
class Plview(APIView):
    authentication_classes = []

    def get(self, request):
        # 只返回待审核的评论
        students_data = Pinglun.objects.filter(is_shenhe='待审核').order_by('-shijian')
        pageNum = request.GET.get('pageNum', '1')
        pageSize = request.GET.get('pageSize', '10')
        xiangqing_id = request.GET.get('xiangqing_id', '')

        if xiangqing_id:
            students_data = students_data.filter(xiangqing_id=xiangqing_id)

        paginator = Paginator(students_data, pageSize)
        page_obj = paginator.get_page(pageNum)
        page_obj_dq = page_obj.object_list
        page_obj_zs = paginator.count

        ser = PinglunModelSerializers(instance=page_obj_dq, many=True)
        data = ser.data

        return Response(data={'code': 200, 'zs': page_obj_zs, 'data': data})
    
    def post(self, request):
        ser = PinglunModelSerializers(data=request.data)
        if not ser.is_valid():
            return Response(data={'code': 500, 'data': ser.errors})
        ser.save()
        return Response(data={'code': 200, 'message': '评论成功', 'data': ser.data})

class Pldetailview(APIView):
    authentication_classes = []
    
    def get(self, request, pk):
        student = Pinglun.objects.get(pk=pk)
        ser = PinglunModelSerializers(instance=student)
        return Response(ser.data)
    
    def put(self, request, pk):
        instance = Pinglun.objects.get(pk=pk)
        ser = PinglunModelSerializers(instance=instance, data=request.data, partial=True)
        if not ser.is_valid():
            return Response(data={'code': 500, 'message': ser.errors})
        ser.save()
        return Response(data={'code': 200, 'message': '修改成功', 'data': ser.data})
    
    def delete(self, request, pk):
        Pinglun.objects.get(pk=pk).delete()
        return Response(data={'code': 200, 'message': '删除成功'})

# 已审核评论
class Plyshview(APIView):
    authentication_classes = []
    
    def get(self, request):
        students_data = Pinglun.objects.filter(is_shenhe='已审核')
        pageNum = request.GET.get('pageNum', '1')
        pageSize = request.GET.get('pageSize', '10')
        xiangqing_id = request.GET.get('xiangqing_id', '')
        spid = request.GET.get('spid', '') # Accept spid as well
        
        if xiangqing_id:
            students_data = students_data.filter(xiangqing_id=xiangqing_id)
        elif spid:
             students_data = students_data.filter(xiangqing_id=spid)
        
        paginator = Paginator(students_data, pageSize)
        page_obj = paginator.get_page(pageNum)
        page_obj_dq = page_obj.object_list
        page_obj_zs = paginator.count
        
        ser = PinglunModelSerializers(instance=page_obj_dq, many=True)
        data = ser.data
        
        return Response(data={'code': 200, 'zs': page_obj_zs, 'data': data})

# 全部评论（用于管理）
class Qbplview(APIView):
    authentication_classes = []
    
    def get(self, request):
        students_data = Pinglun.objects.all().order_by('-shijian')
        pageNum = request.GET.get('pageNum', '1')
        pageSize = request.GET.get('pageSize', '10')
        
        paginator = Paginator(students_data, pageSize)
        page_obj = paginator.get_page(pageNum)
        page_obj_dq = page_obj.object_list
        page_obj_zs = paginator.count
        
        ser = PinglunModelSerializers(instance=page_obj_dq, many=True)
        data = ser.data
        
        return Response(data={'code': 200, 'zs': page_obj_zs, 'data': data})


# 图片上传接口
class ImageUploadView(APIView):
    def post(self, request):
        ret = {
            "data": {},
            "meta": {
                "status": 200,
                "message": "上传成功"
            }
        }
        try:
            file = request.FILES.get('file')
            if not file:
                ret["meta"]["status"] = 400
                ret["meta"]["message"] = "未找到上传文件"
                return Response(ret)

            # 获取文件扩展名
            file_ext = os.path.splitext(file.name)[1]
            # 生成新文件名（使用时间戳）
            import time
            new_filename = str(int(time.time())) + file_ext

            # 保存文件到upimg目录
            upload_path = os.path.join(settings.BASE_DIR, 'upimg', new_filename)

            with open(upload_path, 'wb+') as destination:
                for chunk in file.chunks():
                    destination.write(chunk)

            ret["data"]["file"] = new_filename
            ret["meta"]["status"] = 200
            ret["meta"]["message"] = "上传成功"

        except Exception as e:
            ret["meta"]["status"] = 500
            ret["meta"]["message"] = f"上传失败: {str(e)}"

        return Response(ret)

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
        
        # 房源数量图表数据 (显示每个房源的数量)
        hotels = Zufang.objects.all()[:10] # 取前10个，避免图表拥挤
        categories = [h.name for h in hotels]
        category_counts = [h.quantity for h in hotels]
        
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
