<script setup>
import { ref } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { 
  LayoutDashboard, 
  Mic, 
  FileText, 
  Calendar, 
  CheckSquare, 
  HardDrive,
  LogOut,
  ChevronLeft,
  ChevronRight
} from 'lucide-vue-next'
import { useAuthStore } from '../../stores/auth'

const router = useRouter()
const route = useRoute()
const authStore = useAuthStore()

const collapsed = ref(false)

const navigation = [
  { name: 'Dashboard', href: '/', icon: LayoutDashboard },
  { name: 'Audio', href: '/audio', icon: Mic },
  { name: 'Notas', href: '/notes', icon: FileText },
  { name: 'Calendario', href: '/calendar', icon: Calendar },
  { name: 'Tareas', href: '/tasks', icon: CheckSquare },
  { name: 'Drive', href: '/drive', icon: HardDrive },
]

const toggleCollapse = () => {
  collapsed.value = !collapsed.value
}

const handleLogout = () => {
  authStore.logout()
  router.push('/login')
}
</script>

<template>
  <aside 
    class="fixed inset-y-0 left-0 z-50 flex flex-col bg-white border-r border-secondary-200 transition-all duration-300 ease-in-out"
    :class="collapsed ? 'w-20' : 'w-64'"
  >
    <!-- Logo -->
    <div class="flex items-center justify-center h-16 px-4 border-b border-secondary-100">
      <div class="flex items-center space-x-2 overflow-hidden">
        <div class="w-8 h-8 bg-gradient-to-br from-primary-500 to-primary-600 rounded-lg flex items-center justify-center text-white font-bold text-lg shadow-lg shadow-primary-500/30">
          AI
        </div>
        <span v-if="!collapsed" class="font-bold text-xl text-secondary-900 whitespace-nowrap">Asistente</span>
      </div>
    </div>

    <!-- Navigation -->
    <nav class="flex-1 px-3 py-6 space-y-1 overflow-y-auto">
      <router-link
        v-for="item in navigation"
        :key="item.name"
        :to="item.href"
        class="flex items-center px-3 py-2.5 rounded-xl transition-all duration-200 group"
        :class="[
          route.path === item.href 
            ? 'bg-primary-50 text-primary-700 font-medium' 
            : 'text-secondary-600 hover:bg-secondary-50 hover:text-secondary-900'
        ]"
      >
        <component 
          :is="item.icon" 
          class="w-5 h-5 flex-shrink-0 transition-colors duration-200"
          :class="route.path === item.href ? 'text-primary-600' : 'text-secondary-400 group-hover:text-secondary-600'"
        />
        <span 
          v-if="!collapsed" 
          class="ml-3 transition-opacity duration-200"
        >
          {{ item.name }}
        </span>
        
        <!-- Tooltip for collapsed state -->
        <div 
          v-if="collapsed"
          class="absolute left-full ml-2 px-2 py-1 bg-secondary-900 text-white text-xs rounded opacity-0 group-hover:opacity-100 transition-opacity z-50 pointer-events-none whitespace-nowrap"
        >
          {{ item.name }}
        </div>
      </router-link>
    </nav>

    <!-- Footer Actions -->
    <div class="p-3 border-t border-secondary-100 space-y-1">
      <button
        @click="toggleCollapse"
        class="w-full flex items-center justify-center px-3 py-2 rounded-xl text-secondary-500 hover:bg-secondary-50 hover:text-secondary-900 transition-colors"
      >
        <component :is="collapsed ? ChevronRight : ChevronLeft" class="w-5 h-5" />
      </button>
      
      <button
        @click="handleLogout"
        class="w-full flex items-center px-3 py-2.5 rounded-xl text-red-600 hover:bg-red-50 transition-colors group"
        :class="collapsed ? 'justify-center' : ''"
      >
        <LogOut class="w-5 h-5 flex-shrink-0" />
        <span v-if="!collapsed" class="ml-3 font-medium">Cerrar Sesión</span>
      </button>
    </div>
  </aside>
</template>
