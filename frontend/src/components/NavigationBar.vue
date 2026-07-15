<script>
  import { useAuthStore } from '@/stores/auth';
  export default {
    data() {
      return {
        auth: useAuthStore()
      }
    }, 
    methods: {
      doLogout() {
        this.auth.logout();
      }
    }
  }
</script>

<template>
  <nav class="navbar navbar-expand-lg bg-white shadow-sm border-bottom">
    <div class="container">
      <RouterLink class="navbar-brand fw-bold fs-3 text-success" :to="{ name: 'home' }">
        SkyRidge
      </RouterLink>

      <button
        class="navbar-toggler"
        type="button"
        data-bs-toggle="collapse"
        data-bs-target="#navbarNav"
      >
        <span class="navbar-toggler-icon"></span>
      </button>

      <div class="collapse navbar-collapse" id="navbarNav">
        <ul class="navbar-nav ms-4">
          <li class="nav-item" v-if="!auth.isAuthenticated">
            <RouterLink
              class="nav-link"
              active-class="active-link"
              :to="{ name: 'home' }"
            >
              Home
            </RouterLink>
          </li>

          <li class="nav-item" v-if="auth.role === 'admin'">
            <RouterLink
              class="nav-link"
              active-class="active-link"
              :to="{ name: 'admin-dashboard' }"
            >
              Dashboard
            </RouterLink>
          </li>
          <li class="nav-item" v-if="auth.role === 'staff'">
            <RouterLink
              class="nav-link"
              active-class="active-link"
              :to="{ name: 'staff-dashboard' }"
            >
              Dashboard
            </RouterLink>
          </li>
          <li class="nav-item" v-if="auth.role === 'user'">
            <RouterLink
              class="nav-link"
              active-class="active-link"
              :to="{ name: 'user-dashboard' }"
            >
              Dashboard
            </RouterLink>
          </li>
          <li class="nav-item" v-if="auth.role === 'admin'">
            <RouterLink
              class="nav-link"
              active-class="active-link"
              :to="{ name: 'staff-registration' }"
            >
              Staff Registration
            </RouterLink>
          </li>
          <li class="nav-item" v-if="auth.role === 'admin'">
            <RouterLink
              class="nav-link"
              active-class="active-link"
              :to="{ name: 'trek-registration' }"
            >
              Trek Registration
            </RouterLink>
          </li>
          <li class="nav-item" v-if="auth.role === 'admin'">
            <RouterLink
              class="nav-link"
              active-class="active-link"
              :to="{ name: 'all-treks' }"
            >
              Treks
            </RouterLink>
          </li>
          <li class="nav-item" v-if="auth.role === 'admin'">
            <RouterLink
              class="nav-link"
              active-class="active-link"
              :to="{ name: 'all-staffs' }"
            >
              Staffs
            </RouterLink>
          </li>
          <li class="nav-item" v-if="auth.role === 'admin'">
            <RouterLink
              class="nav-link"
              active-class="active-link"
              :to="{ name: 'all-users' }"
            >
              Users
            </RouterLink>
          </li>
          <li class="nav-item" v-if="auth.role === 'user'">
            <RouterLink
              class="nav-link"
              active-class="active-link"
              :to="{ name: 'trek-booking' }"
            >
              Trek Booking
            </RouterLink>
          </li>
          <li class="nav-item" v-if="auth.role === 'user'">
            <RouterLink
              class="nav-link"
              active-class="active-link"
              :to="{ name: 'user-booking-history' }"
            >
              Booking History
            </RouterLink>
          </li>
          <li class="nav-item" v-if="auth.role === 'staff'">
            <RouterLink
              class="nav-link"
              active-class="active-link"
              :to="{ name: 'manage-treks-for-staffs' }"
            >
              Manage Treks
            </RouterLink>
          </li>
        </ul>

        <div class="d-flex ms-auto mt-3 mt-lg-0" v-if="!auth.isAuthenticated">
          <form class="">
            <RouterLink
                class="btn btn-outline-success rounded-pill px-4 me-2"
                :to="{ name: 'login' }"
              >
                Login
            </RouterLink>
            <RouterLink
                class="btn btn-success rounded-pill px-4"
                :to="{ name: 'register' }"
              >
                Register
            </RouterLink>
          </form>
        </div>
        <div class="d-flex ms-auto mt-3 mt-lg-0" v-else>
          <form class="">
            <RouterLink
                class="btn btn-danger rounded-pill px-4 me-2"
                :to="{ name: 'home' }"
                @click="doLogout"
              >
                Logout
            </RouterLink>
            <span class="navbar-text px-4">
              {{ auth.username  }}
            </span>
          </form>
        </div>
      </div>
    </div>
  </nav>
</template>

<style scoped>
.navbar-brand {
  letter-spacing: 0.5px;
}

.nav-link {
  color: #495057;
  font-weight: 500;
  margin: 0 0.75rem;
  transition: all 0.2s ease;
}

.nav-link:hover {
  color: #198754;
}

.active-link {
  color: #198754 !important;
  border-bottom: 2px solid #198754;
}

.form-control {
  min-width: 240px;
  border-radius: 50rem;
}

.form-control:focus {
  box-shadow: none;
  border-color: #198754;
}

@media (max-width: 991px) {
  .navbar-nav {
    margin: 1rem 0;
  }

  .nav-link {
    margin: 0.5rem 0;
  }

  .form-control {
    min-width: 100%;
  }
}
</style>