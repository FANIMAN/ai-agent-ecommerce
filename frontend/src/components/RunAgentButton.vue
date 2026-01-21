<template>
    <button
      @click="$emit('run')"
      :disabled="loading"
      class="px-6 py-3 bg-blue-600 hover:bg-blue-700 text-white font-semibold rounded shadow disabled:opacity-50"
    >
      <span v-if="loading">Running...</span>
      <span v-else>Run Agent</span>
    </button>
  </template>
  
  <script>
  export default {
    props: { loading: Boolean },
  };
  </script>
  