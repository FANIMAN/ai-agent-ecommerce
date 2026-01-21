<template>
    <div class="bg-white p-4 rounded shadow">
      <h2 class="text-xl font-semibold mb-2">AI Summary</h2>
      <div v-if="loading" class="text-gray-500 animate-pulse">
        Generating AI summary...
        </div>
      <div v-if="error" class="text-red-600 font-medium">
        ⚠️ AI summary failed: {{ error }}
      </div>
      <pre v-else-if="summary" class="whitespace-pre-wrap text-gray-700">{{ summary }}</pre>
      <div v-else class="text-gray-400">No summary yet</div>
    </div>
  </template>
  
  <script>
  export default {
    props: {
      summary: String,
      error: String,
    },
  };
  </script>
  