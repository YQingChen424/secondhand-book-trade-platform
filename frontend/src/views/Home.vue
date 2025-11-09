<template>
  <div class="home">
    <el-row :gutter="20">
      <el-col :span="24">
        <div class="welcome-banner">
          <h1>欢迎来到校园二手书交易平台</h1>
          <p>在这里，您可以轻松买卖二手教材，让知识传递更便捷</p>
        </div>
      </el-col>
    </el-row>
    
    <el-row :gutter="20" style="margin-top: 30px;">
      <el-col :span="24">
        <el-card>
          <template #header>
            <div style="display: flex; justify-content: space-between; align-items: center;">
              <h2 style="margin: 0;">
                <el-icon><Trophy /></el-icon>
                热卖排行榜 Top 10
              </h2>
              <el-button type="primary" size="small" @click="refreshHotBooks" :loading="loading">
                <el-icon><Refresh /></el-icon>
                刷新
              </el-button>
            </div>
          </template>
          <el-row :gutter="20" v-loading="loading">
            <el-col :xs="24" :sm="12" :md="8" :lg="6" v-for="book in hotBooks" :key="book.id" style="margin-bottom: 20px;">
              <el-card 
                shadow="hover" 
                class="book-card"
                @click="goToDetail(book.id)"
                :body-style="{ padding: '10px' }"
              >
                <div class="book-image">
                  <img 
                    :src="book.cover_image || defaultImage" 
                    :alt="book.title"
                    @error="handleImageError"
                  />
                  <div class="book-badge" v-if="book.stock <= 5">
                    <el-tag type="warning" size="small">库存紧张</el-tag>
                  </div>
                </div>
                <div class="book-info">
                  <div class="book-title" :title="book.title">{{ book.title }}</div>
                  <div class="book-author">{{ book.author }}</div>
                  <div class="book-price">¥{{ parseFloat(book.price).toFixed(2) }}</div>
                  <div class="book-score">
                    <el-icon><StarFilled /></el-icon>
                    热卖指数: {{ parseFloat(book.score).toFixed(1) }}
                  </div>
                </div>
              </el-card>
            </el-col>
            <el-col :span="24" v-if="hotBooks.length === 0 && !loading">
              <el-empty description="暂无热卖书籍" />
            </el-col>
          </el-row>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script>
import { ref, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useStore } from 'vuex'
import { Trophy, Refresh, StarFilled } from '@element-plus/icons-vue'
import { ElMessage } from 'element-plus'

export default {
  name: 'Home',
  components: {
    Trophy,
    Refresh,
    StarFilled
  },
  setup() {
    const router = useRouter()
    const store = useStore()
    const hotBooks = ref([])
    const loading = ref(false)
    const defaultImage = 'data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMjAwIiBoZWlnaHQ9IjMwMCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj48cmVjdCB3aWR0aD0iMjAwIiBoZWlnaHQ9IjMwMCIgZmlsbD0iI2Y1ZjVmNSIvPjx0ZXh0IHg9IjUwJSIgeT0iNTAlIiBmb250LXNpemU9IjE0IiBmaWxsPSIjOTk5IiB0ZXh0LWFuY2hvcj0ibWlkZGxlIiBkeT0iLjNlbSI+Tm8gSW1hZ2U8L3RleHQ+PC9zdmc+'
    
    const loadHotBooks = async () => {
      loading.value = true
      try {
        await store.dispatch('books/fetchHotBooks')
        hotBooks.value = store.state.books.hotBooks || []
      } catch (error) {
        console.error('加载热卖书籍失败:', error)
        ElMessage.error('加载热卖书籍失败')
      } finally {
        loading.value = false
      }
    }
    
    const refreshHotBooks = () => {
      loadHotBooks()
    }
    
    const goToDetail = (id) => {
      router.push(`/books/${id}`)
    }
    
    const handleImageError = (e) => {
      e.target.src = defaultImage
    }
    
    onMounted(() => {
      loadHotBooks()
    })
    
    return {
      hotBooks,
      loading,
      defaultImage,
      goToDetail,
      refreshHotBooks,
      handleImageError
    }
  }
}
</script>

<style scoped>
.home {
  max-width: 1200px;
  margin: 0 auto;
  padding: 20px;
}

.welcome-banner {
  text-align: center;
  padding: 40px 20px;
  background: linear-gradient(135deg, #667eea 0%, #764ba2 100%);
  border-radius: 10px;
  color: white;
}

.welcome-banner h1 {
  margin: 0 0 10px 0;
  font-size: 32px;
  color: white;
}

.welcome-banner p {
  margin: 0;
  font-size: 16px;
  opacity: 0.9;
}

.book-card {
  cursor: pointer;
  transition: all 0.3s;
  height: 100%;
}

.book-card:hover {
  transform: translateY(-5px);
  box-shadow: 0 4px 12px rgba(0, 0, 0, 0.15);
}

.book-image {
  position: relative;
  width: 100%;
  height: 200px;
  overflow: hidden;
  border-radius: 4px;
  background: #f5f5f5;
}

.book-image img {
  width: 100%;
  height: 100%;
  object-fit: cover;
}

.book-badge {
  position: absolute;
  top: 10px;
  right: 10px;
}

.book-info {
  margin-top: 10px;
}

.book-title {
  font-weight: bold;
  font-size: 14px;
  color: #333;
  margin-bottom: 5px;
  overflow: hidden;
  text-overflow: ellipsis;
  white-space: nowrap;
}

.book-author {
  color: #999;
  font-size: 12px;
  margin-bottom: 8px;
}

.book-price {
  color: #f56c6c;
  font-size: 18px;
  font-weight: bold;
  margin-bottom: 5px;
}

.book-score {
  color: #999;
  font-size: 12px;
  display: flex;
  align-items: center;
  gap: 4px;
}
</style>

