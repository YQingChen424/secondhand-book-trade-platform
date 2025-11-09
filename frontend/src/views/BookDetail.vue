<template>
  <div class="book-detail" v-if="book">
    <el-row :gutter="20">
      <el-col :span="8">
        <el-image :src="book.cover_image || '/default-book.jpg'" style="width: 100%;" />
      </el-col>
      <el-col :span="16">
        <h1>{{ book.title }}</h1>
        <p><strong>作者:</strong> {{ book.author }}</p>
        <p><strong>出版社:</strong> {{ book.publisher }}</p>
        <p><strong>版次:</strong> {{ book.edition }}</p>
        <p><strong>ISBN:</strong> {{ book.isbn }}</p>
        <p><strong>价格:</strong> <span style="color: #f56c6c; font-size: 24px; font-weight: bold;">¥{{ book.price }}</span></p>
        <p><strong>成色:</strong> {{ book.condition_level }}/10</p>
        <p><strong>库存:</strong> {{ book.stock }}</p>
        <p><strong>发布者:</strong> {{ book.owner }}</p>
        <div style="margin-top: 20px;">
          <el-button type="primary" size="large" @click="handleBuy" :disabled="book.stock === 0">立即购买</el-button>
          <el-button @click="handleFavorite" v-if="!isFavorited">收藏</el-button>
          <el-button @click="handleUnfavorite" v-else>取消收藏</el-button>
        </div>
      </el-col>
    </el-row>
    
    <el-row style="margin-top: 40px;">
      <el-col :span="24">
        <el-card>
          <h3>书籍描述</h3>
          <p>{{ book.description || '暂无描述' }}</p>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script>
import { ref, computed, onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useStore } from 'vuex'
import api from '@/api'
import { ElMessage } from 'element-plus'

export default {
  name: 'BookDetail',
  setup() {
    const route = useRoute()
    const router = useRouter()
    const store = useStore()
    const book = ref(null)
    const isFavorited = ref(false)
    
    const loadBook = async () => {
      try {
        const response = await api.get(`/books/${route.params.id}`)
        if (response.data.code === 200) {
          book.value = response.data.data
          checkFavorite()
        }
      } catch (error) {
        ElMessage.error('加载书籍失败')
      }
    }
    
    const checkFavorite = async () => {
      // TODO: 检查是否已收藏
      isFavorited.value = false
    }
    
    const handleBuy = () => {
      if (!store.state.auth.isLoggedIn) {
        router.push('/login')
        return
      }
      
      // 创建订单
      const quantity = 1
      api.post('/orders', {
        book_id: book.value.id,
        quantity: quantity,
        shipping_address: '请填写收货地址',
        payment_method: 'online'
      }).then(response => {
        if (response.data.code === 200) {
          ElMessage.success('订单创建成功')
          router.push('/orders')
        } else {
          ElMessage.error(response.data.msg)
        }
      }).catch(error => {
        ElMessage.error('创建订单失败')
      })
    }
    
    const handleFavorite = async () => {
      try {
        const response = await api.post(`/books/${book.value.id}/favorite`)
        if (response.data.code === 200) {
          isFavorited.value = true
          ElMessage.success('收藏成功')
        }
      } catch (error) {
        ElMessage.error('收藏失败')
      }
    }
    
    const handleUnfavorite = async () => {
      try {
        const response = await api.delete(`/books/${book.value.id}/favorite`)
        if (response.data.code === 200) {
          isFavorited.value = false
          ElMessage.success('取消收藏成功')
        }
      } catch (error) {
        ElMessage.error('取消收藏失败')
      }
    }
    
    onMounted(() => {
      loadBook()
    })
    
    return {
      book,
      isFavorited,
      handleBuy,
      handleFavorite,
      handleUnfavorite
    }
  }
}
</script>

<style scoped>
.book-detail {
  max-width: 1200px;
  margin: 0 auto;
}
</style>

