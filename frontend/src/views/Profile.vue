<template>
  <div class="profile">
    <el-card>
      <h2>个人中心</h2>
      <el-form :model="form" label-width="100px">
        <el-form-item label="用户名">
          <el-input v-model="form.username" disabled />
        </el-form-item>
        <el-form-item label="邮箱">
          <el-input v-model="form.email" disabled />
        </el-form-item>
        <el-form-item label="角色">
          <el-input :value="form.role === 'admin' ? '管理员' : '学生'" disabled />
        </el-form-item>
        <el-form-item label="学院">
          <el-input v-model="form.college" />
        </el-form-item>
        <el-form-item label="专业">
          <el-input v-model="form.major" />
        </el-form-item>
        <el-form-item label="手机号">
          <el-input v-model="form.phone" />
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="handleUpdate" :loading="loading">保存</el-button>
        </el-form-item>
      </el-form>
    </el-card>
    
    <el-card style="margin-top: 20px;">
      <h3>我的发布</h3>
      <el-table :data="myBooks" style="width: 100%">
        <el-table-column prop="title" label="书名" />
        <el-table-column prop="price" label="价格" />
        <el-table-column prop="stock" label="库存" />
        <el-table-column prop="status" label="状态">
          <template #default="scope">
            <el-tag :type="getStatusType(scope.row.status)">{{ getStatusText(scope.row.status) }}</el-tag>
          </template>
        </el-table-column>
        <el-table-column label="操作">
          <template #default="scope">
            <el-button size="small" @click="editBook(scope.row)">编辑</el-button>
            <el-button size="small" type="danger" @click="deleteBook(scope.row)">下架</el-button>
          </template>
        </el-table-column>
      </el-table>
    </el-card>
  </div>
</template>

<script>
import { ref, reactive, onMounted } from 'vue'
import { useStore } from 'vuex'
import api from '@/api'
import { ElMessage, ElMessageBox } from 'element-plus'

export default {
  name: 'Profile',
  setup() {
    const store = useStore()
    const loading = ref(false)
    const myBooks = ref([])
    
    const form = reactive({
      username: '',
      email: '',
      role: '',
      college: '',
      major: '',
      phone: ''
    })
    
    const loadProfile = async () => {
      try {
        const response = await api.get('/auth/profile')
        if (response.data.code === 200) {
          Object.assign(form, response.data.data)
        }
      } catch (error) {
        ElMessage.error('加载用户信息失败')
      }
    }
    
    const loadMyBooks = async () => {
      // TODO: 加载我的书籍列表
      myBooks.value = []
    }
    
    const handleUpdate = async () => {
      loading.value = true
      try {
        const response = await api.put('/auth/profile', form)
        if (response.data.code === 200) {
          ElMessage.success('更新成功')
          await store.dispatch('auth/getProfile')
        }
      } catch (error) {
        ElMessage.error('更新失败')
      } finally {
        loading.value = false
      }
    }
    
    const getStatusType = (status) => {
      const map = {
        'pending': 'warning',
        'approved': 'success',
        'rejected': 'danger',
        'sold_out': 'info',
        'offline': ''
      }
      return map[status] || ''
    }
    
    const getStatusText = (status) => {
      const map = {
        'pending': '待审核',
        'approved': '已通过',
        'rejected': '已拒绝',
        'sold_out': '已售罄',
        'offline': '已下架'
      }
      return map[status] || status
    }
    
    const editBook = (book) => {
      // TODO: 跳转到编辑页面
      console.log(book)
    }
    
    const deleteBook = async (book) => {
      try {
        await ElMessageBox.confirm('确定要下架这本书吗？', '提示', {
          type: 'warning'
        })
        
        const response = await api.delete(`/books/${book.id}`)
        if (response.data.code === 200) {
          ElMessage.success('下架成功')
          loadMyBooks()
        }
      } catch (error) {
        if (error !== 'cancel') {
          ElMessage.error('下架失败')
        }
      }
    }
    
    onMounted(() => {
      loadProfile()
      loadMyBooks()
    })
    
    return {
      form,
      loading,
      myBooks,
      handleUpdate,
      getStatusType,
      getStatusText,
      editBook,
      deleteBook
    }
  }
}
</script>

<style scoped>
.profile {
  max-width: 1000px;
  margin: 0 auto;
}
</style>

