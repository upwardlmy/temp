<template>
  <el-card shadow="never" style="margin-top: 10px;">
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
      <el-table-column prop="shui.username" label="用户" />
      <el-table-column prop="xiangqing_id" label="房源ID" />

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
  </el-card>
</template>

<script>
export default {
  data() {
    return {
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
    getList() {
      this.$api.gethtsc(this.search).then(res => {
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
    deleteItem(id) {
      this.$api.deletehtsc({ id: id }).then(res => {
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
