<template>
  <div id="app">
    <el-container>
      <el-header>
        <el-menu
          mode="horizontal"
          :default-active="activeIndex"
          router
        >
          <el-menu-item index="/">首页</el-menu-item>
          <el-menu-item index="/books">书籍列表</el-menu-item>
          <el-menu-item index="/publish" v-if="isLoggedIn">发布书籍</el-menu-item>
          <el-menu-item index="/orders" v-if="isLoggedIn">我的订单</el-menu-item>
          <el-menu-item index="/chat" v-if="isLoggedIn">消息</el-menu-item>
          <el-menu-item index="/profile" v-if="isLoggedIn">个人中心</el-menu-item>
          <el-menu-item index="/admin" v-if="isAdmin">后台管理</el-menu-item>
          <el-menu-item index="/analytics">数据可视化</el-menu-item>
          <el-menu-item index="/help">帮助</el-menu-item>
          <el-menu-item v-if="!isLoggedIn" @click="handleLogin">登录</el-menu-item>
          <el-menu-item v-else @click="handleLogout">退出</el-menu-item>
        </el-menu>
      </el-header>
      <el-main>
        <router-view />
      </el-main>
    </el-container>
  </div>
</template>

<script>
import { computed } from 'vue'
import { useRouter } from 'vue-router'
import { useStore } from 'vuex'

export default {
  name: 'App',
  setup() {
    const router = useRouter()
    const store = useStore()
    
    const isLoggedIn = computed(() => store.state.auth.isLoggedIn)
    const isAdmin = computed(() => store.state.auth.user?.role === 'admin')
    const activeIndex = computed(() => router.currentRoute.value.path)
    
    const handleLogin = () => {
      router.push('/login')
    }
    
    const handleLogout = () => {
      store.dispatch('auth/logout')
      router.push('/')
    }
    
    return {
      isLoggedIn,
      isAdmin,
      activeIndex,
      handleLogin,
      handleLogout
    }
  }
}
</script>

<style>
#app {
  font-family: Avenir, Helvetica, Arial, sans-serif;
  -webkit-font-smoothing: antialiased;
  -moz-osx-font-smoothing: grayscale;
}

.el-header {
  background-color: #409EFF;
  color: #fff;
  line-height: 60px;
}

.el-main {
  min-height: calc(100vh - 60px);
  padding: 20px;
}
</style>

