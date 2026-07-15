<script>
  import { useAuthStore } from '@/stores/auth';
  import axios from 'axios';
  export default {
    data() {
      return {
        auth: useAuthStore(),
        bookings: [],
        total_treks: 0,
        booked_treks: 0,
        completed_treks: 0
      };
    },
    methods: {
      async loadBookings() {
        const res = await axios.get(`http://localhost:5000/get-bookings-by-username/${this.auth.username}`);
        this.bookings = res.data;
      }
    },
    async mounted() {
      await this.loadBookings();
      this.total_treks = this.bookings.length;
      this.booked_treks = this.bookings.filter(val => val.status === "booked").length;
      this.completed_treks = this.bookings.filter(val => val.status === "completed").length;
    }
  };
</script>

<template>
  <div class="container py-5">

    <div class="mb-5">
      <h2 class="fw-bold text-success">
        Welcome, {{ auth.username }} 👋
      </h2>

      <p class="text-muted">
        Here's a summary of your trekking activities.
      </p>
    </div>

    <div class="row g-4 mb-5">

      <div class="col-md-4">
        <div class="card shadow-sm border-0 text-center h-100">
          <div class="card-body">
            <div class="display-5">🥾</div>
            <h3 class="fw-bold mt-2">{{ total_treks }}</h3>
            <p class="text-muted mb-0">Total Treks</p>
          </div>
        </div>
      </div>

      <div class="col-md-4">
        <div class="card shadow-sm border-0 text-center h-100">
          <div class="card-body">
            <div class="display-5">📅</div>
            <h3 class="fw-bold mt-2">{{ booked_treks }}</h3>
            <p class="text-muted mb-0">Booked Treks</p>
          </div>
        </div>
      </div>

      <div class="col-md-4">
        <div class="card shadow-sm border-0 text-center h-100">
          <div class="card-body">
            <div class="display-5">🏔️</div>
            <h3 class="fw-bold mt-2">{{ completed_treks }}</h3>
            <p class="text-muted mb-0">Completed Treks</p>
          </div>
        </div>
      </div>

    </div>

    <div class="row g-4">

      <div class="col-lg-8">

        <div class="card shadow-sm border-0">
          <div class="card-header bg-white">
            <h5 class="mb-0 fw-bold">
              Upcoming Treks
            </h5>
          </div>

          <div class="table-responsive">
            <table class="table align-middle mb-0">

              <thead class="table-light">
                <tr>
                  <th>Trek</th>
                  <th>Location</th>
                  <th>Guide</th>
                  <th>Duration</th>
                  <th>Status</th>
                </tr>
              </thead>

              <tbody>
                <tr v-for="booking in bookings" :key="booking.id">
                  <template v-if="booking.status === 'booked'">
                    <td>{{ booking.name }}</td>
                    <td>{{ booking.location }}</td>
                    <td>{{ booking.staff_name }}</td>
                    <td>{{ booking.duration }} Days</td>
                    <td>
                      <span class="badge" :class="{
                        'bg-primary': booking.status === 'booked',
                        'bg-success': booking.status === 'completed',
                        'bg-danger': booking.status === 'cancelled'
                      }">{{ booking.status }}</span>
                    </td>
                  </template>
                </tr>
                <!-- <tr>
                  <td>Sandakphu Trek</td>
                  <td>West Bengal</td>
                  <td>Rahul Das</td>
                  <td>6 Days</td>
                  <td>
                    <span class="badge bg-success">
                      Upcoming
                    </span>
                  </td>
                </tr>

                <tr>
                  <td>Kedarkantha Trek</td>
                  <td>Uttarakhand</td>
                  <td>John Smith</td>
                  <td>5 Days</td>
                  <td>
                    <span class="badge bg-success">
                      Upcoming
                    </span>
                  </td>
                </tr> -->

              </tbody>

            </table>
          </div>

        </div>

      </div>

      <div class="col-lg-4">

        <div class="card shadow-sm border-0 mb-4">

          <div class="card-header bg-white">
            <h5 class="mb-0 fw-bold">
              Quick Actions
            </h5>
          </div>

          <div class="card-body d-grid gap-3">

            <RouterLink
              :to="{ name:'trek-booking' }"
              class="btn btn-success"
            >
              Book a Trek
            </RouterLink>

            <RouterLink
              :to="{ name:'user-booking-history' }"
              class="btn btn-outline-success"
            >
              My Bookings
            </RouterLink>

          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.card{
    border-radius:15px;
}

.card-header{
    border-bottom:none;
}

.table th{
    font-weight:600;
}

.btn{
    border-radius:10px;
}

.display-5{
    font-size:2.5rem;
}
</style>