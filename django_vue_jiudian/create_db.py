import pymysql

try:
    connection = pymysql.connect(
        host='127.0.0.1',
        port=3306,
        user='root',
        password='root'
    )
    
    cursor = connection.cursor()
    cursor.execute("CREATE DATABASE IF NOT EXISTS dvjiudian CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci")
    print("数据库 'dvjiudian' 创建成功！")
    
    cursor.close()
    connection.close()
    
except Exception as e:
    print(f"创建数据库失败: {e}")
