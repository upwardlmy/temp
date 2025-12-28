<template>
  <div>
    <div class="title">我的地址</div>
    
    <el-button type="primary" @click="showAddDialog" style="margin-bottom: 15px;">
      添加新地址
    </el-button>

    <div v-if="dzdata.length === 0" style="text-align: center; padding: 50px; color: #999;">
      暂无地址
    </div>

    <div v-else>
      <div v-for="item in dzdata" :key="item.id" style="margin-bottom:15px;border: 1px solid #e4e7ed;border-radius: 4px;padding: 15px;">
        <div style="font-weight: 600;font-size: 16px;margin-bottom: 8px;">{{ item.username }}</div>
        <div style="font-size: 14px;color: #666;">电话：{{ item.shouji }}</div>
        <div style="font-size: 14px;color: #666;margin-top: 5px;">地址：{{ item.addr }}</div>
        <div style="margin-top: 10px;">
          <el-button type="primary" size="small" @click="editAddress(item)">编辑</el-button>
          <el-button type="danger" size="small" @click="deleteAddress(item)">删除</el-button>
        </div>
      </div>
    </div>

    <!-- 添加/编辑地址对话框 -->
    <el-dialog v-model="dialogVisible" :title="dialogTitle" width="500px">
      <el-form :model="form" label-width="80px">
        <el-form-item label="收货人">
          <el-input v-model="form.username" placeholder="请输入收货人姓名"></el-input>
        </el-form-item>
        <el-form-item label="手机号">
          <el-input v-model="form.shouji" placeholder="请输入手机号"></el-input>
        </el-form-item>
        <el-form-item label="详细地址">
          <el-input v-model="form.addr" type="textarea" :rows="3" placeholder="请输入详细地址"></el-input>
        </el-form-item>
      </el-form>
      <template #footer>
        <el-button @click="dialogVisible = false">取消</el-button>
        <el-button type="primary" @click="saveAddress">保存</el-button>
      </template>
    </el-dialog>
  </div>
</template>

<script>
export default {
  data() {
    return {
      dzdata: [],
      userInfoid: '',
      dialogVisible: false,
      dialogTitle: '添加地址',
      form: {
        id: null,
        username: '',
        shouji: '',
        addr: ''
      }
    }
  },
  created() {
    this.userInfo = localStorage.getItem("userInfo");
    this.userInfoid = localStorage.getItem("userInfoid");
    this.token = localStorage.getItem("token");
    this.isAdmin = localStorage.getItem("isAdmin");
    this.getMyAddresses();
  },

  methods: {
    getMyAddresses(){
      this.$api.mydz({
        pageNum: 1,
        pageSize: 20,
        userInfoid: this.userInfoid,
      }).then(res => {
        if (res.data.code === 200){
          this.dzdata = res.data.data
        }
      })
    },
    
    showAddDialog() {
      this.dialogTitle = '添加地址'
      this.form = {
        id: null,
        username: '',
        shouji: '',
        addr: ''
      }
      this.dialogVisible = true
    },
    
    editAddress(item) {
      this.dialogTitle = '编辑地址'
      this.form = {
        id: item.id,
        username: item.username,
        shouji: item.shouji,
        addr: item.addr
      }
      this.dialogVisible = true
    },
    
    saveAddress() {
      if (!this.form.username || !this.form.shouji || !this.form.addr) {
        this.$message.warning('请填写完整信息')
        return
      }
      
      const data = {
        ...this.form,
        shui_id: this.userInfoid
      }
      
      if (this.form.id) {
        // 编辑
        this.$api.updatedizhi(data).then(res => {
          if (res.data.code === 200) {
            this.$message.success('修改成功')
            this.dialogVisible = false
            this.getMyAddresses()
          }
        })
      } else {
        // 新增
        this.$api.createdizhi(data).then(res => {
          if (res.data.code === 200) {
            this.$message.success('添加成功')
            this.dialogVisible = false
            this.getMyAddresses()
          }
        })
      }
    },
    
    deleteAddress(item) {
      this.$confirm('确定要删除这个地址吗?', '提示', {
        confirmButtonText: '确定',
        cancelButtonText: '取消',
        type: 'warning'
      }).then(() => {
        this.$api.deletedizhi(item).then(res => {
          if (res.data.code === 200) {
            this.$message.success('删除成功')
            this.getMyAddresses()
          }
        })
      }).catch(() => {})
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
  margin-bottom: 16px;
}
</style>
