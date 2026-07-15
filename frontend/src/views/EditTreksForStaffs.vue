<script>
import axios from "axios";

export default {
  data() {
    return {
      id: this.$route.query.id,

      name: this.$route.query.name,
      location: this.$route.query.location,
      difficulty: this.$route.query.difficulty,
      duration: this.$route.query.duration,
      slots: this.$route.query.slots,
      status: this.$route.query.status,
    };
  },

  methods: {
    async updateTrek() {
      try {
        await axios.put(
          `http://localhost:5000/staff-edit-trek/${this.id}`,
          {
            name: this.name,
            duration: this.duration,
            slots: this.slots,
            status: this.status,
          }
        );

        this.$router.push({
          name: "staff-dashboard",
        });
      } catch (error) {
        console.error(error);
      }
    },
  },
};
</script>

<template>
  <div class="trek-register-page">
    <div class="container py-5">
      <div class="row justify-content-center align-items-center min-vh-100">
        <div class="col-lg-8">
          <div class="card shadow-lg border-0 rounded-4">
            <div class="card-body p-5">
              <h2 class="text-center text-success fw-bold mb-2">
                Edit Trek
              </h2>

              <p class="text-center text-muted mb-4">
                Update trek details.
              </p>

              <form @submit.prevent="updateTrek">
                <div class="row">
                  <div class="col-md-6 mb-3">
                    <label class="form-label">Trek Name</label>
                    <input
                      v-model="name"
                      type="text"
                      class="form-control"
                    />
                  </div>

                  <div class="col-md-6 mb-3">
                    <label class="form-label">Location</label>
                    <input
                      :value="location"
                      type="text"
                      class="form-control"
                      readonly
                    />
                  </div>

                  <div class="col-md-6 mb-3">
                    <label class="form-label">Difficulty</label>
                    <input
                      :value="difficulty"
                      type="text"
                      class="form-control"
                      readonly
                    />
                  </div>

                  <div class="col-md-6 mb-3">
                    <label class="form-label">Duration (Days)</label>
                    <input
                      v-model="duration"
                      type="number"
                      min="1"
                      class="form-control"
                    />
                  </div>

                  <div class="col-md-6 mb-3">
                    <label class="form-label">Available Slots</label>
                    <input
                      v-model="slots"
                      type="number"
                      min="0"
                      class="form-control"
                    />
                  </div>

                  <div class="col-md-6 mb-4">
                    <label class="form-label">Status</label>
                    <select
                      class="form-select"
                      v-model="status"
                    >
                      <option value="open">Open</option>
                      <option value="closed">Closed</option>
                      <option value="cancelled">Cancelled</option>
                    </select>
                  </div>

                  <div class="col-12">
                    <button
                      type="submit"
                      class="btn btn-success w-100"
                    >
                      Update Trek
                    </button>
                  </div>

                </div>
              </form>

            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.trek-register-page {
  min-height: 100vh;
  background: linear-gradient(
      rgba(255, 255, 255, 0.45),
      rgba(255, 255, 255, 0.45)
    ),
    url("https://images.unsplash.com/photo-1464822759023-fed622ff2c3b?auto=format&fit=crop&w=1600&q=80")
      center/cover no-repeat;
}

.card {
  background: rgba(255, 255, 255, 0.94);
  backdrop-filter: blur(8px);
  max-width: 850px;
  margin: auto;
}

.form-control,
.form-select {
  border-radius: 10px;
  padding: 0.65rem 0.9rem;
}

.form-control:focus,
.form-select:focus {
  box-shadow: none;
  border-color: #198754;
}

.btn {
  border-radius: 10px;
  padding: 0.65rem;
}

@media (max-width: 768px) {
  .card-body {
    padding: 2rem;
  }
}
</style>