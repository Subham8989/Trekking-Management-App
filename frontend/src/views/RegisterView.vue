<script>
  import { useAuthStore } from '@/stores/auth';
import axios from 'axios';
  export default {
    data() {
      return {
        auth: useAuthStore(),
        name: "",
        username: "",
        email: "",
        password: ""
      }
    },
    methods: {
      async register() {
        try {
          const res = await axios.post("http://localhost:5000/register", {
            name: this.name,
            username: this.username,
            email: this.email,
            password: this.password
          });
          const token = res.data.token;
          const role = "user";
          const username = res.data.username;
          // localStorage.setItem("token", token);
          // localStorage.setItem("role", role);
          // localStorage.setItem("username", username);
          this.auth.login(token, username, role);
          this.$router.push({ "name": "user-dashboard" });
        } catch(error) {
          console.error(error);
        }
      }
    }
  }
</script>

<template>
  <div class="register-page">
    <div class="container py-5">
      <div class="row justify-content-center align-items-center min-vh-100">
        <div class="col-md-8 col-lg-6">
          <div class="card shadow-lg border-0 rounded-4">
            <div class="card-body p-5">
              <h2 class="text-center fw-bold text-success mb-4">
                Create Account
              </h2>

              <form @submit.prevent="register">
                <div class="mb-3">
                  <label class="form-label">Full Name</label>
                  <input
                    v-model="name"
                    type="text"
                    class="form-control form-control-lg"
                    placeholder="Enter your full name"
                  />
                </div>

                <div class="mb-3">
                  <label class="form-label">Username</label>
                  <input
                    v-model="username"
                    type="text"
                    class="form-control form-control-lg"
                    placeholder="Choose a username"
                  />
                </div>

                <div class="mb-3">
                  <label class="form-label">Email</label>
                  <input
                    v-model="email"
                    type="email"
                    class="form-control form-control-lg"
                    placeholder="Enter your email"
                  />
                </div>

                <div class="mb-3">
                  <label class="form-label">Password</label>
                  <input
                    v-model="password"
                    type="password"
                    class="form-control form-control-lg"
                    placeholder="Create a password"
                  />
                </div>

                <button
                  type="submit"
                  class="btn btn-success btn-lg w-100"
                >
                  Register
                </button>
              </form>

              <hr class="my-4" />

              <p class="text-center mb-0">
                Already have an account?
                <RouterLink
                  :to="{ name: 'login' }"
                  class="text-success text-decoration-none fw-semibold"
                >
                  Login
                </RouterLink>
              </p>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.register-page {
  min-height: 100vh;
  background: linear-gradient(
      rgba(255, 255, 255, 0.45),
      rgba(255, 255, 255, 0.45)
    ),
    url("https://images.unsplash.com/photo-1501785888041-af3ef285b470?auto=format&fit=crop&w=1600&q=80")
      center/cover no-repeat;
}

.card {
  max-width: 550px;
  margin: auto;
  background: rgba(255, 255, 255, 0.92);
  backdrop-filter: blur(8px);
}

.form-control:focus {
  box-shadow: none;
  border-color: #198754;
}

.btn {
  border-radius: 10px;
}

a:hover {
  text-decoration: underline;
}
</style>