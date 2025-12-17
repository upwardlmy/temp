<template>
  <div>
    <div class="title">编辑资料</div>
    
    <el-form :model="form" label-width="100px" style="max-width: 600px;">
      <el-form-item label="用户名">
        <el-input v-model="form.username" disabled></el-input>
      </el-form-item>
      
      <el-form-item label="密码">
        <el-input v-model="form.password" type="password" placeholder="请输入新密码(不修改请留空)"></el-input>
      </el-form-item>
      
      <el-form-item label="手机号">
        <el-input v-model="form.shouji" placeholder="请输入手机号"></el-input>
      </el-form-item>
      
      <el-form-item label="个人简介">
        <el-input v-model="form.jianjie" type="textarea" :rows="4" placeholder="请输入个人简介"></el-input>
      </el-form-item>
      
      <el-form-item>
        <el-button type="primary" @click="saveProfile">保存修改</el-button>
      </el-form-item>
    </el-form>
  </div>
</template>

<script>
export default {
  data() {
    return {
      form: {
        id: '',
        username: '',
        password: '',
        shouji: '',
        jianjie: '',
        img_url: ''
      },
      userInfo: '',
      userInfoid: '',
      isAdmin: '',
    }
  },
  created() {
    this.userInfo = localStorage.getItem("userInfo");
    this.userInfoid = localStorage.getItem("userInfoid");
    this.token = localStorage.getItem("token");
    this.isAdmin = localStorage.getItem("isAdmin");
    this.getUserInfo();
  },

  methods: {
    getUserInfo() {
      // 使用guanli接口获取用户信息
      this.$request.get('/django_vue_jiudian/guanli/', {
        params: {
          isAdmin: this.isAdmin,
          nickName: this.userInfo
        }
      }).then(res => {
        if (res.data.code === 200 && res.data.data.length > 0) {
          const user = res.data.data[0]
          this.form = {
            id: user.id,
            username: user.username,
            password: '',
            shouji: user.shouji || '',
            jianjie: user.jianjie || '',
            img_url: user.img_url || ''
          }
        }
      })
    },
    
    saveProfile() {
      const data = {
        id: this.form.id,
        userInfoid: this.userInfoid,
        isAdmin: this.isAdmin,
        shouji: this.form.shouji,
        jianjie: this.form.jianjie,
        img_url: this.form.img_url
      }
      
      // 如果填写了新密码，则包含密码字段
      if (this.form.password) {
        data.password = this.form.password
      }
      
      // 使用updatexinxi方法更新
      this.$api.updatexinxi(data).then(res => {
        if (res.data.code === 200) {
          this.$message.success('保存成功')
          this.getUserInfo()
        } else {
          this.$message.error('保存失败')
        }
      }).catch(err => {
        this.$message.error('保存失败')
      })
    }
  }
}
</script>

<style scoped>
.title {
  color: #152844;
  font-weight: 600;
  font-size: 18px;
  line-height: 24px;
  margin-bottom: 20px;
}
</style>
