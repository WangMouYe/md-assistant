import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import Storage from '../utils/storage'
import type { User } from '../types/user'

export const useAuthStore = defineStore('auth', () => {
  // 状态
  const token = ref<string | null>(Storage.getToken())
  const user = ref<User | null>(Storage.getUser())

  // 计算属性
  const isAuthenticated = computed(() => !!token.value)

  // 登录
  const login = async (username: string, password: string) => {
    // 这里先使用模拟数据，后续会替换为真实 API 调用
    const mockToken = 'mock-token-' + Date.now()
    const mockUser: User = {
      id: 1,
      username: username,
      email: `${username}@example.com`,
      created_at: new Date().toISOString(),
    }

    token.value = mockToken
    user.value = mockUser

    Storage.setToken(mockToken)
    Storage.setUser(mockUser)

    return { token: mockToken, user: mockUser }
  }

  // 注册
  const register = async (username: string, password: string) => {
    // 这里先使用模拟数据，后续会替换为真实 API 调用
    const mockUser: User = {
      id: Date.now(),
      username: username,
      email: `${username}@example.com`,
      created_at: new Date().toISOString(),
    }

    return mockUser
  }

  // 登出
  const logout = () => {
    token.value = null
    user.value = null
    Storage.removeToken()
    Storage.removeUser()
  }

  // 获取当前用户信息
  const fetchCurrentUser = async () => {
    // 这里先使用本地存储的数据，后续会替换为真实 API 调用
    const storedUser = Storage.getUser<User>()
    if (storedUser) {
      user.value = storedUser
      return storedUser
    }
    return null
  }

  return {
    token,
    user,
    isAuthenticated,
    login,
    register,
    logout,
    fetchCurrentUser,
  }
})
