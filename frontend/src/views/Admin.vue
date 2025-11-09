<template>
  <div class="admin">
    <el-tabs v-model="activeTab">
      <el-tab-pane label="用户管理" name="users">
        <el-table :data="users" style="width: 100%">
          <el-table-column prop="username" label="用户名" />
          <el-table-column prop="email" label="邮箱" />
          <el-table-column prop="role" label="角色">
            <template #default="scope">
              <el-tag :type="scope.row.role === 'admin' ? 'danger' : ''">{{ scope.row.role === 'admin' ? '管理员' : '学生' }}</el-tag>
            </template>
          </el-table-column>
          <el-table-column prop="college" label="学院" />
          <el-table-column prop="major" label="专业" />
        </el-table>
      </el-tab-pane>
      
      <el-tab-pane label="图书审核" name="books">
        <el-table :data="pendingBooks" style="width: 100%">
          <el-table-column prop="title" label="书名" />
          <el-table-column prop="author" label="作者" />
          <el-table-column prop="price" label="价格" />
          <el-table-column prop="owner" label="发布者" />
          <el-table-column label="操作">
            <template #default="scope">
              <el-button type="success" size="small" @click="approveBook(scope.row, true)">通过</el-button>
              <el-button type="danger" size="small" @click="approveBook(scope.row, false)">拒绝</el-button>
            </template>
          </el-table-column>
        </el-table>
      </el-tab-pane>
      
      <el-tab-pane label="订单监控" name="orders">
        <el-table :data="orders" style="width: 100%">
          <el-table-column prop="order_no" label="订单号" />
          <el-table-column prop="buyer" label="买家" />
          <el-table-column prop="seller" label="卖家" />
          <el-table-column prop="total_price" label="总价" />
          <el-table-column prop="status" label="状态">
            <template #default="scope">
              <el-tag>{{ getStatusText(scope.row.status) }}</el-tag>
            </template>
          </el-table-column>
        </el-table>
      </el-tab-pane>
      
      <el-tab-pane label="系统配置" name="config">
        <el-card>
          <h3>热卖指数权重配置</h3>
          <el-form :model="config" label-width="200px">
            <el-form-item label="浏览量权重 (α)">
              <el-input-number v-model="config.alpha" :min="0" :max="1" :step="0.1" />
            </el-form-item>
            <el-form-item label="销量权重 (β)">
              <el-input-number v-model="config.beta" :min="0" :max="1" :step="0.1" />
            </el-form-item>
            <el-form-item label="收藏数权重 (γ)">
              <el-input-number v-model="config.gamma" :min="0" :max="1" :step="0.1" />
            </el-form-item>
            <el-form-item>
              <el-button type="primary" @click="saveConfig">保存配置</el-button>
            </el-form-item>
          </el-form>
        </el-card>
      </el-tab-pane>
      
      <el-tab-pane label="数据导出" name="export">
        <el-card>
          <h3>数据导出</h3>
          <el-button @click="exportBooks('excel')">导出书籍数据 (Excel)</el-button>
          <el-button @click="exportBooks('csv')">导出书籍数据 (CSV)</el-button>
          <el-button @click="exportOrders('excel')">导出订单数据 (Excel)</el-button>
          <el-button @click="exportOrders('csv')">导出订单数据 (CSV)</el-button>
        </el-card>
      </el-tab-pane>
    </el-tabs>
  </div>
</template>

<script>
import { ref, reactive, onMounted } from 'vue'
import api from '@/api'
import { ElMessage } from 'element-plus'

export default {
  name: 'Admin',
  setup() {
    const activeTab = ref('users')
    const users = ref([])
    const pendingBooks = ref([])
    const orders = ref([])
    
    const config = reactive({
      alpha: 0.3,
      beta: 0.5,
      gamma: 0.2
    })
    
    const loadUsers = async () => {
      try {
        const response = await api.get('/admin/users')
        if (response.data.code === 200) {
          users.value = response.data.data.items || []
        }
      } catch (error) {
        ElMessage.error('加载用户失败')
      }
    }
    
    const loadPendingBooks = async () => {
      try {
        const response = await api.get('/admin/books/pending')
        if (response.data.code === 200) {
          pendingBooks.value = response.data.data
        }
      } catch (error) {
        ElMessage.error('加载待审核书籍失败')
      }
    }
    
    const loadOrders = async () => {
      try {
        const response = await api.get('/admin/orders')
        if (response.data.code === 200) {
          orders.value = response.data.data.items || []
        }
      } catch (error) {
        ElMessage.error('加载订单失败')
      }
    }
    
    const loadConfig = async () => {
      try {
        const response = await api.get('/admin/config')
        if (response.data.code === 200) {
          const data = response.data.data
          config.alpha = parseFloat(data.hot_score_alpha?.value || 0.3)
          config.beta = parseFloat(data.hot_score_beta?.value || 0.5)
          config.gamma = parseFloat(data.hot_score_gamma?.value || 0.2)
        }
      } catch (error) {
        ElMessage.error('加载配置失败')
      }
    }
    
    const approveBook = async (book, approve) => {
      try {
        const response = await api.post(`/admin/books/${book.id}/approve`, {
          action: approve ? 'approve' : 'reject'
        })
        if (response.data.code === 200) {
          ElMessage.success(approve ? '审核通过' : '审核拒绝')
          loadPendingBooks()
        }
      } catch (error) {
        ElMessage.error('操作失败')
      }
    }
    
    const saveConfig = async () => {
      try {
        const response = await api.put('/admin/config', {
          hot_score_alpha: { value: config.alpha.toString() },
          hot_score_beta: { value: config.beta.toString() },
          hot_score_gamma: { value: config.gamma.toString() }
        })
        if (response.data.code === 200) {
          ElMessage.success('配置保存成功')
        }
      } catch (error) {
        ElMessage.error('保存配置失败')
      }
    }
    
    const exportBooks = (format) => {
      window.open(`/api/admin/export/books?format=${format}`)
    }
    
    const exportOrders = (format) => {
      window.open(`/api/admin/export/orders?format=${format}`)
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
    
    onMounted(() => {
      loadUsers()
      loadPendingBooks()
      loadOrders()
      loadConfig()
    })
    
    return {
      activeTab,
      users,
      pendingBooks,
      orders,
      config,
      approveBook,
      saveConfig,
      exportBooks,
      exportOrders,
      getStatusText
    }
  }
}
</script>

<style scoped>
.admin {
  max-width: 1400px;
  margin: 0 auto;
}
</style>

