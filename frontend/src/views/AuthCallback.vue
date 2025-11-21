<script setup>
import { onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth'

const route = useRoute()
const router = useRouter()
const authStore = useAuthStore()

onMounted(async () => {
  const code = route.query.code
  if (code) {
    const success = await authStore.handleCallback(code)
    if (success) {
      router.push('/')
    } else {
      router.push('/login?error=auth_failed')
    }
  } else {
    router.push('/login')
  }
})
</script>

<template>
  <div class="min-h-screen flex items-center justify-center bg-secondary-50">
    <div class="text-center">
      <div class="w-16 h-16 border-4 border-primary-200 border-t-primary-600 rounded-full animate-spin mx-auto mb-4"></div>
      <h2 class="text-xl font-semibold text-secondary-900">Autenticando...</h2>
      <p class="text-secondary-500">Por favor espera un momento</p>
    </div>
  </div>
</template>
