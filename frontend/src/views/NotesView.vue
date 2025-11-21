<script setup>
import { ref } from 'vue'
import BaseCard from '../components/ui/BaseCard.vue'
import BaseButton from '../components/ui/BaseButton.vue'
import { FileText, Sparkles, CheckCircle, Calendar, User } from 'lucide-vue-next'
import api from '../api/axios'

const noteText = ref('')
const loading = ref(false)
const result = ref(null)

const processNote = async () => {
  if (!noteText.value.trim()) return

  loading.value = true
  result.value = null

  try {
    const response = await api.post('/notes/process', { texto: noteText.value })
    // El backend devuelve { result: "string markdown/json" }
    // Necesitamos parsear ese string si viene en JSON o mostrarlo bonito.
    // Asumamos que el backend devuelve texto formateado o JSON stringificado.
    // Para este ejemplo, mostraremos el texto tal cual, pero idealmente el backend debería devolver JSON estructurado.
    // Si el backend devuelve texto plano de Gemini, lo mostramos.
    
    result.value = response.data.result
  } catch (error) {
    console.error('Error processing note:', error)
    alert('Error al procesar la nota.')
  } finally {
    loading.value = false
  }
}
</script>

<template>
  <div class="max-w-5xl mx-auto h-[calc(100vh-8rem)] flex flex-col md:flex-row gap-6">
    <!-- Input Section -->
    <div class="flex-1 flex flex-col">
      <div class="mb-4">
        <h1 class="text-2xl font-bold text-secondary-900">Notas Inteligentes</h1>
        <p class="text-secondary-500">Escribe tus notas y deja que la IA las organice.</p>
      </div>
      
      <BaseCard class="flex-1 flex flex-col p-4 overflow-hidden">
        <textarea
          v-model="noteText"
          class="flex-1 w-full resize-none border-none focus:ring-0 bg-transparent text-secondary-900 placeholder-secondary-400 text-lg leading-relaxed p-2"
          placeholder="Escribe aquí tus notas de la reunión, ideas o tareas pendientes..."
        ></textarea>
        
        <div class="flex justify-end pt-4 border-t border-secondary-100">
          <BaseButton 
            @click="processNote" 
            :loading="loading" 
            :disabled="!noteText.trim()"
            variant="primary"
          >
            <Sparkles class="w-4 h-4 mr-2" /> Procesar con IA
          </BaseButton>
        </div>
      </BaseCard>
    </div>

    <!-- Result Section -->
    <div class="flex-1 flex flex-col" v-if="result || loading">
      <div class="mb-4">
        <h2 class="text-xl font-bold text-secondary-900">Resultado</h2>
        <p class="text-secondary-500">Análisis generado por Gemini</p>
      </div>

      <BaseCard class="flex-1 p-6 overflow-y-auto bg-secondary-50/50">
        <div v-if="loading" class="h-full flex flex-col items-center justify-center text-secondary-500 space-y-4">
          <Sparkles class="w-12 h-12 text-primary-400 animate-pulse" />
          <p>Analizando contenido...</p>
        </div>
        
        <div v-else class="prose prose-sm prose-blue max-w-none">
          <!-- Renderizamos el markdown/texto tal cual por ahora -->
          <div class="whitespace-pre-wrap">{{ result }}</div>
        </div>
      </BaseCard>
    </div>
  </div>
</template>
