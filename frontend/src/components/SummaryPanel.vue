<template>
    <div class="bg-white p-5 rounded-lg shadow h-full">
      <h2 class="text-xl font-semibold mb-3 text-gray-800">AI Summary</h2>
  
      <div v-if="loading" class="text-gray-500 animate-pulse">
        Generating AI summary...
      </div>
  
      <div v-else-if="error" class="text-red-600 font-medium">
        ⚠️ AI summary failed: {{ error }}
      </div>
  
      <div
        v-else-if="summary"
        class="bg-gray-50 p-4 rounded h-96 overflow-auto"
      >
        <pre class="whitespace-pre-wrap text-gray-800">{{ summary }}</pre>
      </div>
  
      <div v-else class="text-gray-400 text-sm">No summary yet</div>
    </div>
  </template>
  
  <script>
  export default {
    props: {
      summary: String,
      error: String,
      loading: Boolean,
    },
  };
  </script>
  