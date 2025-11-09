import api from '@/api'

const state = {
  token: localStorage.getItem('token') || '',
  user: JSON.parse(localStorage.getItem('user') || 'null'),
  isLoggedIn: !!localStorage.getItem('token')
}

const mutations = {
  SET_TOKEN(state, token) {
    state.token = token
    if (token) {
      localStorage.setItem('token', token)
    } else {
      localStorage.removeItem('token')
    }
  },
  SET_USER(state, user) {
    state.user = user
    if (user) {
      localStorage.setItem('user', JSON.stringify(user))
    } else {
      localStorage.removeItem('user')
    }
  },
  SET_LOGGED_IN(state, status) {
    state.isLoggedIn = status
  }
}

const actions = {
  async login({ commit }, { username, password }) {
    try {
      const response = await api.post('/auth/login', { username, password })
      if (response.data.code === 200) {
        commit('SET_TOKEN', response.data.data.token)
        commit('SET_USER', response.data.data.user)
        commit('SET_LOGGED_IN', true)
        return { success: true }
      } else {
        return { success: false, message: response.data.msg }
      }
    } catch (error) {
      return { success: false, message: error.message }
    }
  },
  async register({ commit }, userData) {
    try {
      const response = await api.post('/auth/register', userData)
      if (response.data.code === 200) {
        return { success: true, message: response.data.msg }
      } else {
        return { success: false, message: response.data.msg }
      }
    } catch (error) {
      return { success: false, message: error.message }
    }
  },
  async logout({ commit }) {
    commit('SET_TOKEN', '')
    commit('SET_USER', null)
    commit('SET_LOGGED_IN', false)
  },
  async getProfile({ commit }) {
    try {
      const response = await api.get('/auth/profile')
      if (response.data.code === 200) {
        commit('SET_USER', response.data.data)
        return { success: true, user: response.data.data }
      }
    } catch (error) {
      console.error('获取用户信息失败:', error)
    }
  }
}

export default {
  namespaced: true,
  state,
  mutations,
  actions
}

