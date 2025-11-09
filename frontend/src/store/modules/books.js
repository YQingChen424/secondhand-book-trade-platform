import api from '@/api'

const state = {
  books: [],
  currentBook: null,
  hotBooks: []
}

const mutations = {
  SET_BOOKS(state, books) {
    state.books = books
  },
  SET_CURRENT_BOOK(state, book) {
    state.currentBook = book
  },
  SET_HOT_BOOKS(state, books) {
    state.hotBooks = books
  }
}

const actions = {
  async fetchBooks({ commit }, params = {}) {
    try {
      const response = await api.get('/books', { params })
      if (response.data.code === 200) {
        commit('SET_BOOKS', response.data.data.items || [])
        return response.data.data
      }
    } catch (error) {
      console.error('获取书籍列表失败:', error)
    }
  },
  async fetchBook({ commit }, id) {
    try {
      const response = await api.get(`/books/${id}`)
      if (response.data.code === 200) {
        commit('SET_CURRENT_BOOK', response.data.data)
        return response.data.data
      }
    } catch (error) {
      console.error('获取书籍详情失败:', error)
    }
  },
  async fetchHotBooks({ commit }) {
    try {
      const response = await api.get('/books/hot')
      if (response.data.code === 200) {
        commit('SET_HOT_BOOKS', response.data.data)
        return response.data.data
      }
    } catch (error) {
      console.error('获取热卖书籍失败:', error)
    }
  }
}

export default {
  namespaced: true,
  state,
  mutations,
  actions
}

