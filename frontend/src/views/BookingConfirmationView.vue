<script>
  import axios from 'axios';
  import { useAuthStore } from '@/stores/auth';
  export default {
    data() {
      return {
        auth: useAuthStore()
      }
    },
    methods: {
      async confirmBooking() {
        const res = await axios.post("http://localhost:5000//book-trek", {
          "username": this.auth.username,
          "trek_id": this.id
        });
        this.$router.push({ 'name': 'user-dashboard' });
      }
    },
    computed: {
      id() {
        return this.$route.query.id;
      },
      name() {
        return this.$route.query.name;
      },
      location() {
        return this.$route.query.location;
      },
      difficulty() {
        return this.$route.query.difficulty;
      },
      status() {
        return this.$route.query.status;
      },
      duration() {
        return this.$route.query.duration;
      },
      slots() {
        return this.$route.query.slots;
      },
      staff_name() {
        return this.$route.query.staff_name;
      },
      today() {
        const dt = new Date();
        let today = `${dt.getFullYear()} - ${dt.getMonth()} - ${dt.getDay()}`
        return today;
      },
      image() {
        return this.$route.query.image;
      }
    }
  };
</script>

<template>
  <div class="confirmation-page">
    <div class="container py-5">
      <div class="row justify-content-center">
        <div class="col-lg-8">

          <div class="card shadow-lg border-0 rounded-4">

            <img
              :src="image"
              class="card-img-top"
              alt="Trek"
            >

            <div class="card-body p-5">

              <div class="text-center mb-4">
                <div class="display-5 mb-2">🏔️</div>

                <h2 class="fw-bold text-success">
                  Confirm Your Trek Booking
                </h2>

                <p class="text-muted">
                  Please review the details before confirming your booking.
                </p>
              </div>

              <div class="row g-4">

                <div class="col-md-6">
                  <label class="fw-semibold text-muted">
                    Trek Name
                  </label>

                  <div class="fs-5">
                    {{ name }}
                  </div>
                </div>

                <div class="col-md-6">
                  <label class="fw-semibold text-muted">
                    Location
                  </label>

                  <div class="fs-5">
                    {{ location }}
                  </div>
                </div>

                <div class="col-md-6">
                  <label class="fw-semibold text-muted">
                    Difficulty
                  </label>

                  <div>
                    <span class="badge fs-6" :class="{
                      'bg-success': difficulty === 'easy',
                      'bg-warning text-dark': difficulty === 'moderate',
                      'bg-danger': difficulty === 'hard'
                    }">
                      {{ difficulty }}
                    </span>
                  </div>
                </div>

                <div class="col-md-6">
                  <label class="fw-semibold text-muted">
                    Status
                  </label>

                  <div>
                    <span class="badge fs-6" :class="{
                      'bg-primary': status === 'open',
                      'bg-secondary': status === 'closed'
                    }">
                    {{ status }}
                    </span>
                  </div>
                </div>

                <div class="col-md-6">
                  <label class="fw-semibold text-muted">
                    Duration
                  </label>

                  <div class="fs-5">
                    {{ duration }} Days
                  </div>
                </div>

                <div class="col-md-6">
                  <label class="fw-semibold text-muted">
                    Available Slots
                  </label>

                  <div class="fs-5">
                    {{ slots }}
                  </div>
                </div>

                <div class="col-md-6">
                  <label class="fw-semibold text-muted">
                    Trek Guide
                  </label>

                  <div class="fs-5">
                    {{ staff_name }}
                  </div>
                </div>

                <div class="col-md-6">
                  <label class="fw-semibold text-muted">
                    Booking Date
                  </label>

                  <div class="fs-5">
                    {{ today }}
                  </div>
                </div>

              </div>

              <div class="alert alert-warning mt-5 mb-4">
                <strong>Note:</strong> After confirming, one trekking slot will
                be reserved for you. This action cannot be undone without
                cancelling your booking.
              </div>

              <div class="d-flex gap-3">

                <button
                  class="btn btn-success btn-lg flex-fill"
                  @click="confirmBooking"
                >
                  Confirm Booking
                </button>

                <button
                  class="btn btn-outline-secondary btn-lg flex-fill"
                  @click="$router.back()"
                >
                  Cancel
                </button>

              </div>

            </div>

          </div>

        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.confirmation-page {
  min-height: 100vh;
  background: #f8f9fa;
}

.card {
  overflow: hidden;
}

.card-img-top {
  height: 320px;
  object-fit: cover;
}

label {
  display: block;
  margin-bottom: .4rem;
}

.btn {
  border-radius: 10px;
}

.alert {
  border-radius: 10px;
}
</style>