<template>
  <el-card shadow="never" style="margin-top: 10px;">
    <!-- 查询区域 -->
    <el-card shadow="never" style="margin: 10px 0;">
      <el-form :model="search">
        <el-row :gutter="30">
          <el-col :xs="24" :sm="12" :md="8" :lg="6">
            <el-form-item label="房源名:">
              <el-input v-model="search.name" placeholder="请输入房源名" />
            </el-form-item>
          </el-col>
        </el-row>
      </el-form>
      <div style="text-align: right;">
        <el-button type="primary" @click="getList()">查询</el-button>
        <el-button @click="resetSearch()">重置</el-button>
      </div>
    </el-card>

    <!-- 表格区域 -->
    <el-table :data="tableData" stripe>
      <el-table-column prop="id" label="ID" width="70" />
      <el-table-column prop="name" label="房源标题" />
      <el-table-column label="房源图片">
        <template #default="scope">
          <img :src="Host+'/upimg/' + scope.row.img_url" width="100" height="100">
        </template>
      </el-table-column>
      <el-table-column prop="price" label="价格" />
      <el-table-column prop="dizhi" label="地址" />
      <el-table-column prop="is_shenhe" label="审核状态" width="100" />

      <el-table-column label="操作" width="150" fixed="right">
        <template #default="scope">
          <el-button link type="primary" size="small" @click="approveItem(scope.row.id, '已审核')">通过</el-button>
          <el-button link type="danger" size="small" @click="approveItem(scope.row.id, '未通过')">拒绝</el-button>
        </template>
      </el-table-column>
    </el-table>

    <!-- 分页 -->
    <el-pagination
      background
      @size-change="handleSizeChange"
      @current-change="handleCurrentChange"
      layout="sizes, total, prev, pager, next"
      :total="totalNum"
      :current-page="search.pageNum"
      :page-size="search.pageSize">
    </el-pagination>
  </el-card>
</template>

<script>
export default {
  data() {
    return {
      search: {
        pageNum: 1,
        pageSize: 10,
        name: ''
      },
      tableData: [],
      totalNum: 0
    }
  },
  created() {
    this.getList()
  },
  methods: {
    getList() {
      this.$api.gethtjqsh(this.search).then(res => {
        if (res.data.code === 200) {
          this.tableData = res.data.data
          this.totalNum = res.data.zs
        }
      })
    },
    resetSearch() {
      this.search = {
        pageNum: 1,
        pageSize: 10,
        name: ''
      }
      this.getList()
    },
    handleSizeChange(val) {
      this.search.pageSize = val
      this.getList()
    },
    handleCurrentChange(val) {
      this.search.pageNum = val
      this.getList()
    },
    approveItem(id, status) {
      this.$api.updatehtjqsh({ id: id, is_shenhe: status }).then(res => {
        if (res.data.code === 200) {
          this.$message.success('操作成功')
          this.getList()
        } else {
          this.$message.error('操作失败')
        }
      })
    }
  }
}
</script>
