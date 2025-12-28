<template>
  <div>
    <div class="title">我的评论</div>
    
    <div v-if="pldata.length === 0" style="text-align: center; padding: 50px; color: #999;">
      暂无评论
    </div>

    <div v-else>
      <div v-for="item in pldata" :key="item.id" style="margin-bottom:20px;border-bottom: 1px dashed #cedce4;padding: 10px 0;">
        <div style="display: flex;align-items: center;">
          <div style="flex:1;">
            <div style="font-weight: 600;font-size: 16px;">房源ID：{{ item.xiangqing_id }}</div>
            <div style="font-size: 14px;color: #666;margin-top: 8px;">{{ item.neirong }}</div>
            <div style="font-size: 12px;color: #999;margin-top: 5px;">评论时间：{{ item.shijian }}</div>
            <div style="margin-top: 5px;">
              <el-tag :type="item.is_shenhe === '已审核' ? 'success' : 'warning'" size="small">
                {{ item.is_shenhe }}
              </el-tag>
            </div>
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
      pldata: [],
      userInfoid: '',
    }
  },
  created() {
    this.userInfo = localStorage.getItem("userInfo");
    this.userInfoid = localStorage.getItem("userInfoid");
    this.token = localStorage.getItem("token");
    this.isAdmin = localStorage.getItem("isAdmin");
    this.getMyComments();
  },

  methods: {
    getMyComments(){
      this.$api.mypinglun({
        pageNum: 1,
        pageSize: 20,
        userInfoid: this.userInfoid,
      }).then(res => {
        if (res.data.code === 200){
          this.pldata = res.data.data
        }
      }).catch(err => {
        console.log(err)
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
