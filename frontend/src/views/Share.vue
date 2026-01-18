<template>
  <div class="share">
    <h1>分享页面</h1>
    <p>分享 ID: {{ shareId }}</p>
  </div>
</template>

<script setup lang="ts">
import { computed } from 'vue'
import { useRoute } from 'vue-router'

const route = useRoute()
const shareId = computed(() => route.params.shareId as string)
</script>

<style scoped>
.share {
  padding: 2rem;
}

h1 {
  margin-bottom: 1rem;
}
</style>
