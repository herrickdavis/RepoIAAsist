<script setup>
import { ref, onMounted } from 'vue'
import BaseCard from '../components/ui/BaseCard.vue'
import BaseButton from '../components/ui/BaseButton.vue'
import BaseInput from '../components/ui/BaseInput.vue'
import { CheckSquare, Plus, Trash2, Calendar as CalendarIcon } from 'lucide-vue-next'
import api from '../api/axios'
import { useAuthStore } from '../stores/auth'

const authStore = useAuthStore()
const tasks = ref([])
const loading = ref(false)
const newTask = ref({ title: '', notes: '', due: '' })

const fetchTasks = async () => {
  if (!authStore.token) return

  try {
    // Fetch tasks from Google Tasks API
    const response = await fetch('https://tasks.googleapis.com/tasks/v1/lists/@default/tasks?showCompleted=false', {
      headers: {
        'Authorization': `Bearer ${authStore.token}`
      }
    })
    
    if (response.ok) {
      const data = await response.json()
      tasks.value = data.items || []
    }
  } catch (error) {
    console.error('Error fetching tasks:', error)
  }
}

const createTask = async () => {
  if (!newTask.value.title) return
  
  loading.value = true
  try {
    const payload = {
      title: newTask.value.title,
      notes: newTask.value.notes,
      due: newTask.value.due ? new Date(newTask.value.due).toISOString() : null
    }

    await api.post('/tasks/create', payload)
    
    newTask.value = { title: '', notes: '', due: '' }
    fetchTasks()
  } catch (error) {
    console.error('Error creating task:', error)
    alert('Error al crear la tarea')
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  fetchTasks()
})
</script>

<template>
  <div class="max-w-4xl mx-auto space-y-8">
    <div>
      <h1 class="text-2xl font-bold text-secondary-900">Mis Tareas</h1>
      <p class="text-secondary-500">Organiza tus pendientes y objetivos.</p>
    </div>

    <div class="grid grid-cols-1 md:grid-cols-3 gap-6">
      <!-- Create Task Form -->
      <BaseCard class="p-6 md:col-span-1 h-fit sticky top-24">
        <h3 class="text-lg font-bold text-secondary-900 mb-4 flex items-center">
          <Plus class="w-5 h-5 mr-2 text-primary-500" /> Nueva Tarea
        </h3>
        <div class="space-y-4">
          <BaseInput v-model="newTask.title" placeholder="Título de la tarea" />
          <textarea 
            v-model="newTask.notes" 
            rows="3"
            class="block w-full rounded-xl border-secondary-200 bg-white/50 px-4 py-2 text-secondary-900 focus:border-primary-500 focus:ring-primary-500 sm:text-sm placeholder-secondary-400"
            placeholder="Notas adicionales..."
          ></textarea>
          <div class="relative">
            <input 
              v-model="newTask.due" 
              type="datetime-local" 
              class="block w-full rounded-xl border-secondary-200 bg-white/50 px-4 py-2 text-secondary-900 focus:border-primary-500 focus:ring-primary-500 sm:text-sm"
            />
          </div>
          <BaseButton @click="createTask" :loading="loading" block variant="primary">
            Añadir Tarea
          </BaseButton>
        </div>
      </BaseCard>

      <!-- Task List -->
      <div class="md:col-span-2 space-y-4">
        <div v-if="tasks.length === 0" class="text-center py-10 text-secondary-500 bg-white/50 rounded-2xl border border-dashed border-secondary-200">
          <CheckSquare class="w-12 h-12 mx-auto mb-3 text-secondary-300" />
          <p>No tienes tareas pendientes.</p>
        </div>

        <BaseCard v-for="task in tasks" :key="task.id" class="p-4 group hover:shadow-md transition-all duration-200">
          <div class="flex items-start justify-between">
            <div class="flex items-start space-x-3">
              <div class="mt-1">
                <input type="checkbox" class="rounded border-secondary-300 text-primary-600 focus:ring-primary-500 w-5 h-5 cursor-pointer" />
              </div>
              <div>
                <h4 class="text-base font-medium text-secondary-900 group-hover:text-primary-600 transition-colors">{{ task.title }}</h4>
                <p class="text-sm text-secondary-500 mt-1 whitespace-pre-wrap">{{ task.notes }}</p>
                <div v-if="task.due" class="flex items-center mt-2 text-xs text-secondary-400">
                  <CalendarIcon class="w-3 h-3 mr-1" />
                  {{ new Date(task.due).toLocaleString() }}
                </div>
              </div>
            </div>
            <button class="text-secondary-300 hover:text-red-500 transition-colors opacity-0 group-hover:opacity-100">
              <Trash2 class="w-4 h-4" />
            </button>
          </div>
        </BaseCard>
      </div>
    </div>
  </div>
</template>
