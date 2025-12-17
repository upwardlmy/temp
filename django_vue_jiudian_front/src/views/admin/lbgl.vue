<template>
  <div v-if="isAdmin == 1">
    <el-button type="primary" @click="visible = true">添加轮播图</el-button>
  </div>
  <el-card shadow="never" style="margin-top: 10px;">

    <!-- 查询区域 -->
    <el-card shadow="never" style="margin: 10px 0;">
      <el-form :model="search">
        <el-row :gutter="30">
          <el-col :fl="24" :sm="12" :md="8" :lg="6">
            <el-form-item label="标题:">
              <el-input v-model="search.title" placeholder="请输入标题" />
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
      <el-table-column prop="title" label="标题" />
      <el-table-column prop="img_url" label="图片" width="150">
        <template #default="scope">
          <img
            v-if="scope.row.img_url"
            :src="Host+'/upimg/' + scope.row.img_url"
            width="100"
            height="60"
            style="object-fit: cover;"
          />
        </template>
      </el-table-column>

      <el-table-column label="操作" width="120" fixed="right">
        <template #default="scope">
          <div v-if="isAdmin == 1">
            <el-button link type="primary" size="small" @click="editItem(scope.row)">编辑</el-button>
            <el-popconfirm title="确定要删除吗?" @confirm="deleteItem(scope.row.id)">
              <template #reference>
                <el-button link type="primary" size="small">删除</el-button>
              </template>
            </el-popconfirm>
          </div>
        </template>
      </el-table-column>

    </el-table>
    <!-- 分页 -->
    <el-pagination background @size-change="handleSizeChange" @current-change="handleCurrentChange"
      layout="sizes, total, prev, pager, next" :total="totalNum" :currentPage="search.pageNum"
      :pageSize="search.pageSize">
    </el-pagination>
  </el-card>
  <!-- 新增或编辑的抽屉 -->
  <sDrawer v-model="visible" :title="form.id ? '编辑轮播图' : '添加轮播图'" size="35%" :close-on-click-modal="false">
    <el-form :model="form" label-width="100px" ref="ruleFormRef">
      <el-form-item label="标题:">
        <el-input v-model="form.title" placeholder="请输入轮播图标题" />
      </el-form-item>

      <el-form-item label="轮播图片:">
        <div v-if="form.id">
          <el-upload
            class="upload-demo"
            :action="Host+'/img_upload/'"
            :data="{data:form.id}"
            :on-success="handleSuccess"
            :limit="1"
            :on-exceed="handleExceed">
            <el-button type="primary" size="small">
              修改图片
            </el-button>
          </el-upload>
        </div>
        <div v-else>
          <el-upload
            class="upload-demo"
            :action="Host+'/img_upload/'"
            :on-success="handleSuccess"
            :limit="1"
            :on-exceed="handleExceed">
            <el-button type="primary" size="small">
              上传图片
            </el-button>
          </el-upload>
        </div>
      </el-form-item>

      <el-form-item label="图片预览:" v-if="form.img_url">
        <img
          :src="Host+'/upimg/' + form.img_url"
          style="width: 200px; height: 120px; object-fit: cover;"
        />
      </el-form-item>
    </el-form>

    <template #footer>
      <el-button @click="visible = false">取消</el-button>
      <el-button type="primary" @click="saveData()">确定</el-button>
    </template>
  </sDrawer>
</template>

<script>
import sDrawer from "@/components/s-drawer/s-drawer.vue"
export default {
  components: {
    sDrawer,
  },
  watch: {
    visible(value) {
      if (!value) {
        this.form = {}
      }
    }
  },
  data() {
    return {
      form: {},
      visible: false,
      tableData: [],
      totalNum: 100,
      search: {
        pageNum: 1,
        pageSize: 10,
        title: "",
      },
      isAdmin: 0,
    };
  },
  created() {
    this.isAdmin = localStorage.getItem("isAdmin");
    this.getList();
  },
  methods: {
    async getList() {
      this.$api.gethtlb(
        this.search
      ).then(res => {
        if (res.data.code === 200) {
          this.tableData = res.data.data;
          this.totalNum = res.data.zs
        }
      })
    },
    async saveData() {
      if (this.form.id) {
        this.$api.updatehtlb(this.form).then(res => {
          if (res.data.code === 200) {
            this.$message.success(res.data.message)
            this.getList()
            this.visible = false
          }
        })
      } else {
        this.$api.createhtlb(this.form).then(res => {
          if (res.data.code === 200) {
            this.$message.success(res.data.message)
            this.getList()
            this.visible = false
          }
        })
      }
    },
    async deleteItem(id) {
      this.$api.deletehtlb({ id: id }).then(res => {
        if (res.data.code === 200) {
          this.$message.success(res.data.message)
          this.getList()
        }
      })
    },

    // 每页条数改变时触发 选择一页显示多少行
    handleSizeChange(val) {
      console.log(`每页 ${val} 条`);
      this.search.pageSize = val;
      this.getList();
    },
    // 当前页改变时触发 跳转其他页
    handleCurrentChange(val) {
      console.log(`当前页: ${val}`);
      this.search.pageNum = val;
      this.getList();
    },
    resetSearch() {
      let search = {
        pageNum: this.search.pageNum,
        pageSize: this.search.pageSize,
        title: "",
      };
      this.search = search;
      this.getList();
    },
    editItem(row) {
      this.form = this.$deepClone(row)
      this.visible = true
    },

    // 上传文件超出个数限制时的钩子
    handleExceed(files, fileList) {
      this.$notify.warning({
        title: '警告',
        message: `只能选择 1 个文件`
      })
    },

    // 上传成功的回调
    handleSuccess(res) {
      console.log(res.data, '上传成功')
      this.form.img_url = res.data.file
      this.$notify({
        title: '通知',
        message: '上传图片成功',
        type: 'success',
        duration: 3000
      })
    },
  },
};
</script>

<style scoped>
.el-pagination {
  margin-top: 10px;
}

.el-row {
  margin-bottom: 20px;
}

.el-row:last-child {
  margin-bottom: 0px;
}
</style>
