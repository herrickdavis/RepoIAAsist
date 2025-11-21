<script setup>
import { ref, onMounted } from 'vue'
import BaseCard from '../components/ui/BaseCard.vue'
import BaseButton from '../components/ui/BaseButton.vue'
import { HardDrive, Upload, File, ExternalLink } from 'lucide-vue-next'
import api from '../api/axios'
import { useAuthStore } from '../stores/auth'

const authStore = useAuthStore()
const files = ref([])
const loading = ref(false)
const isDragging = ref(false)

const fetchFiles = async () => {
  if (!authStore.token) return

  try {
    // Fetch files from Google Drive API
    // Query: not trashed and not folder
    const response = await fetch('https://www.googleapis.com/drive/v3/files?q=trashed=false&fields=files(id,name,webViewLink,mimeType,iconLink)&pageSize=20', {
      headers: {
        'Authorization': `Bearer ${authStore.token}`
      }
    })
    
    if (response.ok) {
      const data = await response.json()
      files.value = data.files || []
    }
  } catch (error) {
    console.error('Error fetching files:', error)
  }
}

const handleDrop = async (e) => {
  isDragging.value = false
  const droppedFiles = e.dataTransfer.files
  if (droppedFiles.length > 0) {
    await uploadFile(droppedFiles[0])
  }
}

const handleFileSelect = async (e) => {
  const selectedFile = e.target.files[0]
  if (selectedFile) {
    await uploadFile(selectedFile)
  }
}

const uploadFile = async (file) => {
  loading.value = true
  const formData = new FormData()
  formData.append('file', file)

  try {
    await api.post('/drive/upload', formData, {
      headers: { 'Content-Type': 'multipart/form-data' }
    })
    fetchFiles() // Refresh list
    alert('Archivo subido con éxito')
  } catch (error) {
    console.error('Error uploading file:', error)
    alert('Error al subir el archivo')
  } finally {
    loading.value = false
  }
}

onMounted(() => {
  fetchFiles()
})
</script>

<template>
  <div class="max-w-5xl mx-auto space-y-8">
    <div>
      <h1 class="text-2xl font-bold text-secondary-900">Google Drive</h1>
      <p class="text-secondary-500">Sube y gestiona tus archivos en la nube.</p>
    </div>

    <!-- Upload Area -->
    <BaseCard 
      class="p-10 border-2 border-dashed transition-all duration-300 text-center relative"
      :class="isDragging ? 'border-primary-500 bg-primary-50' : 'border-secondary-200 hover:border-primary-400'"
      @dragover.prevent="isDragging = true"
      @dragleave.prevent="isDragging = false"
      @drop.prevent="handleDrop"
    >
      <input 
        type="file" 
        class="absolute inset-0 w-full h-full opacity-0 cursor-pointer z-10"
        @change="handleFileSelect"
        :disabled="loading"
      />
      
      <div class="w-20 h-20 mx-auto rounded-full bg-blue-50 text-blue-500 flex items-center justify-center mb-4">
        <Upload class="w-10 h-10" />
      </div>
      
      <h3 class="text-lg font-bold text-secondary-900 mb-1">
        {{ loading ? 'Subiendo...' : 'Sube tus archivos' }}
      </h3>
      <p class="text-secondary-500 text-sm mb-4">Arrastra y suelta o haz clic para explorar</p>
      
      <div v-if="loading" class="w-full max-w-xs mx-auto h-2 bg-secondary-100 rounded-full overflow-hidden">
        <div class="h-full bg-primary-500 animate-progress"></div>
      </div>
    </BaseCard>

    <!-- File List -->
    <div>
      <h2 class="text-lg font-bold text-secondary-900 mb-4">Archivos Recientes</h2>
      <div class="grid grid-cols-1 sm:grid-cols-2 lg:grid-cols-3 gap-4">
        <BaseCard v-for="file in files" :key="file.id" class="p-4 group hover:shadow-lg transition-all duration-200">
          <div class="flex items-start space-x-3">
            <div class="w-10 h-10 rounded-lg bg-secondary-100 flex items-center justify-center flex-shrink-0">
              <img v-if="file.iconLink" :src="file.iconLink" class="w-6 h-6" alt="icon" />
              <File v-else class="w-6 h-6 text-secondary-500" />
            </div>
            <div class="flex-1 min-w-0">
              <h4 class="text-sm font-medium text-secondary-900 truncate" :title="file.name">{{ file.name }}</h4>
              <a 
                :href="file.webViewLink" 
                target="_blank" 
                class="text-xs text-primary-600 hover:text-primary-700 flex items-center mt-1"
              >
                Ver en Drive <ExternalLink class="w-3 h-3 ml-1" />
              </a>
            </div>
          </div>
        </BaseCard>
      </div>
    </div>
  </div>
</template>

<style>
@keyframes progress {
  0% { width: 0%; }
  50% { width: 70%; }
  100% { width: 100%; }
}
.animate-progress {
  animation: progress 2s infinite ease-in-out;
}
</style>
