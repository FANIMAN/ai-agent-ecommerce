<template>
    <button
      @click="$emit('run')"
      :disabled="loading"
      class="inline-flex items-center gap-2 px-6 py-3
             bg-blue-600 hover:bg-blue-700 text-white
             font-semibold rounded-lg shadow
             disabled:opacity-50 disabled:cursor-not-allowed"
    >
      <svg
        v-if="loading"
        class="animate-spin h-4 w-4 text-white"
        xmlns="http://www.w3.org/2000/svg"
        fill="none"
        viewBox="0 0 24 24"
      >
        <circle
          class="opacity-25"
          cx="12"
          cy="12"
          r="10"
          stroke="currentColor"
          stroke-width="4"
        />
        <path
          class="opacity-75"
          fill="currentColor"
          d="M4 12a8 8 0 018-8v4a4 4 0 00-4 4H4z"
        />
      </svg>
  
      <span>{{ loading ? "Running agent..." : "Run Agent" }}</span>
    </button>
  </template>
  
  <script>
  export default {
    props: {
      loading: Boolean,
    },
  };
  </script>
  