<template>
  <div class="analytics">
    <h1>数据可视化分析</h1>
    
    <el-row :gutter="20" style="margin-top: 20px;">
      <el-col :span="12">
        <el-card>
          <template #header>
            <div style="display: flex; justify-content: space-between; align-items: center;">
              <h3 style="margin: 0;">热卖排行榜 Top 10</h3>
              <el-button size="small" @click="refreshHotBooks">刷新</el-button>
            </div>
          </template>
          <div v-loading="loading.hotBooks" :style="{ height: '400px', width: '100%' }" ref="hotBooksChartRef"></div>
        </el-card>
      </el-col>
      
      <el-col :span="12">
        <el-card>
          <template #header>
            <div style="display: flex; justify-content: space-between; align-items: center;">
              <h3 style="margin: 0;">浏览-转化漏斗</h3>
              <el-button size="small" @click="refreshFunnel">刷新</el-button>
            </div>
          </template>
          <div v-loading="loading.funnel" :style="{ height: '400px', width: '100%' }" ref="funnelChartRef"></div>
        </el-card>
      </el-col>
    </el-row>
    
    <el-row :gutter="20" style="margin-top: 20px;">
      <el-col :span="12">
        <el-card>
          <template #header>
            <div style="display: flex; justify-content: space-between; align-items: center;">
              <h3 style="margin: 0;">订单时间分布（最近30天）</h3>
              <el-button size="small" @click="refreshHeatmap">刷新</el-button>
            </div>
          </template>
          <div v-loading="loading.heatmap" :style="{ height: '400px', width: '100%' }" ref="heatmapChartRef"></div>
        </el-card>
      </el-col>
      
      <el-col :span="12">
        <el-card>
          <template #header>
            <div style="display: flex; justify-content: space-between; align-items: center;">
              <h3 style="margin: 0;">
                <el-radio-group v-model="distributionType" size="small" @change="handleDistributionChange">
                  <el-radio-button label="college">学院分布</el-radio-button>
                  <el-radio-button label="major">专业分布</el-radio-button>
                </el-radio-group>
              </h3>
              <el-button size="small" @click="refreshDistribution">刷新</el-button>
            </div>
          </template>
          <div v-loading="loading.distribution" :style="{ height: '400px', width: '100%' }" ref="distributionChartRef"></div>
        </el-card>
      </el-col>
    </el-row>
    
    <el-row :gutter="20" style="margin-top: 20px;">
      <el-col :span="24">
        <el-card>
          <template #header>
            <div style="display: flex; justify-content: space-between; align-items: center;">
              <h3 style="margin: 0;">库存预警</h3>
              <el-button size="small" @click="refreshInventory">刷新</el-button>
            </div>
          </template>
          <el-table v-loading="loading.inventory" :data="inventoryAlerts" style="width: 100%" empty-text="暂无库存预警">
            <el-table-column prop="title" label="书名" width="300" />
            <el-table-column prop="stock" label="库存" width="100">
              <template #default="scope">
                <el-tag :type="scope.row.stock === 0 ? 'danger' : 'warning'">{{ scope.row.stock }}</el-tag>
              </template>
            </el-table-column>
            <el-table-column prop="status" label="状态" width="120">
              <template #default="scope">
                <el-tag :type="scope.row.status === 'critical' ? 'danger' : 'warning'">
                  {{ scope.row.status === 'critical' ? '紧急' : '警告' }}
                </el-tag>
              </template>
            </el-table-column>
          </el-table>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script>
import { ref, onMounted, onUnmounted, nextTick } from 'vue'
import * as echarts from 'echarts'
import api from '@/api'
import { ElMessage } from 'element-plus'

export default {
  name: 'Analytics',
  setup() {
    const hotBooksChartRef = ref(null)
    const funnelChartRef = ref(null)
    const heatmapChartRef = ref(null)
    const distributionChartRef = ref(null)
    
    const hotBooksChart = ref(null)
    const funnelChart = ref(null)
    const heatmapChart = ref(null)
    const distributionChart = ref(null)
    
    const inventoryAlerts = ref([])
    const distributionType = ref('college')
    
    const loading = ref({
      hotBooks: false,
      funnel: false,
      heatmap: false,
      distribution: false,
      inventory: false
    })
    
    // 初始化图表
    const initCharts = () => {
      nextTick(() => {
        if (hotBooksChartRef.value) {
          hotBooksChart.value = echarts.init(hotBooksChartRef.value)
        }
        if (funnelChartRef.value) {
          funnelChart.value = echarts.init(funnelChartRef.value)
        }
        if (heatmapChartRef.value) {
          heatmapChart.value = echarts.init(heatmapChartRef.value)
        }
        if (distributionChartRef.value) {
          distributionChart.value = echarts.init(distributionChartRef.value)
        }
      })
    }
    
    // 响应式调整
    const resizeCharts = () => {
      hotBooksChart.value?.resize()
      funnelChart.value?.resize()
      heatmapChart.value?.resize()
      distributionChart.value?.resize()
    }
    
    const loadHotBooks = async () => {
      loading.value.hotBooks = true
      try {
        const response = await api.get('/analytics/hotbooks')
        if (response.data.code === 200 && hotBooksChart.value) {
          const data = response.data.data
          const option = {
            title: {
              text: '热卖排行榜 Top 10',
              left: 'center'
            },
            tooltip: {
              trigger: 'axis',
              axisPointer: { type: 'shadow' }
            },
            grid: {
              left: '3%',
              right: '4%',
              bottom: '15%',
              containLabel: true
            },
            xAxis: {
              type: 'category',
              data: data.xAxis || [],
              axisLabel: { 
              rotate: 45,
              interval: 0
              }
            },
            yAxis: { 
              type: 'value',
              name: '热卖指数'
            },
            series: [{
              name: '热卖指数',
              type: 'bar',
              data: data.series || [],
              itemStyle: {
                color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
                  { offset: 0, color: '#83bff6' },
                  { offset: 0.5, color: '#188df0' },
                  { offset: 1, color: '#188df0' }
                ])
              },
              emphasis: {
                itemStyle: {
                  color: new echarts.graphic.LinearGradient(0, 0, 0, 1, [
                    { offset: 0, color: '#2378f7' },
                    { offset: 0.7, color: '#2378f7' },
                    { offset: 1, color: '#83bff6' }
                  ])
                }
              }
            }]
          }
          hotBooksChart.value.setOption(option, true)
        }
      } catch (error) {
        console.error('加载热卖数据失败:', error)
        ElMessage.error('加载热卖排行榜数据失败')
      } finally {
        loading.value.hotBooks = false
      }
    }
    
    const loadFunnel = async () => {
      loading.value.funnel = true
      try {
        const response = await api.get('/analytics/funnel')
        if (response.data.code === 200 && funnelChart.value) {
          const data = response.data.data
          const funnelData = (data.xAxis || []).map((name, index) => ({
            value: data.series[index] || 0,
            name: name
          }))
          
          const option = {
            title: {
              text: '浏览-转化漏斗',
              left: 'center'
            },
            tooltip: {
              trigger: 'item',
              formatter: '{a} <br/>{b}: {c} ({d}%)'
            },
            series: [{
              name: '转化漏斗',
              type: 'funnel',
              left: '10%',
              top: 60,
              bottom: 60,
              width: '80%',
              min: 0,
              max: Math.max(...funnelData.map(d => d.value), 1),
              minSize: '0%',
              maxSize: '100%',
              sort: 'descending',
              gap: 2,
              label: {
                show: true,
                position: 'inside'
              },
              labelLine: {
                length: 10,
                lineStyle: {
                  width: 1,
                  type: 'solid'
                }
              },
              itemStyle: {
                borderColor: '#fff',
                borderWidth: 1
              },
              emphasis: {
                label: {
                  fontSize: 20
                }
              },
              data: funnelData
            }]
          }
          funnelChart.value.setOption(option, true)
        }
      } catch (error) {
        console.error('加载漏斗数据失败:', error)
        ElMessage.error('加载转化漏斗数据失败')
      } finally {
        loading.value.funnel = false
      }
    }
    
    const loadHeatmap = async () => {
      loading.value.heatmap = true
      try {
        const response = await api.get('/analytics/heatmap')
        if (response.data.code === 200 && heatmapChart.value) {
          const data = response.data.data || []
          const option = {
            title: {
              text: '订单时间分布（最近30天）',
              left: 'center'
            },
            tooltip: {
              trigger: 'axis',
              axisPointer: { type: 'shadow' }
            },
            grid: {
              left: '3%',
              right: '4%',
              bottom: '3%',
              containLabel: true
            },
            xAxis: {
              type: 'category',
              data: data.map(d => d[0]) || [],
              axisLabel: {
                rotate: 45,
                interval: 0
              }
            },
            yAxis: {
              type: 'value',
              name: '订单数'
            },
            series: [{
              name: '订单数',
              type: 'bar',
              data: data.map(d => d[1]) || [],
              itemStyle: {
                color: '#5470c6'
              }
            }]
          }
          heatmapChart.value.setOption(option, true)
        }
      } catch (error) {
        console.error('加载热力图数据失败:', error)
        ElMessage.error('加载时间分布数据失败')
      } finally {
        loading.value.heatmap = false
      }
    }
    
    const loadCollegeDistribution = async () => {
      loading.value.distribution = true
      try {
        const response = await api.get(`/analytics/distribution?type=${distributionType.value}`)
        if (response.data.code === 200 && distributionChart.value) {
          const data = response.data.data || []
          const option = {
            title: {
              text: distributionType.value === 'college' ? '学院分布' : '专业分布',
              left: 'center'
            },
            tooltip: {
              trigger: 'item',
              formatter: '{a} <br/>{b}: {c} ({d}%)'
            },
            legend: {
              orient: 'vertical',
              left: 'left',
              top: 'middle'
            },
            series: [{
              name: distributionType.value === 'college' ? '学院' : '专业',
              type: 'pie',
              radius: ['40%', '70%'],
              avoidLabelOverlap: false,
              itemStyle: {
                borderRadius: 10,
                borderColor: '#fff',
                borderWidth: 2
              },
              label: {
                show: true,
                formatter: '{b}: {c}\n({d}%)'
              },
              emphasis: {
                label: {
                  show: true,
                  fontSize: '20',
                  fontWeight: 'bold'
                }
              },
              data: data
            }]
          }
          distributionChart.value.setOption(option, true)
        }
      } catch (error) {
        console.error('加载分布数据失败:', error)
        ElMessage.error('加载分布数据失败')
      } finally {
        loading.value.distribution = false
      }
    }
    
    const loadInventoryAlerts = async () => {
      loading.value.inventory = true
      try {
        const response = await api.get('/analytics/inventory-alert')
        if (response.data.code === 200) {
          inventoryAlerts.value = response.data.data || []
        }
      } catch (error) {
        console.error('加载库存预警失败:', error)
        ElMessage.error('加载库存预警失败')
      } finally {
        loading.value.inventory = false
      }
    }
    
    const refreshHotBooks = () => {
      loadHotBooks()
    }
    
    const refreshFunnel = () => {
      loadFunnel()
    }
    
    const refreshHeatmap = () => {
      loadHeatmap()
    }
    
    const refreshDistribution = () => {
      loadCollegeDistribution()
    }
    
    const refreshInventory = () => {
      loadInventoryAlerts()
    }
    
    const handleDistributionChange = () => {
      loadCollegeDistribution()
    }
    
    onMounted(() => {
      initCharts()
      loadHotBooks()
      loadFunnel()
      loadHeatmap()
      loadCollegeDistribution()
      loadInventoryAlerts()
      
      // 监听窗口大小变化
      window.addEventListener('resize', resizeCharts)
    })
    
    onUnmounted(() => {
      window.removeEventListener('resize', resizeCharts)
      hotBooksChart.value?.dispose()
      funnelChart.value?.dispose()
      heatmapChart.value?.dispose()
      distributionChart.value?.dispose()
    })
    
    return {
      hotBooksChartRef,
      funnelChartRef,
      heatmapChartRef,
      distributionChartRef,
      inventoryAlerts,
      distributionType,
      loading,
      refreshHotBooks,
      refreshFunnel,
      refreshHeatmap,
      refreshDistribution,
      refreshInventory,
      handleDistributionChange
    }
  }
}
</script>

<style scoped>
.analytics {
  max-width: 1400px;
  margin: 0 auto;
  padding: 20px;
}

h1 {
  text-align: center;
  color: #409EFF;
  margin-bottom: 20px;
}
</style>

