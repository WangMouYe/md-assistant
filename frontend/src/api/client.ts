import axios, { AxiosInstance, AxiosError, InternalAxiosRequestConfig, AxiosResponse } from 'axios'

// API 响应格式
export interface ApiResponse<T = any> {
  code: number
  message: string
  data?: T
  detail?: string
}

// 分页响应格式
export interface PaginatedResponse<T = any> {
  items: T[]
  total: number
  page: number
  page_size: number
  total_pages: number
}

// 创建 axios 实例
const apiClient: AxiosInstance = axios.create({
  baseURL: import.meta.env.VITE_API_BASE_URL || 'http://localhost:8000/api',
  timeout: 30000,
  headers: {
    'Content-Type': 'application/json',
  },
})

// 请求拦截器：添加 Token
apiClient.interceptors.request.use(
  (config: InternalAxiosRequestConfig) => {
    const token = localStorage.getItem('token')
    if (token && config.headers) {
      config.headers.Authorization = `Bearer ${token}`
    }
    return config
  },
  (error: AxiosError) => {
    return Promise.reject(error)
  }
)

// 响应拦截器：统一处理错误
apiClient.interceptors.response.use(
  (response: AxiosResponse<ApiResponse>) => {
    return response
  },
  (error: AxiosError<ApiResponse>) => {
    if (error.response) {
      const { status, data } = error.response

      // 401: 未认证，清除 Token 并跳转登录
      if (status === 401) {
        localStorage.removeItem('token')
        window.location.href = '/login'
      }

      // 返回错误信息
      return Promise.reject({
        code: data?.code || status,
        message: data?.message || '请求失败',
        detail: data?.detail,
      })
    }

    // 网络错误
    return Promise.reject({
      code: 0,
      message: '网络错误，请检查网络连接',
    })
  }
)

export default apiClient
