import apiClient, { type ApiResponse } from './client'
import type { LoginRequest, RegisterRequest, LoginResponse, User } from '../types/user'

/**
 * 用户注册
 */
export const register = async (data: RegisterRequest): Promise<User> => {
  const response = await apiClient.post<ApiResponse<User>>('/auth/register', data)
  return response.data.data!
}

/**
 * 用户登录
 */
export const login = async (data: LoginRequest): Promise<LoginResponse> => {
  const response = await apiClient.post<ApiResponse<LoginResponse>>('/auth/login', data)
  return response.data.data!
}

/**
 * 获取当前用户信息
 */
export const getCurrentUser = async (): Promise<User> => {
  const response = await apiClient.get<ApiResponse<User>>('/auth/me')
  return response.data.data!
}
