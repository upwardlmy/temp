<template>
  <el-container>
    <el-aside :style="{ width: isCollapse ? 'fit-content' : '200px' }">
      <div class="logo">酒店预约推荐系统</div>
      <el-menu router :collapse="isCollapse" :default-active="$route.path" active-text-color="#fff"
        background-color="#011528" text-color="hsla(0,0%,100%,.65)" :collapse-transition="true">


        <div v-if="isAdmin == 1">

          <el-menu-item index="/media/list"><el-icon><House /></el-icon>系统首页</el-menu-item>
          <!-- 审批管理及其子菜单 -->
          <el-menu-item index="/user/list"><el-icon><User /></el-icon>信息管理</el-menu-item>
          <!-- <el-menu-item index="/user/tushu">信息管理</el-menu-item> -->
          <el-menu-item index="/lb/lbgl"><el-icon><User /></el-icon>轮播管理</el-menu-item>
          <el-menu-item index="/cs/csgl"><el-icon><User /></el-icon>经理管理</el-menu-item>
          <el-menu-item index="/gm/gmgl"><el-icon><User /></el-icon>游客管理</el-menu-item>
          <el-menu-item index="/fl/flgl"><el-icon><User /></el-icon>酒店分类</el-menu-item>
          <el-menu-item index="/dq/dqgl"><el-icon><User /></el-icon>酒店地区</el-menu-item>
          <el-menu-item index="/sp/spgl"><el-icon><Notebook /></el-icon>酒店管理</el-menu-item>
          <el-menu-item index="/htdz/dzgl"><el-icon><Notebook /></el-icon>地址管理</el-menu-item>
          <el-menu-item index="/dd/ddgl"><el-icon><Notebook /></el-icon>酒店订单</el-menu-item>

          <el-sub-menu index="approval-management1">
            <template #title>
              <span><el-icon><Notebook /></el-icon>酒店审核</span>
            </template>
            <el-menu-item index="/xk/dsp">待审核</el-menu-item>
            <el-menu-item index="/xk/ysp">已审核</el-menu-item>
          </el-sub-menu>

          <el-sub-menu index="approval-management2">
            <template #title>
              <span><el-icon><Tickets /></el-icon>评论审核</span>
            </template>
            <el-menu-item index="/xkdf/ddf">待审核</el-menu-item>
            <el-menu-item index="/xkdf/ydf">已审核</el-menu-item>
          </el-sub-menu>

          <!-- <el-menu-item index="/tz/tzgl"><el-icon><ChatLineRound /></el-icon>公告管理</el-menu-item> -->
          <el-menu-item index="/htpl/plgl"><el-icon><ChatLineRound /></el-icon>评论管理</el-menu-item>
          <el-menu-item index="/htsc/scgl"><el-icon><ChatLineRound /></el-icon>收藏管理</el-menu-item>


        </div>

        <div v-if="isAdmin == 2">
          <el-menu-item index="/media/list"><el-icon><House /></el-icon>系统首页</el-menu-item>
          <el-menu-item index="/fl/flgl"><el-icon><User /></el-icon>酒店分类</el-menu-item>
          <el-menu-item index="/dq/dqgl"><el-icon><User /></el-icon>酒店地区</el-menu-item>
          <el-menu-item index="/sp/spgl"><el-icon><Notebook /></el-icon>酒店管理</el-menu-item>
          <el-menu-item index="/dz/dzgl"><el-icon><Notebook /></el-icon>地址管理</el-menu-item>
          <el-menu-item index="/dd/ddgl"><el-icon><Notebook /></el-icon>酒店订单</el-menu-item>

          <el-sub-menu index="approval-management1">
            <template #title>
              <span><el-icon><Notebook /></el-icon>酒店审核</span>
            </template>
            <el-menu-item index="/xk/dsp">待审核</el-menu-item>
            <el-menu-item index="/xk/ysp">已审核</el-menu-item>
          </el-sub-menu>
        </div>

        <div v-if="isAdmin == 3">
          <!-- <el-menu-item index="/media/list"><el-icon><House /></el-icon>系统首页</el-menu-item>
          <el-menu-item index="/fl/flgl"><el-icon><User /></el-icon>商品分类</el-menu-item>
          <el-menu-item index="/tz/tzgl"><el-icon><ChatLineRound /></el-icon>公告管理</el-menu-item> -->
        </div>
      </el-menu>
    </el-aside>
    <el-container>
      <el-header>
        <div style="cursor: pointer;height:100%;padding: 0 12px;display: flex;align-items: center;"
          @click="isCollapse = !isCollapse">
          <el-icon color="#909399" :size="24" v-if="isCollapse">
            <Expand />
          </el-icon>
          <el-icon color="#909399" :size="24" v-else>
            <Fold />
          </el-icon>
        </div>
        <el-dropdown style="cursor: pointer;height:100%;display: flex;line-height: 60px;">
          <div style="padding: 0 12px;display: flex;align-items: center;justify-content: center;">
            <el-avatar :size="26" src="https://gw.alipayobjects.com/zos/antfincdn/XAosXuNZyF/BiazfanxmamNRoxxVxka.png" />
            <span style="margin-left:10px;color:#909399;">{{ nickname }}</span>
          </div>
          <template #dropdown>
            <el-dropdown-menu>
              <el-dropdown-item disabled>个人中心</el-dropdown-item>
              <el-dropdown-item disabled>个人设置</el-dropdown-item>
              <el-dropdown-item divided @click="quitLogin">退出登录</el-dropdown-item>
            </el-dropdown-menu>
          </template>
        </el-dropdown>
      </el-header>
      <el-main>
        <router-view />
      </el-main>
    </el-container>
  </el-container>
</template>

<script>
export default {
  data() {
    return {
      isCollapse: false,
      nickname: "",
    }
  },
  created() {
    this.nickname = localStorage.getItem("nickname");
    this.isAdmin = localStorage.getItem("isAdmin");
  },
  methods: {
    quitLogin() {
      localStorage.clear()
      this.$router.push('/login')
      this.$message.success('退出成功')
    }
  }
}
</script>

<style scoped>
.el-container {
  height: 100vh;
}

.el-aside {
  color: #fff;
  z-index: 10;
  background-color: #011528;
  box-shadow: 2px 0 6px rgba(0, 21, 41, 0.35);
}

.el-header {
  line-height: 60px;
  padding: 0 10px;
  display: flex;
  align-items: center;
  justify-content: space-between;
  background-color: #fff;
  z-index: 9;
  box-shadow: 0 1px 4px rgba(0, 21, 41, 0.08);
}

.el-main {
  background-color: #f0f2f5;
  position: relative;
}

.el-menu {
  border: none;
}

.el-menu-item.is-active {
  background-color: #1890ff !important;
}

.el-menu-item {
  background-color: #000b16;
}

.el-menu-item:hover {
  color: #fff !important;
}

.logo {
  height: 60px;
  line-height: 60px;
  text-align: center;
  /* margin-left: 20px; */
}
</style>