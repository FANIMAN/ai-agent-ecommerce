<template>
    <div class="bg-white p-5 rounded-lg shadow">
      <h2 class="text-xl font-semibold mb-3 text-gray-800">Alerts</h2>
  
      <ul v-if="alerts.length" class="space-y-2">
        <li
          v-for="alert in alerts"
          :key="alert"
          :class="alertClass(alert)"
          class="p-2 rounded text-sm font-medium"
        >
          {{ alert }}
        </li>
      </ul>
  
      <p v-else class="text-gray-400 text-sm">No alerts 🎉</p>
    </div>
  </template>
  
  <script>
  export default {
    props: {
      alerts: {
        type: Array,
        default: () => [],
      },
    },
    methods: {
      alertClass(alert) {
        if (alert.includes("Delayed")) return "bg-red-50 text-red-700";
        if (alert.includes("Low stock")) return "bg-orange-50 text-orange-700";
        return "bg-gray-50 text-gray-700";
      },
    },
  };
  </script>
  