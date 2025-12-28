/*
SQLyog Ultimate v13.1.1 (64 bit)
MySQL - 8.0.41 : Database - dvjiudian
*********************************************************************
*/

/*!40101 SET NAMES utf8 */;

/*!40101 SET SQL_MODE=''*/;

/*!40014 SET @OLD_UNIQUE_CHECKS=@@UNIQUE_CHECKS, UNIQUE_CHECKS=0 */;
/*!40014 SET @OLD_FOREIGN_KEY_CHECKS=@@FOREIGN_KEY_CHECKS, FOREIGN_KEY_CHECKS=0 */;
/*!40101 SET @OLD_SQL_MODE=@@SQL_MODE, SQL_MODE='NO_AUTO_VALUE_ON_ZERO' */;
/*!40111 SET @OLD_SQL_NOTES=@@SQL_NOTES, SQL_NOTES=0 */;
CREATE DATABASE /*!32312 IF NOT EXISTS*/`dvjiudian` /*!40100 DEFAULT CHARACTER SET utf8mb4 COLLATE utf8mb4_general_ci */ /*!80016 DEFAULT ENCRYPTION='N' */;

USE `dvjiudian`;

/*Table structure for table `auth_group` */

DROP TABLE IF EXISTS `auth_group`;

CREATE TABLE `auth_group` (
  `id` int NOT NULL AUTO_INCREMENT, /* 组ID */
  `name` varchar(150) COLLATE utf8mb4_general_ci NOT NULL, /* 组名称 */
  PRIMARY KEY (`id`),
  UNIQUE KEY `name` (`name`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `auth_group` */

/*Table structure for table `auth_group_permissions` */

DROP TABLE IF EXISTS `auth_group_permissions`;

CREATE TABLE `auth_group_permissions` (
  `id` bigint NOT NULL AUTO_INCREMENT, /* 主键ID */
  `group_id` int NOT NULL, /* 组ID */
  `permission_id` int NOT NULL, /* 权限ID */
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_group_permissions_group_id_permission_id_0cd325b0_uniq` (`group_id`,`permission_id`),
  KEY `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` (`permission_id`),
  CONSTRAINT `auth_group_permissio_permission_id_84c5c92e_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  CONSTRAINT `auth_group_permissions_group_id_b120cbf9_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `auth_group_permissions` */

/*Table structure for table `auth_permission` */

DROP TABLE IF EXISTS `auth_permission`;

CREATE TABLE `auth_permission` (
  `id` int NOT NULL AUTO_INCREMENT, /* 权限ID */
  `name` varchar(255) COLLATE utf8mb4_general_ci NOT NULL, /* 权限名称 */
  `content_type_id` int NOT NULL, /* 内容类型ID */
  `codename` varchar(100) COLLATE utf8mb4_general_ci NOT NULL, /* 权限代码 */
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_permission_content_type_id_codename_01ab375a_uniq` (`content_type_id`,`codename`),
  CONSTRAINT `auth_permission_content_type_id_2f476e4b_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=69 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `auth_permission` */

insert  into `auth_permission`(`id`,`name`,`content_type_id`,`codename`) values 
(1,'Can add log entry',1,'add_logentry'),
(2,'Can change log entry',1,'change_logentry'),
(3,'Can delete log entry',1,'delete_logentry'),
(4,'Can view log entry',1,'view_logentry'),
(5,'Can add permission',2,'add_permission'),
(6,'Can change permission',2,'change_permission'),
(7,'Can delete permission',2,'delete_permission'),
(8,'Can view permission',2,'view_permission'),
(9,'Can add group',3,'add_group'),
(10,'Can change group',3,'change_group'),
(11,'Can delete group',3,'delete_group'),
(12,'Can view group',3,'view_group'),
(13,'Can add user',4,'add_user'),
(14,'Can change user',4,'change_user'),
(15,'Can delete user',4,'delete_user'),
(16,'Can view user',4,'view_user'),
(17,'Can add content type',5,'add_contenttype'),
(18,'Can change content type',5,'change_contenttype'),
(19,'Can delete content type',5,'delete_contenttype'),
(20,'Can view content type',5,'view_contenttype'),
(21,'Can add session',6,'add_session'),
(22,'Can change session',6,'change_session'),
(23,'Can delete session',6,'delete_session'),
(24,'Can view session',6,'view_session'),
(25,'Can add diqu',7,'add_diqu'),
(26,'Can change diqu',7,'change_diqu'),
(27,'Can delete diqu',7,'delete_diqu'),
(28,'Can view diqu',7,'view_diqu'),
(29,'Can add fenlei',8,'add_fenlei'),
(30,'Can change fenlei',8,'change_fenlei'),
(31,'Can delete fenlei',8,'delete_fenlei'),
(32,'Can view fenlei',8,'view_fenlei'),
(33,'Can add guanli',9,'add_guanli'),
(34,'Can change guanli',9,'change_guanli'),
(35,'Can delete guanli',9,'delete_guanli'),
(36,'Can view guanli',9,'view_guanli'),
(37,'Can add dingdan',10,'add_dingdan'),
(38,'Can change dingdan',10,'change_dingdan'),
(39,'Can delete dingdan',10,'delete_dingdan'),
(40,'Can view dingdan',10,'view_dingdan'),
(41,'Can add addr',11,'add_addr'),
(42,'Can change addr',11,'change_addr'),
(43,'Can delete addr',11,'delete_addr'),
(44,'Can view addr',11,'view_addr'),
(45,'Can add goumai',12,'add_goumai'),
(46,'Can change goumai',12,'change_goumai'),
(47,'Can delete goumai',12,'delete_goumai'),
(48,'Can view goumai',12,'view_goumai'),
(49,'Can add zufang',13,'add_zufang'),
(50,'Can change zufang',13,'change_zufang'),
(51,'Can delete zufang',13,'delete_zufang'),
(52,'Can view zufang',13,'view_zufang'),
(53,'Can add chushou',14,'add_chushou'),
(54,'Can change chushou',14,'change_chushou'),
(55,'Can delete chushou',14,'delete_chushou'),
(56,'Can view chushou',14,'view_chushou'),
(57,'Can add lunbotu',15,'add_lunbotu'),
(58,'Can change lunbotu',15,'change_lunbotu'),
(59,'Can delete lunbotu',15,'delete_lunbotu'),
(60,'Can view lunbotu',15,'view_lunbotu'),
(61,'Can add pinglun',16,'add_pinglun'),
(62,'Can change pinglun',16,'change_pinglun'),
(63,'Can delete pinglun',16,'delete_pinglun'),
(64,'Can view pinglun',16,'view_pinglun'),
(65,'Can add shoucang',17,'add_shoucang'),
(66,'Can change shoucang',17,'change_shoucang'),
(67,'Can delete shoucang',17,'delete_shoucang'),
(68,'Can view shoucang',17,'view_shoucang');

/*Table structure for table `auth_user` */

DROP TABLE IF EXISTS `auth_user`;

CREATE TABLE `auth_user` (
  `id` int NOT NULL AUTO_INCREMENT, /* 用户ID */
  `password` varchar(128) COLLATE utf8mb4_general_ci NOT NULL, /* 密码 */
  `last_login` datetime(6) DEFAULT NULL, /* 最后登录时间 */
  `is_superuser` tinyint(1) NOT NULL, /* 是否超级管理员 */
  `username` varchar(150) COLLATE utf8mb4_general_ci NOT NULL, /* 用户名 */
  `first_name` varchar(150) COLLATE utf8mb4_general_ci NOT NULL, /* 名 */
  `last_name` varchar(150) COLLATE utf8mb4_general_ci NOT NULL, /* 姓 */
  `email` varchar(254) COLLATE utf8mb4_general_ci NOT NULL, /* 邮箱地址 */
  `is_staff` tinyint(1) NOT NULL, /* 是否职员 */
  `is_active` tinyint(1) NOT NULL, /* 是否激活 */
  `date_joined` datetime(6) NOT NULL, /* 加入时间 */
  PRIMARY KEY (`id`),
  UNIQUE KEY `username` (`username`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `auth_user` */

/*Table structure for table `auth_user_groups` */

DROP TABLE IF EXISTS `auth_user_groups`;

CREATE TABLE `auth_user_groups` (
  `id` bigint NOT NULL AUTO_INCREMENT, /* 主键ID */
  `user_id` int NOT NULL, /* 用户ID */
  `group_id` int NOT NULL, /* 组ID */
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_user_groups_user_id_group_id_94350c0c_uniq` (`user_id`,`group_id`),
  KEY `auth_user_groups_group_id_97559544_fk_auth_group_id` (`group_id`),
  CONSTRAINT `auth_user_groups_group_id_97559544_fk_auth_group_id` FOREIGN KEY (`group_id`) REFERENCES `auth_group` (`id`),
  CONSTRAINT `auth_user_groups_user_id_6a12ed8b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `auth_user_groups` */

/*Table structure for table `auth_user_user_permissions` */

DROP TABLE IF EXISTS `auth_user_user_permissions`;

CREATE TABLE `auth_user_user_permissions` (
  `id` bigint NOT NULL AUTO_INCREMENT, /* 主键ID */
  `user_id` int NOT NULL, /* 用户ID */
  `permission_id` int NOT NULL, /* 权限ID */
  PRIMARY KEY (`id`),
  UNIQUE KEY `auth_user_user_permissions_user_id_permission_id_14a6b632_uniq` (`user_id`,`permission_id`),
  KEY `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` (`permission_id`),
  CONSTRAINT `auth_user_user_permi_permission_id_1fbb5f2c_fk_auth_perm` FOREIGN KEY (`permission_id`) REFERENCES `auth_permission` (`id`),
  CONSTRAINT `auth_user_user_permissions_user_id_a95ead1b_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `auth_user_user_permissions` */

/*Table structure for table `django_admin_log` */

DROP TABLE IF EXISTS `django_admin_log`;

CREATE TABLE `django_admin_log` (
  `id` int NOT NULL AUTO_INCREMENT,
  `action_time` datetime(6) NOT NULL,
  `object_id` longtext COLLATE utf8mb4_general_ci,
  `object_repr` varchar(200) COLLATE utf8mb4_general_ci NOT NULL,
  `action_flag` smallint unsigned NOT NULL,
  `change_message` longtext COLLATE utf8mb4_general_ci NOT NULL,
  `content_type_id` int DEFAULT NULL,
  `user_id` int NOT NULL,
  PRIMARY KEY (`id`),
  KEY `django_admin_log_content_type_id_c4bce8eb_fk_django_co` (`content_type_id`),
  KEY `django_admin_log_user_id_c564eba6_fk_auth_user_id` (`user_id`),
  CONSTRAINT `django_admin_log_content_type_id_c4bce8eb_fk_django_co` FOREIGN KEY (`content_type_id`) REFERENCES `django_content_type` (`id`),
  CONSTRAINT `django_admin_log_user_id_c564eba6_fk_auth_user_id` FOREIGN KEY (`user_id`) REFERENCES `auth_user` (`id`),
  CONSTRAINT `django_admin_log_chk_1` CHECK ((`action_flag` >= 0))
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `django_admin_log` */

/*Table structure for table `django_content_type` */

DROP TABLE IF EXISTS `django_content_type`;

CREATE TABLE `django_content_type` (
  `id` int NOT NULL AUTO_INCREMENT,
  `app_label` varchar(100) COLLATE utf8mb4_general_ci NOT NULL,
  `model` varchar(100) COLLATE utf8mb4_general_ci NOT NULL,
  PRIMARY KEY (`id`),
  UNIQUE KEY `django_content_type_app_label_model_76bd3d3b_uniq` (`app_label`,`model`)
) ENGINE=InnoDB AUTO_INCREMENT=18 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `django_content_type` */

insert  into `django_content_type`(`id`,`app_label`,`model`) values 
(1,'admin','logentry'),
(3,'auth','group'),
(2,'auth','permission'),
(4,'auth','user'),
(5,'contenttypes','contenttype'),
(11,'dvjiudian','addr'),
(14,'dvjiudian','chushou'),
(10,'dvjiudian','dingdan'),
(7,'dvjiudian','diqu'),
(8,'dvjiudian','fenlei'),
(12,'dvjiudian','goumai'),
(9,'dvjiudian','guanli'),
(15,'dvjiudian','lunbotu'),
(16,'dvjiudian','pinglun'),
(17,'dvjiudian','shoucang'),
(13,'dvjiudian','zufang'),
(6,'sessions','session');

/*Table structure for table `django_migrations` */

DROP TABLE IF EXISTS `django_migrations`;

CREATE TABLE `django_migrations` (
  `id` bigint NOT NULL AUTO_INCREMENT,
  `app` varchar(255) COLLATE utf8mb4_general_ci NOT NULL,
  `name` varchar(255) COLLATE utf8mb4_general_ci NOT NULL,
  `applied` datetime(6) NOT NULL,
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=24 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `django_migrations` */

insert  into `django_migrations`(`id`,`app`,`name`,`applied`) values 
(1,'contenttypes','0001_initial','2025-10-15 08:38:58.941058'),
(2,'auth','0001_initial','2025-10-15 08:39:00.039370'),
(3,'admin','0001_initial','2025-10-15 08:39:00.280766'),
(4,'admin','0002_logentry_remove_auto_add','2025-10-15 08:39:00.287765'),
(5,'admin','0003_logentry_add_action_flag_choices','2025-10-15 08:39:00.299289'),
(6,'contenttypes','0002_remove_content_type_name','2025-10-15 08:39:00.425971'),
(7,'auth','0002_alter_permission_name_max_length','2025-10-15 08:39:00.513058'),
(8,'auth','0003_alter_user_email_max_length','2025-10-15 08:39:00.535468'),
(9,'auth','0004_alter_user_username_opts','2025-10-15 08:39:00.543611'),
(10,'auth','0005_alter_user_last_login_null','2025-10-15 08:39:00.618754'),
(11,'auth','0006_require_contenttypes_0002','2025-10-15 08:39:00.626778'),
(12,'auth','0007_alter_validators_add_error_messages','2025-10-15 08:39:00.634285'),
(13,'auth','0008_alter_user_username_max_length','2025-10-15 08:39:00.719600'),
(14,'auth','0009_alter_user_last_name_max_length','2025-10-15 08:39:00.822871'),
(15,'auth','0010_alter_group_name_max_length','2025-10-15 08:39:00.846894'),
(16,'auth','0011_update_proxy_permissions','2025-10-15 08:39:00.855395'),
(17,'auth','0012_alter_user_first_name_max_length','2025-10-15 08:39:00.942695'),
(18,'sessions','0001_initial','2025-10-15 08:39:01.010817'),
(19,'dvjiudian','0001_initial','2025-10-15 08:46:20.675577'),
(20,'dvjiudian','0002_lunbotu','2025-10-15 09:17:53.140064'),
(21,'dvjiudian','0003_pinglun_shoucang','2025-10-15 15:42:51.424896'),
(22,'dvjiudian','0004_auto_20251206_1542','2025-12-06 07:42:47.529983');

/*Table structure for table `django_session` */

DROP TABLE IF EXISTS `django_session`;

CREATE TABLE `django_session` (
  `session_key` varchar(40) COLLATE utf8mb4_general_ci NOT NULL,
  `session_data` longtext COLLATE utf8mb4_general_ci NOT NULL,
  `expire_date` datetime(6) NOT NULL,
  PRIMARY KEY (`session_key`),
  KEY `django_session_expire_date_a5c62663` (`expire_date`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `django_session` */

/*Table structure for table `dvjiudian_addr` */

DROP TABLE IF EXISTS `dvjiudian_addr`;

CREATE TABLE `dvjiudian_addr` (
  `id` bigint NOT NULL AUTO_INCREMENT, /* 主键 */
  `username` varchar(50) COLLATE utf8mb4_general_ci DEFAULT NULL, /* 收货人姓名 */
  `shouji` varchar(20) COLLATE utf8mb4_general_ci DEFAULT NULL, /* 收货人手机 */
  `addr` varchar(255) COLLATE utf8mb4_general_ci DEFAULT NULL, /* 收货地址 */
  `shui_id` bigint NOT NULL, /* 关联用户ID */
  PRIMARY KEY (`id`),
  KEY `dvjiudian_addr_shui_id_ebbccd80_fk_dvjiudian_goumai_id` (`shui_id`),
  CONSTRAINT `dvjiudian_addr_shui_id_ebbccd80_fk_dvjiudian_goumai_id` FOREIGN KEY (`shui_id`) REFERENCES `dvjiudian_goumai` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `dvjiudian_addr` */

insert  into `dvjiudian_addr`(`id`,`username`,`shouji`,`addr`,`shui_id`) values 
(1,'lmy','19856888888','anhui',1);

/*Table structure for table `dvjiudian_chushou` */

DROP TABLE IF EXISTS `dvjiudian_chushou`;

CREATE TABLE `dvjiudian_chushou` (
  `id` bigint NOT NULL AUTO_INCREMENT, /* 主键 */
  `username` varchar(50) COLLATE utf8mb4_general_ci DEFAULT NULL, /* 姓名 */
  `password` varchar(255) COLLATE utf8mb4_general_ci DEFAULT NULL, /* 密码 */
  `img_url` varchar(255) COLLATE utf8mb4_general_ci DEFAULT NULL, /* 头像 */
  `jianjie` varchar(255) COLLATE utf8mb4_general_ci DEFAULT NULL, /* 简介 */
  `shouji` varchar(20) COLLATE utf8mb4_general_ci NOT NULL, /* 手机 */
  PRIMARY KEY (`id`),
  UNIQUE KEY `username` (`username`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `dvjiudian_chushou` */

insert  into `dvjiudian_chushou`(`id`,`username`,`password`,`img_url`,`jianjie`,`shouji`) values 
(1,'landlord','landlord123','1765007373.jpg','房东','18888888888');

/*Table structure for table `dvjiudian_dingdan` */

DROP TABLE IF EXISTS `dvjiudian_dingdan`;

CREATE TABLE `dvjiudian_dingdan` (
  `id` bigint NOT NULL AUTO_INCREMENT, /* 主键 */
  `gmsj` date DEFAULT NULL, /* 购买时间 */
  `maijia` varchar(50) COLLATE utf8mb4_general_ci DEFAULT NULL, /* 卖家 */
  `title` varchar(100) COLLATE utf8mb4_general_ci DEFAULT NULL, /* 商品名称 */
  `img_url` varchar(255) COLLATE utf8mb4_general_ci DEFAULT NULL, /* 图片 */
  `price` double NOT NULL, /* 价格 */
  `zfzt` varchar(50) COLLATE utf8mb4_general_ci DEFAULT NULL, /* 支付状态 */
  `phone` varchar(20) COLLATE utf8mb4_general_ci DEFAULT NULL, /* 手机号 */
  `addr` varchar(255) COLLATE utf8mb4_general_ci DEFAULT NULL, /* 地址 */
  `shui_id` bigint NOT NULL, /* 买家ID */
  PRIMARY KEY (`id`),
  KEY `dvjiudian_dingdan_shui_id_89c1a130_fk_dvjiudian_goumai_id` (`shui_id`),
  CONSTRAINT `dvjiudian_dingdan_shui_id_89c1a130_fk_dvjiudian_goumai_id` FOREIGN KEY (`shui_id`) REFERENCES `dvjiudian_goumai` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=3 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `dvjiudian_dingdan` */

insert  into `dvjiudian_dingdan`(`id`,`gmsj`,`maijia`,`title`,`img_url`,`price`,`zfzt`,`phone`,`addr`,`shui_id`) values 
(1,'2025-12-06','landlord','豪华海景房','11.jpg',888,'待支付','19856888888','anhui',1),
(2,'2025-12-06','landlord','商务公寓','13.jpg',666,'待支付','19856888888','anhui',1);

/*Table structure for table `dvjiudian_diqu` */

DROP TABLE IF EXISTS `dvjiudian_diqu`;

CREATE TABLE `dvjiudian_diqu` (
  `id` bigint NOT NULL AUTO_INCREMENT, /* 主键 */
  `mingcheng` varchar(50) COLLATE utf8mb4_general_ci NOT NULL, /* 名称 */
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=9 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `dvjiudian_diqu` */

insert  into `dvjiudian_diqu`(`id`,`mingcheng`) values 
(1,'北京'),
(2,'上海'),
(3,'广州'),
(4,'深圳'),
(5,'杭州'),
(6,'成都'),
(7,'西安'),
(8,'南京');

/*Table structure for table `dvjiudian_fenlei` */

DROP TABLE IF EXISTS `dvjiudian_fenlei`;

CREATE TABLE `dvjiudian_fenlei` (
  `id` bigint NOT NULL AUTO_INCREMENT, /* 主键 */
  `mingcheng` varchar(50) COLLATE utf8mb4_general_ci NOT NULL, /* 名称 */
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `dvjiudian_fenlei` */

insert  into `dvjiudian_fenlei`(`id`,`mingcheng`) values 
(1,'经济型'),
(2,'舒适型'),
(3,'豪华型'),
(4,'商务型'),
(5,'度假型');

/*Table structure for table `dvjiudian_goumai` */

DROP TABLE IF EXISTS `dvjiudian_goumai`;

CREATE TABLE `dvjiudian_goumai` (
  `id` bigint NOT NULL AUTO_INCREMENT, /* 主键 */
  `username` varchar(50) COLLATE utf8mb4_general_ci DEFAULT NULL, /* 姓名 */
  `password` varchar(255) COLLATE utf8mb4_general_ci DEFAULT NULL, /* 密码 */
  `img_url` varchar(255) COLLATE utf8mb4_general_ci DEFAULT NULL, /* 头像 */
  `jianjie` varchar(255) COLLATE utf8mb4_general_ci DEFAULT NULL, /* 简介 */
  `shouji` varchar(20) COLLATE utf8mb4_general_ci NOT NULL, /* 手机 */
  PRIMARY KEY (`id`),
  UNIQUE KEY `username` (`username`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `dvjiudian_goumai` */

insert  into `dvjiudian_goumai`(`id`,`username`,`password`,`img_url`,`jianjie`,`shouji`) values 
(1,'guest','guest123','1765007364.jpg','租客','16666666666');

/*Table structure for table `dvjiudian_guanli` */

DROP TABLE IF EXISTS `dvjiudian_guanli`;

CREATE TABLE `dvjiudian_guanli` (
  `id` bigint NOT NULL AUTO_INCREMENT, /* 主键 */
  `username` varchar(255) COLLATE utf8mb4_general_ci NOT NULL, /* 管理员用户名 */
  `password` longtext COLLATE utf8mb4_general_ci NOT NULL, /* 管理员密码 */
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=2 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `dvjiudian_guanli` */

insert  into `dvjiudian_guanli`(`id`,`username`,`password`) values 
(1,'admin','admin');

/*Table structure for table `dvjiudian_lunbotu` */

DROP TABLE IF EXISTS `dvjiudian_lunbotu`;

CREATE TABLE `dvjiudian_lunbotu` (
  `id` bigint NOT NULL AUTO_INCREMENT, /* 主键 */
  `img_url` varchar(255) COLLATE utf8mb4_general_ci DEFAULT NULL, /* 图片链接 */
  `title` varchar(255) COLLATE utf8mb4_general_ci DEFAULT NULL, /* 标题 */
  PRIMARY KEY (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `dvjiudian_lunbotu` */

insert  into `dvjiudian_lunbotu`(`id`,`img_url`,`title`) values 
(1,'11.jpg','豪华海景大床房'),
(2,'1765002396.jpg','商务出行首选'),
(3,'1765002414.jpg','温馨家庭公寓');

/*Table structure for table `dvjiudian_pinglun` */

DROP TABLE IF EXISTS `dvjiudian_pinglun`;

CREATE TABLE `dvjiudian_pinglun` (
  `id` bigint NOT NULL AUTO_INCREMENT, /* 主键 */
  `xiangqing_id` int NOT NULL, /* 评论房源ID */
  `neirong` longtext COLLATE utf8mb4_general_ci NOT NULL, /* 评论内容 */
  `shijian` datetime(6) NOT NULL, /* 评论时间 */
  `is_shenhe` varchar(50) COLLATE utf8mb4_general_ci NOT NULL, /* 审核状态 */
  `shui_id` bigint NOT NULL, /* 评论人ID */
  PRIMARY KEY (`id`),
  KEY `dvjiudian_pinglun_shui_id_02c77562_fk_dvjiudian_goumai_id` (`shui_id`),
  CONSTRAINT `dvjiudian_pinglun_shui_id_02c77562_fk_dvjiudian_goumai_id` FOREIGN KEY (`shui_id`) REFERENCES `dvjiudian_goumai` (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `dvjiudian_pinglun` */

/*Table structure for table `dvjiudian_shoucang` */

DROP TABLE IF EXISTS `dvjiudian_shoucang`;

CREATE TABLE `dvjiudian_shoucang` (
  `id` bigint NOT NULL AUTO_INCREMENT, /* 主键 */
  `xiangqing_id` int NOT NULL, /* 收藏房源ID */
  `shui_id` bigint NOT NULL, /* 收藏人ID */
  PRIMARY KEY (`id`),
  KEY `dvjiudian_shoucang_shui_id_47204463_fk_dvjiudian_goumai_id` (`shui_id`),
  CONSTRAINT `dvjiudian_shoucang_shui_id_47204463_fk_dvjiudian_goumai_id` FOREIGN KEY (`shui_id`) REFERENCES `dvjiudian_goumai` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=6 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `dvjiudian_shoucang` */

insert  into `dvjiudian_shoucang`(`id`,`xiangqing_id`,`shui_id`) values 
(5,3,1);

/*Table structure for table `dvjiudian_zufang` */

DROP TABLE IF EXISTS `dvjiudian_zufang`;

CREATE TABLE `dvjiudian_zufang` (
  `id` bigint NOT NULL AUTO_INCREMENT, /* 主键 */
  `name` varchar(100) COLLATE utf8mb4_general_ci NOT NULL, /* 名称 */
  `price` int NOT NULL, /* 价格 */
  `dizhi` varchar(255) COLLATE utf8mb4_general_ci DEFAULT NULL, /* 地址 */
  `fbsj` date DEFAULT NULL, /* 发布时间 */
  `chaoxiang` varchar(50) COLLATE utf8mb4_general_ci DEFAULT NULL, /* 朝向 */
  `louceng` varchar(50) COLLATE utf8mb4_general_ci DEFAULT NULL, /* 楼层 */
  `img_url` varchar(255) COLLATE utf8mb4_general_ci DEFAULT NULL, /* 照片 */
  `jianjie` longtext COLLATE utf8mb4_general_ci NOT NULL, /* 简介 */
  `zhuangtai` varchar(50) COLLATE utf8mb4_general_ci DEFAULT NULL, /* 上架状态 */
  `is_shenhe` varchar(50) COLLATE utf8mb4_general_ci DEFAULT NULL, /* 审核状态 */
  `collect_num` varchar(20) COLLATE utf8mb4_general_ci DEFAULT NULL, /* 浏览量 */
  `maijia_id` bigint NOT NULL, /* 发布人ID */
  `dengji` varchar(255) COLLATE utf8mb4_general_ci DEFAULT NULL, /* 等级 */
  `diqu_id` bigint DEFAULT NULL, /* 地区ID */
  `fenlei_id` bigint DEFAULT NULL, /* 分类ID */
  PRIMARY KEY (`id`),
  KEY `dvjiudian_zufang_maijia_id_478160c1_fk_dvjiudian_chushou_id` (`maijia_id`),
  KEY `dvjiudian_zufang_diqu_id_464f6913_fk_dvjiudian_diqu_id` (`diqu_id`),
  KEY `dvjiudian_zufang_fenlei_id_920ea6fa_fk_dvjiudian_fenlei_id` (`fenlei_id`),
  CONSTRAINT `dvjiudian_zufang_diqu_id_464f6913_fk_dvjiudian_diqu_id` FOREIGN KEY (`diqu_id`) REFERENCES `dvjiudian_diqu` (`id`),
  CONSTRAINT `dvjiudian_zufang_fenlei_id_920ea6fa_fk_dvjiudian_fenlei_id` FOREIGN KEY (`fenlei_id`) REFERENCES `dvjiudian_fenlei` (`id`),
  CONSTRAINT `dvjiudian_zufang_maijia_id_478160c1_fk_dvjiudian_chushou_id` FOREIGN KEY (`maijia_id`) REFERENCES `dvjiudian_chushou` (`id`)
) ENGINE=InnoDB AUTO_INCREMENT=4 DEFAULT CHARSET=utf8mb4 COLLATE=utf8mb4_general_ci;

/*Data for the table `dvjiudian_zufang` */

insert  into `dvjiudian_zufang`(`id`,`name`,`price`,`dizhi`,`fbsj`,`chaoxiang`,`louceng`,`img_url`,`jianjie`,`zhuangtai`,`is_shenhe`,`collect_num`,`maijia_id`,`dengji`,`diqu_id`,`fenlei_id`) values 
(1,'豪华海景房',888,'北京市朝阳区','2025-12-06','南向','18层','11.jpg','豪华装修，配备全套家电，视野开阔','已上架','已审核','156',1,NULL,1,3),
(2,'温馨两居室',500,'上海市浦东新区','2025-12-06','东南向','10层','12.jpg','交通便利，周边配套齐全','已上架','已审核','89',1,NULL,2,2),
(3,'商务公寓',666,'广州市天河区','2025-12-06','南向','25层','13.jpg','临近CBD，适合商务人士','已上架','已审核','120',1,NULL,3,4);

/*!40101 SET SQL_MODE=@OLD_SQL_MODE */;
/*!40014 SET FOREIGN_KEY_CHECKS=@OLD_FOREIGN_KEY_CHECKS */;
/*!40014 SET UNIQUE_CHECKS=@OLD_UNIQUE_CHECKS */;
/*!40111 SET SQL_NOTES=@OLD_SQL_NOTES */;
