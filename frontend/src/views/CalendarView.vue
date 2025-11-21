<script setup>
import { ref, onMounted } from 'vue'
import FullCalendar from '@fullcalendar/vue3'
import dayGridPlugin from '@fullcalendar/daygrid'
import timeGridPlugin from '@fullcalendar/timegrid'
import interactionPlugin from '@fullcalendar/interaction'
import BaseCard from '../components/ui/BaseCard.vue'
import BaseButton from '../components/ui/BaseButton.vue'
import BaseInput from '../components/ui/BaseInput.vue'
import { Plus, Calendar as CalendarIcon, X } from 'lucide-vue-next'
import api from '../api/axios'
import { useAuthStore } from '../stores/auth'

const authStore = useAuthStore()
const showCreateModal = ref(false)
const loading = ref(false)
const events = ref([])

const newEvent = ref({
  summary: '',
  description: '',
  start: '',
  end: ''
})

const calendarOptions = ref({
  plugins: [dayGridPlugin, timeGridPlugin, interactionPlugin],
  initialView: 'dayGridMonth',
  headerToolbar: {
    left: 'prev,next today',
    center: 'title',
    right: 'dayGridMonth,timeGridWeek,timeGridDay'
  },
  events: events.value,
  eventClick: (info) => {
    alert('Evento: ' + info.event.title)
  },
  height: 'auto'
})

const fetchEvents = async () => {
  // Fetch events directly from Google Calendar API using the access token
  if (!authStore.token) return

  try {
    const response = await fetch('https://www.googleapis.com/calendar/v3/calendars/primary/events?timeMin=' + new Date().toISOString(), {
      headers: {
        'Authorization': `Bearer ${authStore.token}`
      }
    })
    
    if (response.ok) {
      const data = await response.json()
      events.value = data.items.map(item => ({
        title: item.summary,
        start: item.start.dateTime || item.start.date,
        end: item.end.dateTime || item.end.date,
        url: item.htmlLink,
        backgroundColor: '#0ea5e9',
        borderColor: '#0ea5e9'
      }))
      calendarOptions.value.events = events.value
    } else {
      console.error('Error fetching calendar events:', response.statusText)
    }
  } catch (error) {
    console.error('Error fetching calendar events:', error)
  }
}

const createEvent = async () => {
  loading.value = true
  try {
    // Formatear fechas a ISO string con timezone si es necesario, o dejar que el input datetime-local lo maneje
    // El input datetime-local devuelve "YYYY-MM-DDTHH:mm".
    // El backend espera ISO con offset o Z.
    
    const payload = {
      summary: newEvent.value.summary,
      description: newEvent.value.description,
      start: new Date(newEvent.value.start).toISOString(),
      end: new Date(newEvent.value.end).toISOString()
    }

    await api.post('/calendar/create', payload)
    
    showCreateModal.value = false
    newEvent.value = { summary: '', description: '', start: '', end: '' }
    fetchEvents() // Recargar eventos
    alert('Evento creado con éxito')
  } catch (error) {
    console.error('Error creating event:', error)
    alert('Error al crear el evento')
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  fetchEvents()
})
</script>

<template>
  <div class="h-full flex flex-col space-y-6">
    <div class="flex items-center justify-between">
      <div>
        <h1 class="text-2xl font-bold text-secondary-900">Calendario</h1>
        <p class="text-secondary-500">Gestiona tu agenda y eventos.</p>
      </div>
      <BaseButton @click="showCreateModal = true" variant="primary">
        <Plus class="w-5 h-5 mr-2" /> Nuevo Evento
      </BaseButton>
    </div>

    <BaseCard class="p-6 flex-1 bg-white">
      <FullCalendar :options="calendarOptions" class="h-full" />
    </BaseCard>

    <!-- Create Event Modal -->
    <div v-if="showCreateModal" class="fixed inset-0 z-50 flex items-center justify-center bg-black/50 backdrop-blur-sm p-4">
      <BaseCard class="w-full max-w-md p-6 space-y-4 bg-white relative">
        <button @click="showCreateModal = false" class="absolute top-4 right-4 text-secondary-400 hover:text-secondary-600">
          <X class="w-5 h-5" />
        </button>
        
        <h3 class="text-lg font-bold text-secondary-900">Nuevo Evento</h3>
        
        <div class="space-y-4">
          <BaseInput v-model="newEvent.summary" label="Título" placeholder="Reunión con..." />
          
          <div class="grid grid-cols-2 gap-4">
            <div class="space-y-1">
              <label class="block text-sm font-medium text-secondary-700">Inicio</label>
              <input 
                v-model="newEvent.start" 
                type="datetime-local" 
                class="block w-full rounded-xl border-secondary-200 bg-white/50 px-4 py-2 text-secondary-900 focus:border-primary-500 focus:ring-primary-500 sm:text-sm"
              />
            </div>
            <div class="space-y-1">
              <label class="block text-sm font-medium text-secondary-700">Fin</label>
              <input 
                v-model="newEvent.end" 
                type="datetime-local" 
                class="block w-full rounded-xl border-secondary-200 bg-white/50 px-4 py-2 text-secondary-900 focus:border-primary-500 focus:ring-primary-500 sm:text-sm"
              />
            </div>
          </div>
          
          <div class="space-y-1">
            <label class="block text-sm font-medium text-secondary-700">Descripción</label>
            <textarea 
              v-model="newEvent.description" 
              rows="3"
              class="block w-full rounded-xl border-secondary-200 bg-white/50 px-4 py-2 text-secondary-900 focus:border-primary-500 focus:ring-primary-500 sm:text-sm"
              placeholder="Detalles del evento..."
            ></textarea>
          </div>
        </div>

        <div class="flex justify-end space-x-3 pt-4">
          <BaseButton @click="showCreateModal = false" variant="ghost">Cancelar</BaseButton>
          <BaseButton @click="createEvent" :loading="loading" variant="primary">Guardar</BaseButton>
        </div>
      </BaseCard>
    </div>
  </div>
</template>

<style>
/* FullCalendar Customization */
.fc {
  font-family: 'Inter', sans-serif;
}
.fc-toolbar-title {
  font-size: 1.25rem !important;
  font-weight: 700;
  color: #0f172a;
}
.fc-button-primary {
  background-color: #0ea5e9 !important;
  border-color: #0ea5e9 !important;
}
.fc-button-primary:hover {
  background-color: #0284c7 !important;
  border-color: #0284c7 !important;
}
.fc-daygrid-day.fc-day-today {
  background-color: #f0f9ff !important;
}
</style>
