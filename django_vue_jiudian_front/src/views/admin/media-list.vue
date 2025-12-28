<template>
  <el-row :gutter="20">
  
    <el-col :span="6">
      <div class="grid-content bg-purple">
          <span style="">酒店{{ stats.hotel_count }}个</span>
      </div>
  </el-col>
  
    <el-col :span="6">
      <div class="grid-content bg-purple">
          <span style="">租客{{ stats.guest_count }}人</span>
      </div>
  </el-col>
  
    <el-col :span="6">
      <div class="grid-content bg-purple">
          <span style="">分类{{ stats.category_count }}个</span>
      </div>
  </el-col>
  
    <el-col :span="6">
      <div class="grid-content bg-purple">
          <span style="">评论{{ stats.comment_count }}条</span>
      </div>
  </el-col>
  
  </el-row>
  
  
  <!-- <el-row :gutter="30">
      <el-table
      :data="tableData"
      stripe
      style="width: 97%;margin-left: 21px;">
      <el-table-column
        prop="date"
        label="..."
        width="200">
      </el-table-column>
      <el-table-column
        prop="name"
        label="..."
        width="280">
      </el-table-column>
      <el-table-column
        prop="address"
        label="...">
  
      </el-table-column>
    </el-table>
  </el-row> -->
  
  <el-row :gutter="20">
    <div class="block">
      <el-image :src="src" style="margin-left: 10px;"></el-image>
    </div>
  </el-row>
  
  
  <div  style="display: flex;">
    分类柱状图：
    <div  ref="barChart" style="width: 400px; height: 400px;flex: 1;"></div>
    地区饼图：
    <div ref="pieChart" style="width: 400px; height: 400px;flex: 1;"></div>
  </div>
  
  </template>
  
  <script setup>
  import { onMounted, ref, getCurrentInstance } from 'vue';
  import * as echarts from 'echarts';
   
  const pieChart = ref(null);
  const barChart = ref(null);
  const stats = ref({
      hotel_count: 0,
      guest_count: 0,
      category_count: 0,
      comment_count: 0
  });

  const { proxy } = getCurrentInstance();
   
  onMounted(() => {
    proxy.$api.getStats().then(res => {
        if(res.data.code === 200) {
            const data = res.data.data;
            stats.value = {
                hotel_count: data.hotel_count,
                guest_count: data.guest_count,
                category_count: data.category_count,
                comment_count: data.comment_count
            };
            
            // Pie Chart
            const pieOption = {
              series: [
                {
                  name: '地区',
                  type: 'pie',
                  radius: '80%',
                  data: data.chart_data.regions,
                },
              ],
            };
            const pieChartInstance = echarts.init(pieChart.value);
            pieChartInstance.setOption(pieOption);

            // Bar Chart
            const barOption = {
              xAxis: {
                type: 'category',
                data: data.chart_data.categories,
              },
              yAxis: {
                type: 'value',
              },
              series: [
                {
                  data: data.chart_data.category_counts,
                  type: 'bar',
                },
              ],
            };
            const barChartInstance = echarts.init(barChart.value);
            barChartInstance.setOption(barOption);
        }
    });
  });
  </script>
  
  <script >
  
    export default {
      data() {
        return {
          tableData: [{
            date: '系统名称',
            name: '酒店预订推荐系统',
            address: '......'
          }, {
            date: '系统技术',
            name: 'Python+Django+Vue+Mysql',
            address: '......'
          }, {
            date: '开发环境',
            name: 'Vscode+Pycharm',
            address: '......'
          }, {
            date: '开发时间',
            name: 'one month',
            address: '......'
          }],
          // src: 'https://pic.imgdb.cn/item/65d6fbb99f345e8d037879c3.png'
        }
      },
    }
  </script>
  
  <style  scoped>
      span {
          color: #003680;
          font-weight: 1000;
          font-size: 26px;
  
      }
    .el-row {
      margin-bottom: 20px;
      &:last-child {
        margin-bottom: 0;
      }
    }
    .el-col {
      border-radius: 10px;
      text-align: center;
      line-height:120px;
  
  
    }
    .bg-purple-dark {
      background: #99a9bf;
    }
    .bg-purple {
      background: #d3dce6;
    }
    .bg-purple-light {
      background: #e5e9f2;
    }
    .grid-content {
      border-radius: 4px;
      min-height: 150px;
    }
    .row-bg {
      padding: 10px 0;
      background-color: #f9fafc;
    }
  </style>