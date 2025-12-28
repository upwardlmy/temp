<template>
  <el-card shadow="never" style="margin-top: 10px;">
    <!-- 标签切换 -->
    <el-tabs v-model="activeTab" @tab-change="handleTabChange">
      <el-tab-pane label="待审核评论" name="pending">
        <!-- 查询区域 -->
        <el-card shadow="never" style="margin: 10px 0;">
          <el-form :model="search">
            <el-row :gutter="30">
              <el-col :xs="24" :sm="12" :md="8" :lg="6">
                <el-form-item label="用户名:">
                  <el-input v-model="search.username" placeholder="请输入用户名" />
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
          <el-table-column prop="shui.username" label="评论用户" />
          <el-table-column prop="neirong" label="评论内容" width="300" />
          <el-table-column prop="shijian" label="评论时间" width="180" />
          <el-table-column prop="is_shenhe" label="审核状态" width="100" />

          <el-table-column label="操作" width="200" fixed="right">
            <template #default="scope">
              <el-button link type="success" size="small" @click="approveItem(scope.row.id, '已审核')">通过</el-button>
              <el-button link type="danger" size="small" @click="approveItem(scope.row.id, '未通过')">拒绝</el-button>
              <el-popconfirm title="确定要删除吗?" @confirm="deleteItem(scope.row.id)">
                <template #reference>
                  <el-button link type="primary" size="small">删除</el-button>
                </template>
              </el-popconfirm>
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
      </el-tab-pane>

      <el-tab-pane label="已审核评论" name="approved">
        <!-- 查询区域 -->
        <el-card shadow="never" style="margin: 10px 0;">
          <el-form :model="search">
            <el-row :gutter="30">
              <el-col :xs="24" :sm="12" :md="8" :lg="6">
                <el-form-item label="用户名:">
                  <el-input v-model="search.username" placeholder="请输入用户名" />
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
          <el-table-column prop="shui.username" label="评论用户" />
          <el-table-column prop="neirong" label="评论内容" width="300" />
          <el-table-column prop="shijian" label="评论时间" width="180" />
          <el-table-column prop="is_shenhe" label="审核状态" width="100" />

          <el-table-column label="操作" width="120" fixed="right">
            <template #default="scope">
              <el-popconfirm title="确定要删除吗?" @confirm="deleteItem(scope.row.id)">
                <template #reference>
                  <el-button link type="primary" size="small">删除</el-button>
                </template>
              </el-popconfirm>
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
      </el-tab-pane>
    </el-tabs>
  </el-card>
</template>

<script>
export default {
  data() {
    return {
      activeTab: 'pending',
      search: {
        pageNum: 1,
        pageSize: 10,
        username: ''
      },
      tableData: [],
      totalNum: 0
    }
  },
  created() {
    this.getList()
  },
  methods: {
    handleTabChange() {
      this.resetSearch()
    },
    getList() {
      // 根据当前标签页调用不同的API
      const api = this.activeTab === 'pending' ? this.$api.gethtpldsh : this.$api.gethtplysh

      api(this.search).then(res => {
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
        username: ''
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
      this.$api.updatehtplsh({ id: id, is_shenhe: status }).then(res => {
        if (res.data.code === 200) {
          this.$message.success('审核成功')
          this.getList()
        } else {
          this.$message.error('审核失败')
        }
      })
    },
    deleteItem(id) {
      this.$api.deletehtpl({ id: id }).then(res => {
        if (res.data.code === 200) {
          this.$message.success('删除成功')
          this.getList()
        } else {
          this.$message.error('删除失败')
        }
      })
    }
  }
}
</script>
