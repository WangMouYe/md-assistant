/**
 * 用户相关类型定义
 */

export interface User {
  id: number
  username: string
  email?: string
  avatar_url?: string
  created_at: string
  updated_at?: string
}

export interface LoginRequest {
  username: string
  password: string
}

export interface RegisterRequest {
  username: string
  password: string
}

export interface LoginResponse {
  token: string
  token_type: string
  expires_in: number
  user: User
}
