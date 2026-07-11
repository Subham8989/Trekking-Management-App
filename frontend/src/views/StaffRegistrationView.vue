<script>
  import axios from 'axios';
  export default {
    data() {
      return {
        name: "",
        username: "",
        email: "",
        contact: 0,
        experience: 0,
        password: ""
      }
    },
    methods: {
      async registerStaff() {
        try {
          const res = await axios.post("http://localhost:5000/staff-registration",
            { name: this.name, username: this.username, email: this.email, contact: this.contact, experience: this.experience, password: this.password }
          );
          this.$router.push({ "name": "admin-dashboard" })
        } catch (error) {
          console.error(error);
        }

      }
    }
  }
</script>

<template>
  <div class="staff-register-page">
    <div class="container py-5">
      <div class="row justify-content-center align-items-center min-vh-100">
        <div class="col-lg-8">
          <div class="card shadow-lg border-0 rounded-4">
            <div class="card-body p-5">
              <h2 class="text-center text-success fw-bold mb-2">
                Staff Registration
              </h2>

              <p class="text-center text-muted mb-4">
                Join the SkyRidge team and start leading amazing adventures.
              </p>

              <form @submit.prevent="registerStaff">
                <div class="row">
                  <div class="col-md-6 mb-3">
                    <label class="form-label">Full Name</label>
                    <input
                      v-model="name"
                      type="text"
                      class="form-control"
                      placeholder="Enter your full name"
                    />
                  </div>

                  <div class="col-md-6 mb-3">
                    <label class="form-label">Username</label>
                    <input
                      v-model="username"
                      type="text"
                      class="form-control"
                      placeholder="Choose a username"
                    />
                  </div>

                  <div class="col-md-6 mb-3">
                    <label class="form-label">Email Address</label>
                    <input
                      v-model="email"
                      type="email"
                      class="form-control"
                      placeholder="Enter your email"
                    />
                  </div>

                  <div class="col-md-6 mb-3">
                    <label class="form-label">Contact Number</label>
                    <input
                      v-model="contact"
                      type="tel"
                      class="form-control"
                      placeholder="9876543210"
                    />
                  </div>

                  <div class="col-md-6 mb-3">
                    <label class="form-label">Experience (Years)</label>
                    <input
                      v-model="experience"
                      type="number"
                      min="0"
                      class="form-control"
                      placeholder="0"
                    />
                  </div>

                  <div class="col-md-6 mb-3">
                    <label class="form-label">Password</label>
                    <input
                      v-model="password"
                      type="password"
                      class="form-control"
                      placeholder="Create a password"
                    />
                  </div>

                  <div class="d-flex align-items-end mb-4 mt-2">
                    <button
                      type="submit"
                      class="btn btn-success w-100"
                    >
                      Register
                    </button>
                  </div>
                </div>
              </form>

              <hr class="my-4" />
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.staff-register-page {
  min-height: 100vh;
  background: linear-gradient(
      rgba(255, 255, 255, 0.45),
      rgba(255, 255, 255, 0.45)
    ),
    url("https://images.unsplash.com/photo-1501785888041-af3ef285b470?auto=format&fit=crop&w=1600&q=80")
      center/cover no-repeat;
}

.card {
  background: rgba(255, 255, 255, 0.94);
  backdrop-filter: blur(8px);
  max-width: 850px;
  margin: auto;
}

.form-control {
  border-radius: 10px;
  padding: 0.65rem 0.9rem;
}

.form-control:focus {
  box-shadow: none;
  border-color: #198754;
}

.btn {
  border-radius: 10px;
  padding: 0.65rem;
}

a:hover {
  text-decoration: underline;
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