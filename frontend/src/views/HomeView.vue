<script setup>
import { ref } from 'vue'
import BaseCard from '../components/ui/BaseCard.vue'
import BaseButton from '../components/ui/BaseButton.vue'
import { Mic, FileText, CheckSquare, ArrowRight, Clock } from 'lucide-vue-next'

const recentActivity = ref([
  { id: 1, type: 'audio', title: 'Reunión de equipo', date: 'Hace 2 horas', icon: Mic, color: 'text-blue-500 bg-blue-50' },
  { id: 2, type: 'note', title: 'Ideas para el proyecto', date: 'Hace 5 horas', icon: FileText, color: 'text-purple-500 bg-purple-50' },
  { id: 3, type: 'task', title: 'Revisar presupuesto', date: 'Ayer', icon: CheckSquare, color: 'text-green-500 bg-green-50' },
])

const stats = [
  { label: 'Notas Procesadas', value: '12', change: '+2' },
  { label: 'Tareas Pendientes', value: '5', change: '-1' },
  { label: 'Eventos Hoy', value: '3', change: '0' },
]
</script>

<template>
  <div class="space-y-8">
    <!-- Header -->
    <div>
      <h1 class="text-2xl font-bold text-secondary-900">Hola, Usuario 👋</h1>
      <p class="text-secondary-500">Aquí tienes un resumen de tu día.</p>
    </div>

    <!-- Stats Grid -->
    <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
      <BaseCard v-for="stat in stats" :key="stat.label" class="p-6">
        <p class="text-sm font-medium text-secondary-500">{{ stat.label }}</p>
        <div class="mt-2 flex items-baseline">
          <span class="text-3xl font-bold text-secondary-900">{{ stat.value }}</span>
          <span class="ml-2 text-sm font-medium text-green-600" v-if="stat.change.startsWith('+')">{{ stat.change }}</span>
          <span class="ml-2 text-sm font-medium text-red-600" v-else-if="stat.change.startsWith('-')">{{ stat.change }}</span>
          <span class="ml-2 text-sm font-medium text-secondary-400" v-else>Igual</span>
        </div>
      </BaseCard>
    </div>

    <!-- Quick Actions -->
    <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
      <BaseCard class="p-6 relative overflow-hidden group cursor-pointer hover:shadow-2xl transition-all duration-300">
        <div class="absolute top-0 right-0 p-4 opacity-10 group-hover:opacity-20 transition-opacity">
          <Mic class="w-24 h-24 text-primary-500" />
        </div>
        <div class="relative z-10">
          <div class="w-12 h-12 rounded-xl bg-primary-100 text-primary-600 flex items-center justify-center mb-4">
            <Mic class="w-6 h-6" />
          </div>
          <h3 class="text-lg font-bold text-secondary-900 mb-1">Grabar Audio</h3>
          <p class="text-secondary-500 text-sm mb-4">Transcribe y procesa tus reuniones o ideas de voz.</p>
          <router-link to="/audio">
            <BaseButton variant="primary" size="sm">Comenzar <ArrowRight class="w-4 h-4 ml-2" /></BaseButton>
          </router-link>
        </div>
      </BaseCard>

      <BaseCard class="p-6 relative overflow-hidden group cursor-pointer hover:shadow-2xl transition-all duration-300">
        <div class="absolute top-0 right-0 p-4 opacity-10 group-hover:opacity-20 transition-opacity">
          <FileText class="w-24 h-24 text-purple-500" />
        </div>
        <div class="relative z-10">
          <div class="w-12 h-12 rounded-xl bg-purple-100 text-purple-600 flex items-center justify-center mb-4">
            <FileText class="w-6 h-6" />
          </div>
          <h3 class="text-lg font-bold text-secondary-900 mb-1">Nueva Nota</h3>
          <p class="text-secondary-500 text-sm mb-4">Escribe y deja que la IA organice tus tareas y eventos.</p>
          <router-link to="/notes">
            <BaseButton variant="secondary" size="sm">Crear Nota <ArrowRight class="w-4 h-4 ml-2" /></BaseButton>
          </router-link>
        </div>
      </BaseCard>
    </div>

    <!-- Recent Activity -->
    <div>
      <h2 class="text-lg font-bold text-secondary-900 mb-4">Actividad Reciente</h2>
      <BaseCard class="divide-y divide-secondary-100">
        <div v-for="item in recentActivity" :key="item.id" class="p-4 flex items-center hover:bg-secondary-50 transition-colors cursor-pointer">
          <div :class="['w-10 h-10 rounded-lg flex items-center justify-center mr-4', item.color]">
            <component :is="item.icon" class="w-5 h-5" />
          </div>
          <div class="flex-1">
            <h4 class="text-sm font-medium text-secondary-900">{{ item.title }}</h4>
            <p class="text-xs text-secondary-500">{{ item.type === 'audio' ? 'Transcripción completada' : 'Procesado con éxito' }}</p>
          </div>
          <div class="flex items-center text-xs text-secondary-400">
            <Clock class="w-3 h-3 mr-1" />
            {{ item.date }}
          </div>
        </div>
      </BaseCard>
    </div>
  </div>
</template>
