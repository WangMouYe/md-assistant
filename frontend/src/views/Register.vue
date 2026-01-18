<template>
  <div class="register">
    <div class="register-card">
      <h1>注册 md-assistant</h1>
      <form @submit.prevent="handleRegister">
        <div class="form-group">
          <label>用户名</label>
          <input
            v-model="username"
            type="text"
            placeholder="请输入用户名（3-50个字符）"
            required
            :disabled="loading"
          />
        </div>
        <div class="form-group">
          <label>密码</label>
          <input
            v-model="password"
            type="password"
            placeholder="请输入密码（至少6个字符）"
            required
            :disabled="loading"
          />
        </div>
        <div class="form-group">
          <label>确认密码</label>
          <input
            v-model="confirmPassword"
            type="password"
            placeholder="请再次输入密码"
            required
            :disabled="loading"
          />
        </div>
        <button type="submit" :disabled="loading || !isFormValid">
          {{ loading ? '注册中...' : '注册' }}
        </button>
      </form>
      <p class="error" v-if="error">{{ error }}</p>
      <div class="footer">
        <p>已有账号？<router-link to="/login">立即登录</router-link></p>
      </div>
    </div>
  </div>
</template>

<script setup lang="ts">
import { ref, computed } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth'

const router = useRouter()
const authStore = useAuthStore()

const username = ref('')
const password = ref('')
const confirmPassword = ref('')
const loading = ref(false)
const error = ref('')

const isFormValid = computed(() => {
  return (
    username.value.length >= 3 &&
    username.value.length <= 50 &&
    password.value.length >= 6 &&
    confirmPassword.value.length >= 6
  )
})

const handleRegister = async () => {
  // 表单验证
  if (username.value.length < 3 || username.value.length > 50) {
    error.value = '用户名长度必须在3-50个字符之间'
    return
  }

  if (password.value.length < 6) {
    error.value = '密码长度至少6个字符'
    return
  }

  if (password.value !== confirmPassword.value) {
    error.value = '两次输入的密码不一致'
    return
  }

  loading.value = true
  error.value = ''

  try {
    // 注册
    await authStore.register(username.value, password.value)

    // 注册成功后自动登录
    await authStore.login(username.value, password.value)

    // 跳转到首页
    router.push('/')
  } catch (err: any) {
    error.value = err.message || '注册失败，请稍后重试'
  } finally {
    loading.value = false
  }
}
</script>
