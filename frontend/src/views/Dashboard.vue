<template>
    <div class="min-h-screen bg-gray-100">
      <div class="max-w-6xl mx-auto p-6">
        <header class="mb-8">
          <h1 class="text-3xl font-bold text-gray-800">
            AI Operations Dashboard
          </h1>
          <p class="text-gray-600 mt-1">
            Monitor orders, inventory, and AI-generated operational insights
          </p>
          <p class="text-sm text-gray-500 mt-2">
            Last run: {{ lastRun || "Not run yet" }}
          </p>
        </header>
  
        <div class="mb-6">
          <RunAgentButton @run="handleRunAgent" :loading="loading" />
        </div>
  
        <div class="grid grid-cols-1 md:grid-cols-2 gap-6">
          <AlertsPanel :alerts="alerts" />
          <SummaryPanel
            :summary="summary"
            :error="summaryError"
            :loading="loading"
          />
        </div>
      </div>
    </div>
  </template>
  
  <script>
  import RunAgentButton from "../components/RunAgentButton.vue";
  import AlertsPanel from "../components/AlertsPanel.vue";
  import SummaryPanel from "../components/SummaryPanel.vue";
  import { runAgent } from "../api.js";
  
  export default {
    components: { RunAgentButton, AlertsPanel, SummaryPanel },
    data() {
      return {
        alerts: [],
        summary: "",
        summaryError: null,
        loading: false,
        lastRun: null,
      };
    },
    methods: {
      async handleRunAgent() {
        this.loading = true;
        this.summaryError = null;
  
        try {
          const result = await runAgent();
          this.alerts = result.alerts || [];
          this.summary = result.summary || "";
        } catch (err) {
          console.error("Agent error:", err);
          this.summaryError =
            err.response?.data?.error?.message ||
            err.message ||
            "Unknown error";
        } finally {
          this.lastRun = new Date().toLocaleString();
          this.loading = false;
        }
      },
    },
  };
  </script>
  