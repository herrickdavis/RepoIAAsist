<script setup>
import { useAuthStore } from '../../stores/auth'
import { Bell, Search } from 'lucide-vue-next'

const authStore = useAuthStore()
</script>

<template>
  <header class="h-16 bg-white/80 backdrop-blur-md border-b border-secondary-200 sticky top-0 z-40 px-6 flex items-center justify-between">
    <!-- Search (Placeholder) -->
    <div class="flex-1 max-w-lg">
      <div class="relative group">
        <div class="absolute inset-y-0 left-0 pl-3 flex items-center pointer-events-none">
          <Search class="h-5 w-5 text-secondary-400 group-focus-within:text-primary-500 transition-colors" />
        </div>
        <input
          type="text"
          class="block w-full pl-10 pr-3 py-2 border border-transparent rounded-xl leading-5 bg-secondary-50 text-secondary-900 placeholder-secondary-400 focus:outline-none focus:bg-white focus:ring-2 focus:ring-primary-500 focus:border-transparent sm:text-sm transition-all duration-200"
          placeholder="Buscar..."
        />
      </div>
    </div>

    <!-- Right Actions -->
    <div class="flex items-center space-x-4 ml-4">
      <button class="p-2 text-secondary-400 hover:text-secondary-600 rounded-full hover:bg-secondary-100 transition-colors relative">
        <Bell class="h-5 w-5" />
        <span class="absolute top-1.5 right-1.5 block h-2 w-2 rounded-full bg-red-500 ring-2 ring-white"></span>
      </button>
      
      <div class="h-8 w-px bg-secondary-200 mx-2"></div>

      <div class="flex items-center space-x-3">
        <div class="text-right hidden sm:block">
          <p class="text-sm font-medium text-secondary-900">Usuario</p>
          <p class="text-xs text-secondary-500">Pro Plan</p>
        </div>
        <div class="h-10 w-10 rounded-full bg-gradient-to-br from-primary-100 to-primary-200 flex items-center justify-center text-primary-700 font-bold border-2 border-white shadow-sm">
          U
        </div>
      </div>
    </div>
  </header>
</template>
