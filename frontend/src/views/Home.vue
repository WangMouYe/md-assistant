<template>
  <div class="home">
    <h1>md-assistant</h1>
    <p>Markdown 文档管理系统</p>
    <div class="actions">
      <button @click="goToEditor">新建文档</button>
      <button @click="logout">退出登录</button>
    </div>
  </div>
</template>

<script setup lang="ts">
import { useRouter } from 'vue-router'
import Storage from '../utils/storage'

const router = useRouter()

const goToEditor = () => {
  router.push('/editor')
}

const logout = () => {
  Storage.removeToken()
  Storage.removeUser()
  router.push('/login')
}
</script>

<style scoped>
.home {
  display: flex;
  flex-direction: column;
  align-items: center;
  justify-content: center;
  min-height: 100vh;
  padding: 20px;
}

h1 {
  font-size: 2.5rem;
  margin-bottom: 1rem;
}

p {
  font-size: 1.2rem;
  color: #666;
  margin-bottom: 2rem;
}

.actions {
  display: flex;
  gap: 1rem;
}

button {
  padding: 0.75rem 1.5rem;
  font-size: 1rem;
  border: none;
  border-radius: 4px;
  background-color: #1890ff;
  color: white;
  cursor: pointer;
  transition: background-color 0.3s;
}

button:hover {
  background-color: #40a9ff;
}
</style>
