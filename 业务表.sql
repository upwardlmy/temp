/*
   说明：仅包含酒店推荐系统的业务逻辑表（dvjiudian_ 系列）。
   优化点：缩减冗余字段长度、优化财务/计数类型、完善字段含义注释。
*/

SET FOREIGN_KEY_CHECKS=0;

/* ---------------------------------------------------------
   1. Table: dvjiudian_diqu (地区信息表)
--------------------------------------------------------- */
DROP TABLE IF EXISTS `dvjiudian_diqu`;
CREATE TABLE `dvjiudian_diqu` (
  `id` bigint NOT NULL AUTO_INCREMENT /* 地区主键ID */,
  `mingcheng` varchar(20) NOT NULL /* 地区名称（如：北京、上海） */,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=9 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/* ---------------------------------------------------------
   2. Table: dvjiudian_fenlei (酒店分类表)
--------------------------------------------------------- */
DROP TABLE IF EXISTS `dvjiudian_fenlei`;
CREATE TABLE `dvjiudian_fenlei` (
  `id` bigint NOT NULL AUTO_INCREMENT /* 分类主键ID */,
  `mingcheng` varchar(10) NOT NULL /* 分类名称（如：经济型、豪华型） */,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/* ---------------------------------------------------------
   3. Table: dvjiudian_chushou (房东/酒店发布者信息表)
--------------------------------------------------------- */
DROP TABLE IF EXISTS `dvjiudian_chushou`;
CREATE TABLE `dvjiudian_chushou` (
  `id` bigint NOT NULL AUTO_INCREMENT /* 房东主键ID */,
  `username` varchar(20) DEFAULT NULL /* 房东登录账号 */,
  `password` varchar(20) DEFAULT NULL /* 登录密码（支持哈希加密长度） */,
  `img_url` varchar(255) DEFAULT NULL /* 房东头像图片地址 */,
  `jianjie` varchar(255) DEFAULT NULL /* 房东个人或酒店简介 */,
  `shouji` char(11) NOT NULL /* 联系手机号（中国标准11位） */,
  PRIMARY KEY (`id`),
  UNIQUE KEY `username` (`username`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/* ---------------------------------------------------------
   4. Table: dvjiudian_goumai (租客/酒店客户信息表)
--------------------------------------------------------- */
DROP TABLE IF EXISTS `dvjiudian_goumai`;
CREATE TABLE `dvjiudian_goumai` (
  `id` bigint NOT NULL AUTO_INCREMENT /* 租客主键ID */,
  `username` varchar(20) DEFAULT NULL /* 租客登录账号 */,
  `password` varchar(20) DEFAULT NULL /* 登录密码 */,
  `img_url` varchar(255) DEFAULT NULL /* 租客头像图片地址 */,
  `jianjie` varchar(255) DEFAULT NULL /* 租客个人备注或简介 */,
  `shouji` char(11) NOT NULL /* 租客联系手机号 */,
  PRIMARY KEY (`id`),
  UNIQUE KEY `username` (`username`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/* ---------------------------------------------------------
   5. Table: dvjiudian_guanli (管理员信息表)
--------------------------------------------------------- */
DROP TABLE IF EXISTS `dvjiudian_guanli`;
CREATE TABLE `dvjiudian_guanli` (
  `id` bigint NOT NULL AUTO_INCREMENT /* 管理员主键ID */,
  `username` varchar(20) NOT NULL /* 管理员后台登录账号 */,
  `password` varchar(20) NOT NULL /* 管理员登录密码 */,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/* ---------------------------------------------------------
   6. Table: dvjiudian_zufang (酒店客房/房源详情表)
--------------------------------------------------------- */
DROP TABLE IF EXISTS `dvjiudian_zufang`;
CREATE TABLE `dvjiudian_zufang` (
  `id` bigint NOT NULL AUTO_INCREMENT /* 客房主键ID */,
  `name` varchar(50) NOT NULL /* 房间标题名称（如：豪华海景大床房） */,
  `price` decimal(7,2) NOT NULL /* 每晚单价（优化为精确的decimal类型） */,
  `dizhi` varchar(255) DEFAULT NULL /* 酒店具体详细地理位置 */,
  `fbsj` date DEFAULT NULL /* 房源发布时间 */,
  `chaoxiang` varchar(5) DEFAULT NULL /* 房间窗户朝向 */,
  `louceng` varchar(5) DEFAULT NULL /* 房间所在楼层 */,
  `img_url` varchar(255) DEFAULT NULL /* 房间宣传主图地址 */,
  `jianjie` longtext NOT NULL /* 房间详细介绍及配套设施说明 */,
  `zhuangtai` varchar(5) DEFAULT '已上架' /* 客房状态（如：已上架、已下架） */,
  `is_shenhe` varchar(5) DEFAULT '待审核' /* 后台审核状态（如：已审核、待审核） */,
  `collect_num` int DEFAULT '0' /* 累计收藏数量（由varchar优化为int） */,
  `maijia_id` bigint NOT NULL /* 关联的房东ID */,
  `dengji` varchar(5) DEFAULT NULL /* 客房等级/星级备注 */,
  `diqu_id` bigint DEFAULT NULL /* 关联的地区ID */,
  `fenlei_id` bigint DEFAULT NULL /* 关联的分类ID */,
  PRIMARY KEY (`id`),
  KEY `fk_zufang_maijia` (`maijia_id`),
  KEY `fk_zufang_diqu` (`diqu_id`),
  KEY `fk_zufang_fenlei` (`fenlei_id`),
  CONSTRAINT `fk_zufang_diqu` FOREIGN KEY (`diqu_id`) REFERENCES `dvjiudian_diqu` (`id`),
  CONSTRAINT `fk_zufang_fenlei` FOREIGN KEY (`fenlei_id`) REFERENCES `dvjiudian_fenlei` (`id`),
  CONSTRAINT `fk_zufang_maijia` FOREIGN KEY (`maijia_id`) REFERENCES `dvjiudian_chushou` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/* ---------------------------------------------------------
   7. Table: dvjiudian_addr (联系人信息/收货地址表)
--------------------------------------------------------- */
DROP TABLE IF EXISTS `dvjiudian_addr`;
CREATE TABLE `dvjiudian_addr` (
  `id` bigint NOT NULL AUTO_INCREMENT /* 地址主键ID */,
  `username` varchar(20) DEFAULT NULL /* 联系人姓名 */,
  `shouji` char(11) DEFAULT NULL /* 联系人手机号 */,
  `addr` varchar(255) DEFAULT NULL /* 详细联系地址 */,
  `shui_id` bigint NOT NULL /* 所属租客的用户ID */,
  PRIMARY KEY (`id`),
  KEY `fk_addr_goumai` (`shui_id`),
  CONSTRAINT `fk_addr_goumai` FOREIGN KEY (`shui_id`) REFERENCES `dvjiudian_goumai` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/* ---------------------------------------------------------
   8. Table: dvjiudian_dingdan (酒店预订订单表)
--------------------------------------------------------- */
DROP TABLE IF EXISTS `dvjiudian_dingdan`;
CREATE TABLE `dvjiudian_dingdan` (
  `id` bigint NOT NULL AUTO_INCREMENT /* 订单主键ID */,
  `gmsj` date DEFAULT NULL /* 订单创建/购买时间 */,
  `maijia` varchar(20) DEFAULT NULL /* 关联的房东用户名 */,
  `title` varchar(50) DEFAULT NULL /* 预订的客房标题 */,
  `img_url` varchar(255) DEFAULT NULL /* 预订客房的缩略图地址 */,
  `price` decimal(7,2) NOT NULL /* 订单最终支付金额 */,
  `zfzt` varchar(5) DEFAULT '待支付' /* 支付状态（待支付、已支付、已取消） */,
  `phone` char(11) DEFAULT NULL /* 下单时留下的联系电话 */,
  `addr` varchar(255) DEFAULT NULL /* 下单时填写的联系地址 */,
  `shui_id` bigint NOT NULL /* 下单租客的用户ID */,
  PRIMARY KEY (`id`),
  KEY `fk_dingdan_goumai` (`shui_id`),
  CONSTRAINT `fk_dingdan_goumai` FOREIGN KEY (`shui_id`) REFERENCES `dvjiudian_goumai` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/* ---------------------------------------------------------
   9. Table: dvjiudian_lunbotu (首页轮播图配置表)
--------------------------------------------------------- */
DROP TABLE IF EXISTS `dvjiudian_lunbotu`;
CREATE TABLE `dvjiudian_lunbotu` (
  `id` bigint NOT NULL AUTO_INCREMENT /* 图片ID */,
  `img_url` varchar(255) DEFAULT NULL /* 轮播图片存放路径或网络地址 */,
  `title` varchar(50) DEFAULT NULL /* 图片标题或跳转描述 */,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/* ---------------------------------------------------------
   10. Table: dvjiudian_pinglun (客房评论表)
--------------------------------------------------------- */
DROP TABLE IF EXISTS `dvjiudian_pinglun`;
CREATE TABLE `dvjiudian_pinglun` (
  `id` bigint NOT NULL AUTO_INCREMENT /* 评论主键ID */,
  `xiangqing_id` int NOT NULL /* 被评论的客房ID */,
  `neirong` longtext NOT NULL /* 评论正文内容 */,
  `shijian` datetime(6) NOT NULL /* 评论发表的详细时间 */,
  `is_shenhe` varchar(5) NOT NULL DEFAULT '待审核' /* 评论是否通过审核 */,
  `shui_id` bigint NOT NULL /* 发表评论的租客ID */,
  PRIMARY KEY (`id`),
  KEY `fk_pinglun_goumai` (`shui_id`),
  CONSTRAINT `fk_pinglun_goumai` FOREIGN KEY (`shui_id`) REFERENCES `dvjiudian_goumai` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/* ---------------------------------------------------------
   11. Table: dvjiudian_shoucang (用户收藏表)
--------------------------------------------------------- */
DROP TABLE IF EXISTS `dvjiudian_shoucang`;
CREATE TABLE `dvjiudian_shoucang` (
  `id` bigint NOT NULL AUTO_INCREMENT /* 收藏记录ID */,
  `xiangqing_id` int NOT NULL /* 被收藏的客房ID */,
  `shui_id` bigint NOT NULL /* 执行收藏操作的租客ID */,
  PRIMARY KEY (`id`),
  KEY `fk_shoucang_goumai` (`shui_id`),
  CONSTRAINT `fk_shoucang_goumai` FOREIGN KEY (`shui_id`) REFERENCES `dvjiudian_goumai` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

SET FOREIGN_KEY_CHECKS=1;