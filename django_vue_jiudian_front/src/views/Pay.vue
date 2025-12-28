<template>
  <div class="pay-container">
    <el-card class="pay-card">
      <template #header>
        <div class="card-header">
          <span>订单支付</span>
        </div>
      </template>

      <div class="pay-content">
        <el-empty description="支付功能待开发" />

        <div class="pay-actions">
          <el-button type="primary" @click="$router.back()">返回</el-button>
        </div>
      </div>
    </el-card>
  </div>
</template>

<script>
export default {
  name: 'PayView'
}
</script>

<style scoped>
.pay-container {
  padding: 20px;
  display: flex;
  justify-content: center;
}

.pay-card {
  width: 600px;
}

.card-header {
  font-size: 20px;
  font-weight: bold;
}

.pay-content {
  padding: 40px 20px;
}

.pay-actions {
  margin-top: 30px;
  text-align: center;
}
</style>
