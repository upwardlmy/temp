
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
