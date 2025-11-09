<template>
  <div class="publish">
    <el-card>
      <h2>发布书籍</h2>
      <el-form :model="form" :rules="rules" ref="formRef" label-width="100px">
        <el-form-item label="ISBN" prop="isbn">
          <el-input v-model="form.isbn" placeholder="请输入ISBN" />
        </el-form-item>
        <el-form-item label="书名" prop="title">
          <el-input v-model="form.title" placeholder="请输入书名" />
        </el-form-item>
        <el-form-item label="作者" prop="author">
          <el-input v-model="form.author" placeholder="请输入作者" />
        </el-form-item>
        <el-form-item label="出版社">
          <el-input v-model="form.publisher" placeholder="可选" />
        </el-form-item>
        <el-form-item label="版次">
          <el-input v-model="form.edition" placeholder="可选" />
        </el-form-item>
        <el-form-item label="价格" prop="price">
          <el-input-number v-model="form.price" :min="0" :precision="2" />
        </el-form-item>
        <el-form-item label="成色">
          <el-slider v-model="form.condition_level" :min="1" :max="10" />
        </el-form-item>
        <el-form-item label="库存" prop="stock">
          <el-input-number v-model="form.stock" :min="1" />
        </el-form-item>
        <el-form-item label="封面图片">
          <el-upload
            action="#"
            :auto-upload="false"
            :on-change="handleImageChange"
            list-type="picture"
          >
            <el-button>选择图片</el-button>
          </el-upload>
        </el-form-item>
        <el-form-item label="描述">
          <el-input v-model="form.description" type="textarea" :rows="4" placeholder="书籍描述" />
        </el-form-item>
        <el-form-item label="专业标签">
          <el-input v-model="form.tags" placeholder="用逗号分隔" />
        </el-form-item>
        <el-form-item label="适用学院">
          <el-input v-model="form.college" placeholder="可选" />
        </el-form-item>
        <el-form-item label="适用专业">
          <el-input v-model="form.major" placeholder="可选" />
        </el-form-item>
        <el-form-item>
          <el-button type="primary" @click="handleSubmit" :loading="loading">发布</el-button>
          <el-button @click="reset">重置</el-button>
        </el-form-item>
      </el-form>
    </el-card>
  </div>
</template>

<script>
import { ref, reactive } from 'vue'
import api from '@/api'
import { ElMessage } from 'element-plus'

export default {
  name: 'Publish',
  setup() {
    const formRef = ref(null)
    const loading = ref(false)
    
    const form = reactive({
      isbn: '',
      title: '',
      author: '',
      publisher: '',
      edition: '',
      price: 0,
      condition_level: 5,
      stock: 1,
      cover_image: '',
      description: '',
      tags: '',
      college: '',
      major: ''
    })
    
    const rules = {
      isbn: [{ required: true, message: '请输入ISBN', trigger: 'blur' }],
      title: [{ required: true, message: '请输入书名', trigger: 'blur' }],
      author: [{ required: true, message: '请输入作者', trigger: 'blur' }],
      price: [{ required: true, message: '请输入价格', trigger: 'blur' }],
      stock: [{ required: true, message: '请输入库存', trigger: 'blur' }]
    }
    
    const handleImageChange = (file) => {
      // TODO: 上传图片到服务器
      form.cover_image = URL.createObjectURL(file.raw)
    }
    
    const handleSubmit = async () => {
      await formRef.value.validate(async (valid) => {
        if (valid) {
          loading.value = true
          const data = {
            ...form,
            tags: form.tags.split(',').filter(t => t.trim())
          }
          
          try {
            const response = await api.post('/books', data)
            if (response.data.code === 200) {
              ElMessage.success('发布成功，等待审核')
              reset()
            } else {
              ElMessage.error(response.data.msg)
            }
          } catch (error) {
            ElMessage.error('发布失败')
          } finally {
            loading.value = false
          }
        }
      })
    }
    
    const reset = () => {
      Object.assign(form, {
        isbn: '',
        title: '',
        author: '',
        publisher: '',
        edition: '',
        price: 0,
        condition_level: 5,
        stock: 1,
        cover_image: '',
        description: '',
        tags: '',
        college: '',
        major: ''
      })
    }
    
    return {
      form,
      formRef,
      rules,
      loading,
      handleImageChange,
      handleSubmit,
      reset
    }
  }
}
</script>

<style scoped>
.publish {
  max-width: 800px;
  margin: 0 auto;
}
</style>

