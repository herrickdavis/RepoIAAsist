<script setup>
import { onMounted } from 'vue'
import { useRoute, useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth'

const route = useRoute()
const router = useRouter()
const authStore = useAuthStore()

onMounted(() => {
  // El backend nos redirige aquí con ?token=... (JSON encoded)
  const encodedToken = route.query.token
  
  if (encodedToken) {
    try {
      // Decodificar el JSON
      console.log('AuthSuccess: Raw token from URL', encodedToken);
      const tokenJsonString = decodeURIComponent(encodedToken)
      const tokenData = JSON.parse(tokenJsonString)
      console.log('AuthSuccess: Parsed token data', tokenData);
      
      // Guardar en el store
      // Asumimos que tokenData tiene { access_token, ... }
      if (tokenData.access_token) {
        authStore.setToken(tokenData.access_token)
        // Opcional: guardar refresh token si viene
        console.log('AuthSuccess: Token set, redirecting to home');
        router.push('/')
      } else {
        console.error('Token data missing access_token', tokenData)
        router.push('/login?error=invalid_token')
      }
    } catch (e) {
      console.error('Error parsing token:', e)
      router.push('/login?error=parse_error')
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
      <h2 class="text-xl font-semibold text-secondary-900">Iniciando sesión...</h2>
    </div>
  </div>
</template>
