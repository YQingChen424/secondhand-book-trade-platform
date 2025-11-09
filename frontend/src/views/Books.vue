<template>
  <div class="books">
    <el-row :gutter="20">
      <el-col :span="6">
        <el-card>
          <h3>筛选条件</h3>
          <el-form :model="filters" label-width="80px">
            <el-form-item label="关键词">
              <el-input v-model="filters.keyword" placeholder="书名/作者/ISBN" />
            </el-form-item>
            <el-form-item label="学院">
              <el-input v-model="filters.college" placeholder="学院" />
            </el-form-item>
            <el-form-item label="专业">
              <el-input v-model="filters.major" placeholder="专业" />
            </el-form-item>
            <el-form-item label="价格区间">
              <el-input-number v-model="filters.min_price" :min="0" placeholder="最低价" />
              <span style="margin: 0 10px;">-</span>
              <el-input-number v-model="filters.max_price" :min="0" placeholder="最高价" />
            </el-form-item>
            <el-form-item label="成色">
              <el-slider v-model="filters.condition_level" :min="1" :max="10" />
            </el-form-item>
            <el-form-item label="排序">
              <el-select v-model="filters.sort">
                <el-option label="热卖指数" value="score" />
                <el-option label="价格从低到高" value="price_asc" />
                <el-option label="价格从高到低" value="price_desc" />
                <el-option label="最新发布" value="created_at" />
              </el-select>
            </el-form-item>
            <el-form-item>
              <el-button type="primary" @click="search">搜索</el-button>
              <el-button @click="reset">重置</el-button>
            </el-form-item>
          </el-form>
        </el-card>
      </el-col>
      
      <el-col :span="18">
        <el-card v-loading="loading">
          <template #header>
            <div style="display: flex; justify-content: space-between; align-items: center;">
              <span>搜索结果 (共 {{ pagination.total }} 本)</span>
              <el-button size="small" @click="loadBooks">
                <el-icon><Refresh /></el-icon>
                刷新
              </el-button>
            </div>
          </template>
          
          <el-row :gutter="20" v-if="books.length > 0">
            <el-col :xs="24" :sm="12" :md="8" v-for="book in books" :key="book.id" style="margin-bottom: 20px;">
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
                    <el-tag :type="book.stock === 0 ? 'danger' : 'warning'" size="small">
                      {{ book.stock === 0 ? '售罄' : '库存紧张' }}
                    </el-tag>
                  </div>
                </div>
                <div class="book-info">
                  <div class="book-title" :title="book.title">{{ book.title }}</div>
                  <div class="book-author">{{ book.author }}</div>
                  <div class="book-price">¥{{ parseFloat(book.price).toFixed(2) }}</div>
                  <div class="book-meta">
                    <span>库存: {{ book.stock }}</span>
                    <span>成色: {{ book.condition_level }}/10</span>
                  </div>
                </div>
              </el-card>
            </el-col>
          </el-row>
          
          <el-empty v-else-if="!loading" description="暂无书籍" />
        </el-card>
        
        <el-pagination
          v-model:current-page="pagination.page"
          v-model:page-size="pagination.per_page"
          :total="pagination.total"
          :page-sizes="[12, 24, 48]"
          layout="total, sizes, prev, pager, next, jumper"
          @size-change="handleSizeChange"
          @current-change="handlePageChange"
          style="margin-top: 20px; justify-content: center;"
        />
      </el-col>
    </el-row>
  </div>
</template>

<script>
import { ref, reactive, onMounted } from 'vue'
import { useRouter } from 'vue-router'
import api from '@/api'
import { ElMessage } from 'element-plus'
import { Refresh } from '@element-plus/icons-vue'

export default {
  name: 'Books',
  components: {
    Refresh
  },
  setup() {
    const router = useRouter()
    const books = ref([])
    const loading = ref(false)
    const defaultImage = 'data:image/svg+xml;base64,PHN2ZyB3aWR0aD0iMjAwIiBoZWlnaHQ9IjMwMCIgeG1sbnM9Imh0dHA6Ly93d3cudzMub3JnLzIwMDAvc3ZnIj48cmVjdCB3aWR0aD0iMjAwIiBoZWlnaHQ9IjMwMCIgZmlsbD0iI2Y1ZjVmNSIvPjx0ZXh0IHg9IjUwJSIgeT0iNTAlIiBmb250LXNpemU9IjE0IiBmaWxsPSIjOTk5IiB0ZXh0LWFuY2hvcj0ibWlkZGxlIiBkeT0iLjNlbSI+Tm8gSW1hZ2U8L3RleHQ+PC9zdmc+'
    
    const pagination = reactive({
      page: 1,
      per_page: 12,
      total: 0
    })
    
    const filters = reactive({
      keyword: '',
      college: '',
      major: '',
      min_price: null,
      max_price: null,
      condition_level: 1,
      sort: 'score'
    })
    
    const loadBooks = async () => {
      loading.value = true
      const params = {
        page: pagination.page,
        per_page: pagination.per_page,
        ...filters
      }
      
      // 清理空值
      Object.keys(params).forEach(key => {
        if (params[key] === '' || params[key] === null) {
          delete params[key]
        }
      })
      
      try {
        const response = await api.get('/books', { params })
        if (response.data.code === 200) {
          books.value = response.data.data.items || []
          pagination.total = response.data.data.total || 0
        } else {
          ElMessage.warning(response.data.msg || '获取书籍列表失败')
        }
      } catch (error) {
        console.error('加载书籍列表失败:', error)
        ElMessage.error('加载书籍列表失败，请稍后重试')
      } finally {
        loading.value = false
      }
    }
    
    const search = () => {
      pagination.page = 1
      loadBooks()
    }
    
    const reset = () => {
      Object.assign(filters, {
        keyword: '',
        college: '',
        major: '',
        min_price: null,
        max_price: null,
        condition_level: 1,
        sort: 'score'
      })
      search()
    }
    
    const handlePageChange = () => {
      loadBooks()
    }
    
    const handleSizeChange = () => {
      pagination.page = 1
      loadBooks()
    }
    
    const goToDetail = (id) => {
      router.push(`/books/${id}`)
    }
    
    const handleImageError = (e) => {
      e.target.src = defaultImage
    }
    
    onMounted(() => {
      loadBooks()
    })
    
    return {
      books,
      pagination,
      filters,
      loading,
      defaultImage,
      search,
      reset,
      handlePageChange,
      handleSizeChange,
      goToDetail,
      handleImageError,
      loadBooks
    }
  }
}
</script>

<style scoped>
.books {
  max-width: 1400px;
  margin: 0 auto;
  padding: 20px;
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

.book-meta {
  color: #999;
  font-size: 12px;
  display: flex;
  justify-content: space-between;
}
</style>

