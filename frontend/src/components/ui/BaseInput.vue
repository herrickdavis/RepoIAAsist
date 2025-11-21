<script setup>
defineProps({
  modelValue: [String, Number],
  label: String,
  type: {
    type: String,
    default: 'text'
  },
  placeholder: String,
  error: String
})

defineEmits(['update:modelValue'])
</script>

<template>
  <div class="space-y-1">
    <label v-if="label" class="block text-sm font-medium text-secondary-700">
      {{ label }}
    </label>
    <input
      :type="type"
      :value="modelValue"
      @input="$emit('update:modelValue', $event.target.value)"
      :placeholder="placeholder"
      :class="[
        'block w-full rounded-xl border-secondary-200 bg-white/50 px-4 py-2 text-secondary-900 placeholder-secondary-400 focus:border-primary-500 focus:ring-primary-500 sm:text-sm transition-all duration-200',
        error && 'border-red-300 focus:border-red-500 focus:ring-red-500'
      ]"
    />
    <p v-if="error" class="text-sm text-red-600">{{ error }}</p>
  </div>
</template>
