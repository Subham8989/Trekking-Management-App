<script>
import axios from "axios";

export default {
  data() {
    return {
      trek_id: this.$route.query.id,

      name: this.$route.query.name,
      location: this.$route.query.location,
      difficulty: this.$route.query.difficulty,
      duration: this.$route.query.duration,
      slots: this.$route.query.slots,
      status: this.$route.query.status,
      staff_username: this.$route.query.staff_username,

      staffs: [],
    };
  },

  methods: {
    async updateTrek() {
      try {
        await axios.put(
          `http://localhost:5000/admin-edit-trek/${this.trek_id}`,
          {
            name: this.name,
            location: this.location,
            difficulty: this.difficulty,
            duration: this.duration,
            slots: this.slots,
            status: this.status,
            staff_username: this.staff_username,
          }
        );

        this.$router.push({
          name: "admin-dashboard",
        });
      } catch (error) {
        console.error(error);
      }
    },
  },

  async mounted() {
    console.log(this.$route.query);
    try {
      const res = await axios.get("http://localhost:5000/get-staffs");
      this.staffs = res.data;
    } catch (error) {
      console.error(error);
    }
  },
};
</script>

<template>
  <div class="trek-register-page">
    <div class="container py-5">
      <div class="row justify-content-center align-items-center min-vh-100">
        <div class="col-lg-9">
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
                      v-model="location"
                      type="text"
                      class="form-control"
                    />
                  </div>
                  <div class="col-md-6 mb-3">
                    <label class="form-label">Difficulty</label>
                    <select
                      class="form-select"
                      v-model="difficulty"
                    >
                      <option value="easy">Easy</option>
                      <option value="moderate">Moderate</option>
                      <option value="hard">Hard</option>
                    </select>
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
                  <div class="col-md-6 mb-3">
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
                  <div class="col-md-6 mb-4">
                    <label class="form-label">Assigned Staff</label>
                    <select
                      class="form-select"
                      v-model="staff_username"
                    >
                      <option disabled value="">
                        Select Staff
                      </option>

                      <option
                        v-for="staff in staffs"
                        :key="staff.id"
                        :value="staff.username"
                      >
                        {{ staff.name }} ({{ staff.username }})
                      </option>
                    </select>
                  </div>

                  <div class="col-md-6 d-flex align-items-end mb-4">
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
  max-width: 900px;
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

  .d-flex.align-items-end {
    align-items: stretch !important;
  }
}
</style>