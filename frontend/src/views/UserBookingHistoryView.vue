<script>
  import axios from 'axios';
  import { useAuthStore } from '@/stores/auth';
  export default {
    data() {
      return {
        booking_history: [],
        auth: useAuthStore()
      }
    },
    methods: {
      async loadBookings() {
        const res = await axios.get(`http://localhost:5000/get-bookings-by-username/${this.auth.username}`);
        this.booking_history = res.data;
      },
      async cancelBooking(id) {
        const res = await axios.post("http://localhost:5000/cancel-booking", {
          "id": id
        });
        this.loadBookings();
      }
    },
    async mounted() {
      await this.loadBookings();
    } 
  }
</script>

<template>
  <div class="container py-5">
    <div class="d-flex justify-content-between align-items-center mb-4">
      <div>
        <h2 class="fw-bold text-success mb-1">My Bookings</h2>
        <p class="text-muted mb-0">
          View all your booked trekking adventures.
        </p>
      </div>
    </div>

    <div class="card shadow-sm border-0 mb-4">
      <div class="card-body">
        <div class="row g-3">

          <div class="col-md-5">
            <input
              type="text"
              class="form-control"
              placeholder="Search by trek name..."
            >
          </div>

          <div class="col-md-3">
            <select class="form-select">
              <option>All Difficulties</option>
              <option>Easy</option>
              <option>Moderate</option>
              <option>Hard</option>
            </select>
          </div>

          <div class="col-md-2">
            <button class="btn btn-success w-100">
              Search
            </button>
          </div>

          <div class="col-md-2">
            <button class="btn btn-outline-secondary w-100">
              Reset
            </button>
          </div>

        </div>
      </div>
    </div>

    <div class="card shadow-sm border-0">
      <div class="table-responsive">
        <table class="table table-hover align-middle mb-0">

          <thead class="table-light">
            <tr>
              <th>Trek</th>
              <th>Location</th>
              <th>Difficulty</th>
              <th>Duration</th>
              <th>Guide</th>
              <th>Status</th>
              <th class="text-center">Actions</th>
            </tr>
          </thead>

          <tbody>
            <tr v-for="booking in booking_history" :key="booking.booking_id">
              <td>{{ booking.name }}</td>
              <td>{{ booking.location }}</td>
              <td>
                <span class="badge" :class="{
                  'bg-success': booking.difficulty === 'easy',
                  'bg-warning text-black': booking.difficulty === 'moderate',
                  'bg-danger': booking.difficulty === 'hard'
                }">{{ booking.difficulty }}</span>
              </td>
              <td>{{ booking.duration }}</td>
              <td>{{ booking.staff_name }}</td>
              <td>
                <span class="badge" :class="{
                  'bg-primary': booking.status === 'booked',
                  'bg-success': booking.status === 'completed',
                  'bg-danger': booking.status === 'cancelled'
                }">{{ booking.status }}</span>
              </td>
              <td class="text-center">
                <button class="btn btn-sm btn-danger" @click="cancelBooking(booking.booking_id)" :disabled="booking.status !== 'booked'">
                  Cancel
                </button>
              </td>
            </tr>
            <!-- <tr>
              <td>Sandakphu Trek</td>
              <td>West Bengal</td>

              <td>
                <span class="badge bg-warning text-dark">
                  Moderate
                </span>
              </td>

              <td>6 Days</td>

              <td>Rahul Das</td>

              <td>
                <span class="badge bg-success">
                  Booked
                </span>
              </td>

              <td class="text-center">
                <button class="btn btn-sm btn-outline-primary me-2">
                  View
                </button>

                <button class="btn btn-sm btn-outline-danger">
                  Cancel
                </button>
              </td>
            </tr>

            <tr>
              <td>Kedarkantha Trek</td>
              <td>Uttarakhand</td>

              <td>
                <span class="badge bg-success">
                  Easy
                </span>
              </td>

              <td>5 Days</td>

              <td>John Smith</td>

              <td>
                <span class="badge bg-secondary">
                  Completed
                </span>
              </td>

              <td class="text-center">
                <button class="btn btn-sm btn-outline-primary">
                  View
                </button>
              </td>
            </tr>

            <tr>
              <td>Hampta Pass Trek</td>
              <td>Himachal Pradesh</td>

              <td>
                <span class="badge bg-danger">
                  Hard
                </span>
              </td>

              <td>7 Days</td>

              <td>Jane Wilson</td>

              <td>
                <span class="badge bg-danger">
                  Cancelled
                </span>
              </td>

              <td class="text-center">
                <button class="btn btn-sm btn-outline-primary">
                  View
                </button>
              </td>
            </tr> -->

            <tr v-if="false">
              <td colspan="7" class="text-center py-5 text-muted">
                You haven't booked any treks yet.
              </td>
            </tr>

          </tbody>

        </table>
      </div>
    </div>
  </div>
</template>

<style scoped>
.card {
  border-radius: 15px;
}

.table th {
  font-weight: 600;
}

.form-control:focus,
.form-select:focus {
  border-color: #198754;
  box-shadow: none;
}

.btn {
  border-radius: 8px;
}
</style>