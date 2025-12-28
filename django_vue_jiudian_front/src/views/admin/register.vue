<template>
  <div class="login-container">
    <el-card class="box-card">
      <div class="login-body">
        <div class="login-title">用户注册</div>
        <el-form ref="form" :model="userForm">
          <el-input placeholder="请输入账号..." v-model="userForm.username" class="login-input" />
          <el-input placeholder="请输入密码..." v-model="userForm.password" class="login-input" show-password />
          <el-input placeholder="请确认密码..." v-model="userForm.confirmPassword" class="login-input" show-password />

          <el-select v-model="userForm.userType" clearable placeholder="请选择用户类型" class="login-input">
            <el-option label="游客" value="3" />
            <el-option label="经理" value="2" />
          </el-select>

          <div class="login-submit">
            <el-button type="primary" @click="register">注册</el-button>
            <el-button type="warning" @click="$router.push('/login')" style="margin-left: 20px">返回登录</el-button>
          </div>
        </el-form>
      </div>
    </el-card>
  </div>
</template>

<script>
export default {
  name: "register",
  data() {
    return {
      userForm: {
        username: '',
        password: '',
        confirmPassword: '',
        userType: '3'
      }
    }
  },
  methods: {
    register() {
      if (!this.userForm.username) {
        this.$message.error('请输入账号')
        return
      }
      if (!this.userForm.password) {
        this.$message.error('请输入密码')
        return
      }
      if (this.userForm.password !== this.userForm.confirmPassword) {
        this.$message.error('两次密码输入不一致')
        return
      }

      this.$message.info('注册功能待开发')
    }
  }
}
</script>

<style scoped>
.login-container {
  width: 100%;
  height: 100vh;
  display: flex;
  justify-content: center;
  align-items: center;
  background: linear-gradient(to bottom right, #50a3a2, #53e3a6);
}

.box-card {
  width: 450px;
  border-radius: 20px;
}

.login-body {
  padding: 20px;
}

.login-title {
  font-size: 28px;
  font-weight: bold;
  text-align: center;
  margin-bottom: 30px;
  color: #333;
}

.login-input {
  margin-bottom: 20px;
}

.login-submit {
  margin-top: 30px;
  text-align: center;
}
</style>
