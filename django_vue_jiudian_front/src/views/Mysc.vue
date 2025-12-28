<template>
  <div>
    <div class="title">我的收藏</div>
    
    <div v-if="scdata.length === 0" style="text-align: center; padding: 50px; color: #999;">
      暂无收藏
    </div>

    <div v-else>
      <div v-for="item in scdata" :key="item.id" style="margin-bottom:20px;border-bottom: 1px dashed #cedce4;padding: 10px 0;">
        <div style="display: flex;align-items: center;">
          <div style="flex:1;">
            <div style="font-weight: 600;font-size: 16px;">房源ID：{{ item.xiangqing_id }}</div>
            <div style="font-size: 14px;color: #999;">收藏时间：{{ item.id }}</div>
            <el-button type="danger" size="small" @click="cancelCollect(item)" style="margin-top: 10px;">
              取消收藏
            </el-button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script>
export default {
  data() {
    return {
      scdata: [],
      userInfoid: '',
    }
  },
  created() {
    this.userInfo = localStorage.getItem("userInfo");
    this.userInfoid = localStorage.getItem("userInfoid");
    this.token = localStorage.getItem("token");
    this.isAdmin = localStorage.getItem("isAdmin");
    this.getMyCollections();
  },

  methods: {
    getMyCollections(){
      this.$api.myshoucang({
        pageNum: 1,
        pageSize: 20,
        userInfoid: this.userInfoid,
      }).then(res => {
        if (res.data.code === 200){
          this.scdata = res.data.data
        }
      })
    },
    
    cancelCollect(item) {
      this.$api.deleteFavorite({
        xiangqing_id: item.xiangqing_id,
        userInfoid: this.userInfoid
      }).then(res => {
        if (res.data.code === 200) {
          this.$message.success('取消收藏成功')
          this.getMyCollections()
        }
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
  margin-bottom: 16px;
}
</style>
