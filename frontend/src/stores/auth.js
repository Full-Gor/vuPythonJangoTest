import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import api from '../api'

export const useAuthStore = defineStore('auth', () => {
  const user = ref(null)
  const loading = ref(true)

  const isAuthenticated = computed(() => !!user.value)
  const isAdmin = computed(() => user.value?.is_admin || false)

  async function checkAuth() {
    try {
      const response = await api.get('/auth/user/')
      if (response.data.authenticated) {
        user.value = response.data.user
      } else {
        user.value = null
      }
    } catch (error) {
      user.value = null
    } finally {
      loading.value = false
    }
  }

  async function login(username, password) {
    const response = await api.post('/auth/login/', { username, password })
    user.value = response.data.user
    return response.data
  }

  async function register(username, password) {
    const response = await api.post('/auth/register/', { username, password })
    user.value = response.data.user
    return response.data
  }

  async function logout() {
    await api.post('/auth/logout/')
    user.value = null
  }

  return {
    user,
    loading,
    isAuthenticated,
    isAdmin,
    checkAuth,
    login,
    register,
    logout
  }
})
