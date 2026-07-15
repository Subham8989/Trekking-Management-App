<template>
  <div class="container py-5">
    <h2 class="mb-1 fw-bold">Staff Dashboard</h2>

    <p class="text-muted mb-4">Welcome {{ auth.username }}</p>

    <div class="row mb-5">
      <div class="col-md-4">
        <div class="card shadow-sm border-0 text-center">
          <div class="card-body">
            <h6 class="text-muted">Assigned Treks</h6>

            <h1 class="fw-bold text-primary">
              {{ cards.assigned }}
            </h1>
          </div>
        </div>
      </div>

      <div class="col-md-4">
        <div class="card shadow-sm border-0 text-center">
          <div class="card-body">
            <h6 class="text-muted">Open Treks</h6>

            <h1 class="fw-bold text-success">
              {{ cards.open }}
            </h1>
          </div>
        </div>
      </div>

      <div class="col-md-4">
        <div class="card shadow-sm border-0 text-center">
          <div class="card-body">
            <h6 class="text-muted">Closed Treks</h6>

            <h1 class="fw-bold text-danger">
              {{ cards.closed }}
            </h1>
          </div>
        </div>
      </div>
    </div>

    <!-- Trek Table -->

    <div class="card shadow">
      <div class="card-header bg-primary text-white">
        <h5 class="mb-0">My Assigned Treks</h5>
      </div>

      <div class="card-body p-0">
        <table class="table table-hover align-middle mb-0">
          <thead class="table-light">
            <tr>
              <th>Name</th>
              <th>Difficulty</th>
              <th>Duration</th>
              <th>Slots</th>
              <th>Status</th>
            </tr>
          </thead>

          <tbody>
            <tr v-for="trek in treks" :key="trek.id">
              <td>{{ trek.name }}</td>

              <td>
                <span class="badge" :class="difficultyBadge(trek.difficulty)">
                  {{ trek.difficulty }}
                </span>
              </td>

              <td>{{ trek.duration }} Days</td>

              <td>
                {{ trek.slots }}
              </td>

              <td>
                <span class="badge" :class="statusBadge(trek.status)">
                  {{ trek.status }}
                </span>
              </td>
            </tr>

            <tr v-if="treks.length == 0">
              <td colspan="6" class="text-center py-4">No Treks Assigned</td>
            </tr>
          </tbody>
        </table>
      </div>
    </div>
  </div>
</template>

<script>
import axios from "axios";
import { useAuthStore } from "@/stores/auth";

export default {
  data() {
    return {
      cards: {
        assigned: 0,
        open: 0,
        closed: 0,
      },
      auth: useAuthStore(),
      treks: [],
    };
  },

  methods: {
    async loadDashboard() {
      try {
        const res = await axios.get("http://localhost:5000/staff-dashboard");

        this.cards = res.data.cards;

        this.treks = res.data.treks;
      } catch (error) {
        console.log(error);
      }
    },

    difficultyBadge(difficulty) {
      if (difficulty == "easy") return "bg-success";

      if (difficulty == "moderate") return "bg-warning text-dark";

      return "bg-danger";
    },

    statusBadge(status) {
      if (status == "open") return "bg-success";

      return "bg-secondary";
    },
  },

  mounted() {
    this.loadDashboard();
  },
};
</script>
