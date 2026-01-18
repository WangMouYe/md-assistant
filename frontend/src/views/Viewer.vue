<template>
  <div class="viewer">
    <h1>文档查看页面</h1>
    <p>文档 ID: {{ documentId }}</p>
    <button @click="goBack">返回首页</button>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { useRoute, useRouter } from 'vue-router'

const route = useRoute()
const router = useRouter()

const documentId = computed(() => route.params.id as string)

const goBack = () => {
  router.push('/')
}
</script>

<style scoped>
.viewer {
  padding: 2rem;
}

h1 {
  margin-bottom: 1rem;
}

button {
  padding: 0.5rem 1rem;
  background-color: #1890ff;
  color: white;
  border: none;
  border-radius: 4px;
  cursor: pointer;
}

button:hover {
  background-color: #40a9ff;
}
</style>
