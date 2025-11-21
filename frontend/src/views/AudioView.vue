<script setup>
import { ref } from 'vue'
import BaseCard from '../components/ui/BaseCard.vue'
import BaseButton from '../components/ui/BaseButton.vue'
import { Mic, Upload, Play, Square, FileAudio } from 'lucide-vue-next'
import api from '../api/axios'

const isRecording = ref(false)
const recordingTime = ref('00:00')
const mediaRecorder = ref(null)
const audioChunks = ref([])
const transcription = ref('')
const loading = ref(false)
const uploadFile = ref(null)

let timerInterval

const startRecording = async () => {
  try {
    const stream = await navigator.mediaDevices.getUserMedia({ audio: true })
    mediaRecorder.value = new MediaRecorder(stream)
    audioChunks.value = []

    mediaRecorder.value.ondataavailable = (event) => {
      audioChunks.value.push(event.data)
    }

    mediaRecorder.value.onstop = async () => {
      const audioBlob = new Blob(audioChunks.value, { type: 'audio/webm' })
      await uploadAudio(audioBlob, 'grabacion.webm')
    }

    mediaRecorder.value.start()
    isRecording.value = true
    startTimer()
  } catch (error) {
    console.error('Error accessing microphone:', error)
    alert('No se pudo acceder al micrófono.')
  }
}

const stopRecording = () => {
  if (mediaRecorder.value && isRecording.value) {
    mediaRecorder.value.stop()
    isRecording.value = false
    stopTimer()
    mediaRecorder.value.stream.getTracks().forEach(track => track.stop())
  }
}

const startTimer = () => {
  let seconds = 0
  timerInterval = setInterval(() => {
    seconds++
    const mins = Math.floor(seconds / 60).toString().padStart(2, '0')
    const secs = (seconds % 60).toString().padStart(2, '0')
    recordingTime.value = `${mins}:${secs}`
  }, 1000)
}

const stopTimer = () => {
  clearInterval(timerInterval)
  recordingTime.value = '00:00'
}

const handleFileUpload = (event) => {
  const file = event.target.files[0]
  if (file) {
    uploadAudio(file, file.name)
  }
}

const uploadAudio = async (blobOrFile, filename) => {
  loading.value = true
  transcription.value = ''
  
  const formData = new FormData()
  // El backend espera 'file'
  // Si es blob, le damos nombre
  if (blobOrFile instanceof Blob && !blobOrFile.name) {
    formData.append('file', blobOrFile, filename)
  } else {
    formData.append('file', blobOrFile)
  }

  try {
    const response = await api.post('/audio/upload', formData, {
      headers: {
        'Content-Type': 'multipart/form-data'
      }
    })
    transcription.value = response.data.transcripcion
  } catch (error) {
    console.error('Error uploading audio:', error)
    alert('Error al procesar el audio.')
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div class="max-w-4xl mx-auto space-y-8">
    <div>
      <h1 class="text-2xl font-bold text-secondary-900">Audio Inteligente</h1>
      <p class="text-secondary-500">Graba o sube audios para transcribirlos automáticamente.</p>
    </div>

    <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
      <!-- Recording Card -->
      <BaseCard class="p-8 flex flex-col items-center justify-center text-center space-y-6 min-h-[300px]">
        <div class="relative">
          <div v-if="isRecording" class="absolute inset-0 rounded-full bg-red-500 animate-ping opacity-20"></div>
          <div class="w-20 h-20 rounded-full flex items-center justify-center transition-colors duration-300"
            :class="isRecording ? 'bg-red-100 text-red-600' : 'bg-primary-100 text-primary-600'"
          >
            <Mic class="w-10 h-10" />
          </div>
        </div>

        <div>
          <h3 class="text-lg font-bold text-secondary-900 mb-1">
            {{ isRecording ? 'Grabando...' : 'Grabar Audio' }}
          </h3>
          <p class="text-secondary-500 font-mono text-xl" v-if="isRecording">{{ recordingTime }}</p>
          <p class="text-secondary-500 text-sm" v-else>Haz clic para comenzar</p>
        </div>

        <BaseButton 
          v-if="!isRecording" 
          @click="startRecording" 
          variant="primary" 
          size="lg" 
          class="w-40"
          :disabled="loading"
        >
          <Mic class="w-5 h-5 mr-2" /> Grabar
        </BaseButton>
        
        <BaseButton 
          v-else 
          @click="stopRecording" 
          variant="danger" 
          size="lg" 
          class="w-40"
        >
          <Square class="w-5 h-5 mr-2" /> Detener
        </BaseButton>
      </BaseCard>

      <!-- Upload Card -->
      <BaseCard class="p-8 flex flex-col items-center justify-center text-center space-y-6 min-h-[300px] border-2 border-dashed border-secondary-200 hover:border-primary-400 transition-colors relative">
        <input 
          type="file" 
          accept="audio/*" 
          class="absolute inset-0 w-full h-full opacity-0 cursor-pointer z-10"
          @change="handleFileUpload"
          :disabled="loading"
        />
        
        <div class="w-20 h-20 rounded-full bg-secondary-100 text-secondary-500 flex items-center justify-center">
          <Upload class="w-10 h-10" />
        </div>

        <div>
          <h3 class="text-lg font-bold text-secondary-900 mb-1">Subir Archivo</h3>
          <p class="text-secondary-500 text-sm">Arrastra o haz clic para seleccionar</p>
          <p class="text-xs text-secondary-400 mt-2">MP3, WAV, OGG (Max 25MB)</p>
        </div>

        <BaseButton variant="secondary" class="pointer-events-none">
          Seleccionar Archivo
        </BaseButton>
      </BaseCard>
    </div>

    <!-- Transcription Result -->
    <transition name="fade">
      <BaseCard v-if="loading || transcription" class="p-6">
        <div class="flex items-center justify-between mb-4">
          <h3 class="text-lg font-bold text-secondary-900 flex items-center">
            <FileText class="w-5 h-5 mr-2 text-primary-500" />
            Transcripción
          </h3>
          <div v-if="loading" class="flex items-center text-sm text-secondary-500">
            <div class="w-4 h-4 border-2 border-primary-500 border-t-transparent rounded-full animate-spin mr-2"></div>
            Procesando...
          </div>
        </div>
        
        <div class="bg-secondary-50 rounded-xl p-4 text-secondary-700 whitespace-pre-wrap leading-relaxed min-h-[100px]">
          {{ transcription || 'Esperando resultado...' }}
        </div>
      </BaseCard>
    </transition>
  </div>
</template>
