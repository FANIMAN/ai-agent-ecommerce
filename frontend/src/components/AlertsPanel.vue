<template>
    <div class="bg-white p-4 rounded shadow">
      <h2 class="text-xl font-semibold mb-2">Alerts</h2>
      <ul class="list-disc list-inside text-gray-700">
        <li v-for="alert in alerts" :key="alert">{{ alert }}</li>
        <li v-if="alerts.length === 0" class="text-gray-400">No alerts</li>

        <div class="bg-gray-50 p-4 rounded h-96 overflow-auto">
        <pre class="whitespace-pre-wrap text-gray-800">{{ summary }}</pre>
        </div>

      </ul>
    </div>
  </template>
  
  <script>
  export default {
    props: { alerts: Array },
  };
  </script>
  