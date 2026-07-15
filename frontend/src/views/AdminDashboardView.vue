<script>
import axios from "axios";

import jsPDF from "jspdf";
import html2canvas from "html2canvas";

import {
  Chart,
  DoughnutController,
  PieController,
  BarController,
  ArcElement,
  CategoryScale,
  LinearScale,
  BarElement,
  Tooltip,
  Legend,
} from "chart.js";

Chart.register(
  DoughnutController,
  PieController,
  BarController,
  ArcElement,
  CategoryScale,
  LinearScale,
  BarElement,
  Tooltip,
  Legend,
);

export default {
  data() {
    return {
      dashboard: null,

      loading: true,
    };
  },

  methods: {
    async exportPDF() {
      const dashboard = this.$refs.dashboard;
      const canvas = await html2canvas(dashboard);
      const image = canvas.toDataURL("image/png");
      const pdf = new jsPDF("p", "mm", "a4");
      const pdfWidth = 210;
      const pdfHeight = (canvas.height * pdfWidth) / canvas.width;
      pdf.addImage(image, "PNG", 0, 0, pdfWidth, pdfHeight);
      pdf.save("dashboard-report.pdf");
    },
    chartColors() {
      return [
        "#198754",
        "#0d6efd",
        "#ffc107",
        "#dc3545",
        "#6f42c1",
        "#20c997",
        "#fd7e14",
      ];
    },

    commonOptions() {
      return {
        responsive: true,
        maintainAspectRatio: false,

        animation: {
          duration: 1200,
          easing: "easeOutQuart",
        },

        plugins: {
          legend: {
            position: "bottom",

            labels: {
              usePointStyle: true,
              pointStyle: "circle",
              padding: 20,
              font: {
                size: 13,
                weight: "bold",
              },
            },
          },

          tooltip: {
            backgroundColor: "#212529",
            titleColor: "#fff",
            bodyColor: "#fff",
            cornerRadius: 10,
            padding: 12,
          },
        },
      };
    },
    async loadDashboard() {
      try {
        const res = await axios.get("http://localhost:5000/admin-dashboard");

        this.dashboard = res.data;
      } catch (err) {
        console.error(err);
      } finally {
        this.loading = false;
      }
    },
    renderCharts() {
      this.renderDifficultyChart();
      this.renderBookingChart();
      this.renderMonthlyChart();
      this.renderStatusChart();
      this.renderStaffChart();
      this.renderPopularChart();
    },
    renderDifficultyChart() {
      new Chart(document.getElementById("difficultyChart"), {
        type: "doughnut",

        data: {
          labels: ["Easy", "Moderate", "Hard"],

          datasets: [
            {
              data: [
                this.dashboard.difficulty.easy,
                this.dashboard.difficulty.moderate,
                this.dashboard.difficulty.hard,
              ],

              backgroundColor: ["#198754", "#ffc107", "#dc3545"],

              borderWidth: 2,
              borderColor: "#fff",

              hoverOffset: 15,
            },
          ],

          options: this.commonOptions(),
        },
      });
    },
    renderBookingChart() {
      new Chart(
        document.getElementById("bookingChart"),

        {
          type: "pie",

          data: {
            labels: ["Booked", "Completed", "Cancelled"],

            datasets: [
              {
                data: [
                  this.dashboard.booking_status.booked,
                  this.dashboard.booking_status.completed,
                  this.dashboard.booking_status.cancelled,
                ],

                backgroundColor: ["#0d6efd", "#198754", "#dc3545"],

                borderColor: "#fff",
                borderWidth: 2,
                hoverOffset: 15,
              },
            ],

            options: this.commonOptions(),
          },
        },
      );
    },
    renderMonthlyChart() {
      new Chart(
        document.getElementById("monthlyChart"),

        {
          type: "bar",

          data: {
            labels: this.dashboard.monthly_bookings.map((m) => m.month),

            datasets: [
              {
                label: "Bookings",

                data: this.dashboard.monthly_bookings.map((m) => m.count),

                backgroundColor: "#198754",

                borderRadius: 8,

                maxBarThickness: 45,
              },
            ],
          },

          options: {
            ...this.commonOptions(),

            scales: {
              y: {
                beginAtZero: true,

                grid: {
                  color: "#e9ecef",
                },
              },

              x: {
                grid: {
                  display: false,
                },
              },
            },

            plugins: {
              legend: {
                display: false,
              },
            },
          },
        },
      );
    },
    renderStatusChart() {
      new Chart(
        document.getElementById("statusChart"),

        {
          type: "doughnut",

          data: {
            labels: ["Open", "Completed"],

            datasets: [
              {
                data: [
                  this.dashboard.trek_status.open,
                  this.dashboard.trek_status.closed,
                ],

                backgroundColor: ["#20c997", "#dc3545"],

                borderColor: "#fff",

                borderWidth: 2,

                hoverOffset: 15,
              },
            ],

            options: this.commonOptions(),
          },
        },
      );
    },
    renderStaffChart() {
      new Chart(
        document.getElementById("staffChart"),

        {
          type: "bar",

          data: {
            labels: this.dashboard.staff_workload.map((s) => s.staff),

            datasets: [
              {
                label: "Treks",

                data: this.dashboard.staff_workload.map((s) => s.treks),

                backgroundColor: "#0d6efd",

                borderRadius: 8,

                maxBarThickness: 25,
              },
            ],
          },

          options: {
            ...this.commonOptions(),

            indexAxis: "y",

            scales: {
              x: {
                beginAtZero: true,

                grid: {
                  color: "#e9ecef",
                },
              },

              y: {
                grid: {
                  display: false,
                },
              },
            },

            plugins: {
              legend: {
                display: false,
              },
            },
          },
        },
      );
    },
    renderPopularChart() {
      new Chart(
        document.getElementById("popularChart"),

        {
          type: "bar",

          data: {
            labels: this.dashboard.popular_treks.map((t) => t.name),

            datasets: [
              {
                label: "Bookings",

                data: this.dashboard.popular_treks.map((t) => t.bookings),

                backgroundColor: "#6f42c1",

                borderRadius: 8,

                maxBarThickness: 25,
              },
            ],
          },

          options: {
            ...this.commonOptions(),

            indexAxis: "y",

            scales: {
              x: {
                beginAtZero: true,

                grid: {
                  color: "#e9ecef",
                },
              },

              y: {
                grid: {
                  display: false,
                },
              },
            },

            plugins: {
              legend: {
                display: false,
              },
            },
          },
        },
      );
    },
  },

  async mounted() {
    await this.loadDashboard();

    this.$nextTick(() => {
      this.renderCharts();
    });
  },
};
</script>
<template>
  <div ref="dashboard">
    <div class="container py-5">
      <div class="mb-4">
        <h2 class="fw-bold text-success">Admin Dashboard</h2>

        <p class="text-muted">Welcome to the SkyRidge administration panel.</p>
      </div>

      <div v-if="loading" class="text-center py-5">
        <div class="spinner-border text-success"></div>
      </div>

      <div v-else>
        <div class="row g-4 mb-4">
          <div class="col-lg-2 col-md-4">
            <div class="card shadow-sm border-0">
              <div class="card-body text-center">
                <h3>
                  {{ dashboard.cards.users }}
                </h3>

                <p class="text-muted mb-0">Users</p>
              </div>
            </div>
          </div>

          <div class="col-lg-2 col-md-4">
            <div class="card shadow-sm border-0">
              <div class="card-body text-center">
                <h3>
                  {{ dashboard.cards.staff }}
                </h3>

                <p class="text-muted mb-0">Staff</p>
              </div>
            </div>
          </div>

          <div class="col-lg-2 col-md-4">
            <div class="card shadow-sm border-0">
              <div class="card-body text-center">
                <h3>
                  {{ dashboard.cards.treks }}
                </h3>

                <p class="text-muted mb-0">Treks</p>
              </div>
            </div>
          </div>

          <div class="col-lg-2 col-md-4">
            <div class="card shadow-sm border-0">
              <div class="card-body text-center">
                <h3>
                  {{ dashboard.cards.bookings }}
                </h3>

                <p class="text-muted mb-0">Bookings</p>
              </div>
            </div>
          </div>

          <div class="col-lg-2 col-md-4">
            <div class="card shadow-sm border-0">
              <div class="card-body text-center">
                <h3>
                  {{ dashboard.cards.open }}
                </h3>

                <p class="text-success mb-0">Open Treks</p>
              </div>
            </div>
          </div>

          <div class="col-lg-2 col-md-4">
            <div class="card shadow-sm border-0">
              <div class="card-body text-center">
                <h3>
                  {{ dashboard.cards.closed }}
                </h3>

                <p class="text-danger mb-0">Completed Treks</p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
    <div class="p-4">
      <div class="row g-4">
        <div class="col-lg-6">
          <div class="card shadow-sm border-0">
            <div class="card-header">Treks by Difficulty</div>

            <div class="card-body">
              <canvas id="difficultyChart"></canvas>
            </div>
          </div>
        </div>

        <div class="col-lg-6">
          <div class="card shadow-sm border-0">
            <div class="card-header">Booking Status</div>

            <div class="card-body">
              <canvas id="bookingChart"></canvas>
            </div>
          </div>
        </div>

        <div class="col-lg-6">
          <div class="card shadow-sm border-0">
            <div class="card-header">Monthly Bookings</div>

            <div class="card-body">
              <canvas id="monthlyChart"></canvas>
            </div>
          </div>
        </div>

        <div class="col-lg-6">
          <div class="card shadow-sm border-0">
            <div class="card-header">Trek Status</div>

            <div class="card-body">
              <canvas id="statusChart"></canvas>
            </div>
          </div>
        </div>

        <div class="col-lg-6">
          <div class="card shadow-sm border-0">
            <div class="card-header">Staff Workload</div>

            <div class="card-body">
              <canvas id="staffChart"></canvas>
            </div>
          </div>
        </div>

        <div class="col-lg-6">
          <div class="card shadow-sm border-0">
            <div class="card-header">Popular Treks</div>

            <div class="card-body">
              <canvas id="popularChart"></canvas>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
  <div class="w-100 p-3 m-4 text-center">
    <button
      class="btn btn-danger"
      @click="exportPDF"
    >
      Export PDF
  </button>
  </div>
</template>
<style scoped>
body {
  background: #f8f9fa;
}

.card {
  border: none;
  border-radius: 18px;
  overflow: hidden;
  transition: all 0.3s ease;
  box-shadow: 0 8px 24px rgba(0, 0, 0, 0.08);
}

.card:hover {
  transform: translateY(-5px);
  box-shadow: 0 14px 30px rgba(0, 0, 0, 0.15);
}

.card-header {
  background: linear-gradient(90deg, #198754, #20c997);
  color: white;
  font-weight: 600;
  font-size: 1rem;
  border: none;
}

.card-body {
  background: white;
}

canvas {
  height: 320px !important;
}

h2 {
  font-weight: 700;
}

h3 {
  color: #198754;
  font-weight: 700;
}

.dashboard-card {
  border: none;
  border-radius: 18px;
  color: white;
  transition: 0.3s;
}

.dashboard-card:hover {
  transform: translateY(-6px);
}

.users {
  background: #0d6efd;
}

.staff {
  background: #198754;
}

.treks {
  background: #ffc107;
  color: black;
}

.bookings {
  background: #dc3545;
}

.open {
  background: #20c997;
}

.closed {
  background: #6f42c1;
}
</style>
