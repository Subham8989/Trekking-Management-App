<script>
  import axios from 'axios';
  import { useAuthStore } from '@/stores/auth';
  export default {
    data() {
      return {
        auth: useAuthStore(),
        email: "",
        password: ""
      }
    },
    methods: {
      async login() {
        try {
          const res = await axios.post(
            "http://localhost:5000/login",
            { "email": this.email, "password": this.password }
          );

          // localStorage.setItem("token", res.data.token);
          // localStorage.setItem("role", res.data.role);
          // localStorage.setItem("username", res.data.username);

          this.auth.login(res.data.token, res.data.username, res.data.role);         

          if (res.data.role === "admin") {
            this.$router.push({ name: "admin-dashboard" });
          } else if (res.data.role == "staff") {
            this.$router.push({ name: "staff-dashboard" });
          } else {
            this.$router.push({ name: "user-dashboard" });
          }

        } catch (error) {
          console.error(error)
        }
      }
    }
  }
</script>


<template>
  <div class="login-page">
    <div class="container py-5">
      <div class="row justify-content-center align-items-center min-vh-100">
        <div class="col-md-6 col-lg-5">
          <div class="card shadow-lg border-0 rounded-4">
            <div class="card-body p-5">
              <h2 class="text-center fw-bold mb-4 text-success">Login</h2>

              <form @submit.prevent="login">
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
                    placeholder="Enter your password"
                  />
                </div>

                <div class="d-flex justify-content-between align-items-center mb-4">
                  <div class="form-check">
                    <input
                      class="form-check-input"
                      type="checkbox"
                      id="remember"
                    />
                    <label class="form-check-label" for="remember">
                      Remember me
                    </label>
                  </div>

                  <a href="#" class="text-success text-decoration-none">
                    Forgot Password?
                  </a>
                </div>

                <button type="submit" class="btn btn-success btn-lg w-100">
                  Login
                </button>
              </form>

              <hr class="my-4" />

              <p class="text-center mb-0">
                Don't have an account?
                <RouterLink
                  :to="{ name: 'register' }"
                  class="text-success fw-semibold text-decoration-none"
                >
                  Register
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
.login-page {
  min-height: 100vh;
  background: linear-gradient(
      rgba(255, 255, 255, 0.45),
      rgba(255, 255, 255, 0.45)
    ),
    url("https://images.unsplash.com/photo-1464822759023-fed622ff2c3b?auto=format&fit=crop&w=1600&q=80")
      center/cover no-repeat;
}

.card {
  max-width: 500px;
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