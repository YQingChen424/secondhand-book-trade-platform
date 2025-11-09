<template>
  <div class="chat">
    <el-row :gutter="20">
      <el-col :span="6">
        <el-card>
          <h3>对话列表</h3>
          <el-menu>
            <el-menu-item v-for="user in chatUsers" :key="user.id" @click="selectUser(user)">
              {{ user.username }}
              <el-badge v-if="user.unread > 0" :value="user.unread" />
            </el-menu-item>
          </el-menu>
        </el-card>
      </el-col>
      
      <el-col :span="18">
        <el-card>
          <div v-if="selectedUser">
            <h3>与 {{ selectedUser.username }} 的对话</h3>
            <div class="message-list" ref="messageListRef">
              <div v-for="msg in messages" :key="msg.id" :class="['message', msg.sender_id === currentUserId ? 'sent' : 'received']">
                <div class="message-content">{{ msg.content }}</div>
                <div class="message-time">{{ formatTime(msg.created_at) }}</div>
              </div>
            </div>
            <el-input
              v-model="newMessage"
              type="textarea"
              :rows="3"
              placeholder="输入消息..."
              @keyup.enter="sendMessage"
            />
            <el-button type="primary" @click="sendMessage" style="margin-top: 10px;">发送</el-button>
          </div>
          <div v-else>
            <p>请选择对话对象</p>
          </div>
        </el-card>
      </el-col>
    </el-row>
  </div>
</template>

<script>
import { ref, onMounted, nextTick } from 'vue'
import { useStore } from 'vuex'
import api from '@/api'
import { ElMessage } from 'element-plus'

export default {
  name: 'Chat',
  setup() {
    const store = useStore()
    const currentUserId = store.state.auth.user?.id
    const selectedUser = ref(null)
    const messages = ref([])
    const chatUsers = ref([])
    const newMessage = ref('')
    const messageListRef = ref(null)
    
    const loadChatUsers = async () => {
      // TODO: 加载对话用户列表
      chatUsers.value = []
    }
    
    const selectUser = async (user) => {
      selectedUser.value = user
      await loadMessages(user.id)
    }
    
    const loadMessages = async (userId) => {
      try {
        const response = await api.get('/messages', {
          params: { user_id: userId }
        })
        if (response.data.code === 200) {
          messages.value = response.data.data
          scrollToBottom()
        }
      } catch (error) {
        ElMessage.error('加载消息失败')
      }
    }
    
    const sendMessage = async () => {
      if (!newMessage.value.trim() || !selectedUser.value) {
        return
      }
      
      try {
        const response = await api.post('/messages', {
          receiver_id: selectedUser.value.id,
          content: newMessage.value
        })
        if (response.data.code === 200) {
          newMessage.value = ''
          await loadMessages(selectedUser.value.id)
        }
      } catch (error) {
        ElMessage.error('发送失败')
      }
    }
    
    const scrollToBottom = () => {
      nextTick(() => {
        if (messageListRef.value) {
          messageListRef.value.scrollTop = messageListRef.value.scrollHeight
        }
      })
    }
    
    const formatTime = (timeStr) => {
      if (!timeStr) return ''
      const date = new Date(timeStr)
      return date.toLocaleString('zh-CN')
    }
    
    onMounted(() => {
      loadChatUsers()
    })
    
    return {
      currentUserId,
      selectedUser,
      messages,
      chatUsers,
      newMessage,
      messageListRef,
      selectUser,
      sendMessage,
      formatTime
    }
  }
}
</script>

<style scoped>
.chat {
  max-width: 1200px;
  margin: 0 auto;
}

.message-list {
  height: 400px;
  overflow-y: auto;
  margin-bottom: 20px;
  padding: 10px;
  border: 1px solid #ddd;
  border-radius: 4px;
}

.message {
  margin-bottom: 15px;
}

.message.sent {
  text-align: right;
}

.message.received {
  text-align: left;
}

.message-content {
  display: inline-block;
  padding: 8px 12px;
  border-radius: 4px;
  max-width: 70%;
}

.message.sent .message-content {
  background-color: #409EFF;
  color: white;
}

.message.received .message-content {
  background-color: #f0f0f0;
  color: #333;
}

.message-time {
  font-size: 12px;
  color: #999;
  margin-top: 4px;
}
</style>

