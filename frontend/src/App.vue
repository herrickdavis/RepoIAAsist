<script setup>
import { computed } from 'vue'
import { useRoute } from 'vue-router'
import TheSidebar from './components/ui/TheSidebar.vue'
import TheNavbar from './components/ui/TheNavbar.vue'

const route = useRoute()
const isAuthLayout = computed(() => route.meta.requiresAuth !== false && route.name !== 'login' && route.name !== 'auth-callback')
</script>

<template>
  <div v-if="isAuthLayout" class="min-h-screen bg-secondary-50 flex">
    <TheSidebar />
    <div class="flex-1 flex flex-col ml-20 lg:ml-64 transition-all duration-300">
      <TheNavbar />
      <main class="flex-1 p-6 overflow-x-hidden">
        <router-view v-slot="{ Component }">
          <transition name="fade" mode="out-in">
            <component :is="Component" />
          </transition>
        </router-view>
      </main>
    </div>
  </div>
  
  <div v-else class="min-h-screen bg-secondary-50">
    <router-view />
  </div>
</template>

<style>
.fade-enter-active,
.fade-leave-active {
  transition: opacity 0.2s ease;
}

.fade-enter-from,
.fade-leave-to {
  opacity: 0;
}
</style>
