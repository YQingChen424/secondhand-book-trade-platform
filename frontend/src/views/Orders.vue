<template>
  <div class="orders">
    <el-tabs v-model="activeTab" @tab-change="handleTabChange">
      <el-tab-pane label="我购买的" name="buyer">
        <el-table :data="orders" style="width: 100%">
          <el-table-column prop="order_no" label="订单号" />
          <el-table-column prop="book.title" label="书籍" />
          <el-table-column prop="quantity" label="数量" />
          <el-table-column prop="total_price" label="总价" />
          <el-table-column prop="status" label="状态">
            <template #default="scope">
              <el-tag :type="getStatusType(scope.row.status)">{{ getStatusText(scope.row.status) }}</el-tag>
            </template>
          </el-table-column>
          <el-table-column label="操作">
            <template #default="scope">
              <el-button size="small" @click="viewOrder(scope.row)">查看</el-button>
              <el-button v-if="scope.row.status === 'pending_payment'" type="primary" size="small" @click="payOrder(scope.row)">支付</el-button>
              <el-button v-if="scope.row.status === 'shipped'" type="success" size="small" @click="completeOrder(scope.row)">确认收货</el-button>
            </template>
          </el-table-column>
        </el-table>
      </el-tab-pane>
      
      <el-tab-pane label="我出售的" name="seller">
        <el-table :data="orders" style="width: 100%">
          <el-table-column prop="order_no" label="订单号" />
          <el-table-column prop="book.title" label="书籍" />
          <el-table-column prop="buyer" label="买家" />
          <el-table-column prop="quantity" label="数量" />
          <el-table-column prop="total_price" label="总价" />
          <el-table-column prop="status" label="状态">
            <template #default="scope">
              <el-tag :type="getStatusType(scope.row.status)">{{ getStatusText(scope.row.status) }}</el-tag>
            </template>
          </el-table-column>
          <el-table-column label="操作">
            <template #default="scope">
              <el-button size="small" @click="viewOrder(scope.row)">查看</el-button>
              <el-button v-if="scope.row.status === 'paid'" type="primary" size="small" @click="shipOrder(scope.row)">发货</el-button>
            </template>
          </el-table-column>
        </el-table>
      </el-tab-pane>
    </el-tabs>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue'
import api from '@/api'
import { ElMessage } from 'element-plus'

export default {
  name: 'Orders',
  setup() {
    const activeTab = ref('buyer')
    const orders = ref([])
    
    const loadOrders = async () => {
      try {
        const response = await api.get('/orders', {
          params: { role: activeTab.value }
        })
        if (response.data.code === 200) {
          orders.value = response.data.data
        }
      } catch (error) {
        ElMessage.error('加载订单失败')
      }
    }
    
    const handleTabChange = () => {
      loadOrders()
    }
    
    const getStatusType = (status) => {
      const map = {
        'pending_payment': 'warning',
        'paid': 'info',
        'shipped': '',
        'completed': 'success',
        'cancelled': 'danger',
        'refunded': 'info'
      }
      return map[status] || ''
    }
    
    const getStatusText = (status) => {
      const map = {
        'pending_payment': '待付款',
        'paid': '已付款',
        'shipped': '已发货',
        'completed': '已完成',
        'cancelled': '已取消',
        'refunded': '已退款'
      }
      return map[status] || status
    }
    
    const viewOrder = (order) => {
      // TODO: 显示订单详情
      console.log(order)
    }
    
    const payOrder = async (order) => {
      try {
        const response = await api.patch(`/orders/${order.id}/status`, { status: 'paid' })
        if (response.data.code === 200) {
          ElMessage.success('支付成功')
          loadOrders()
        }
      } catch (error) {
        ElMessage.error('支付失败')
      }
    }
    
    const shipOrder = async (order) => {
      try {
        const response = await api.patch(`/orders/${order.id}/status`, { status: 'shipped' })
        if (response.data.code === 200) {
          ElMessage.success('发货成功')
          loadOrders()
        }
      } catch (error) {
        ElMessage.error('发货失败')
      }
    }
    
    const completeOrder = async (order) => {
      try {
        const response = await api.patch(`/orders/${order.id}/status`, { status: 'completed' })
        if (response.data.code === 200) {
          ElMessage.success('确认收货成功')
          loadOrders()
        }
      } catch (error) {
        ElMessage.error('操作失败')
      }
    }
    
    onMounted(() => {
      loadOrders()
    })
    
    return {
      activeTab,
      orders,
      handleTabChange,
      getStatusType,
      getStatusText,
      viewOrder,
      payOrder,
      shipOrder,
      completeOrder
    }
  }
}
</script>

<style scoped>
.orders {
  max-width: 1200px;
  margin: 0 auto;
}
</style>

