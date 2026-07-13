<script>
import axios from 'axios';

  export default {
    data() {
      return {
        users: []
      }
    },
    methods: {
      async loadUsers() {
        const res = await axios.get("http://localhost:5000/get-user-credentials");
        this.users = res.data
      },
      async makeBlacklisted(id) {
        await axios.post("http://localhost:5000/make-user-blacklisted", { "id": id })
        await this.loadUsers()
      },
      async makeWhitelisted(id) { 
        await axios.post("http://localhost:5000/make-user-whitelisted", { "id": id })
        await this.loadUsers()
      }
    },
    async mounted() {
      await this.loadUsers()
    }
  };
</script>

<template>
  <div class="container py-5">
    <div class="d-flex justify-content-between align-items-center mb-4">
      <div>
        <h2 class="fw-bold text-success mb-1">All Users</h2>
        <p class="text-muted mb-0">
          Manage all registered SkyRidge users.
        </p>
      </div>
    </div>

    <div class="card shadow-sm border-0 mb-4">
      <div class="card-body">
        <div class="row g-3">

          <div class="col-md-4">
            <input
              type="text"
              class="form-control"
              placeholder="Search by name or username..."
            >
          </div>

          <div class="col-md-3">
            <select class="form-select">
              <option>All Roles</option>
              <option>User</option>
              <option>Staff</option>
              <option>Admin</option>
            </select>
          </div>

          <div class="col-md-3">
            <select class="form-select">
              <option>All Status</option>
              <option>Active</option>
              <option>Inactive</option>
              <option>Banned</option>
            </select>
          </div>

          <div class="col-md-2">
            <button class="btn btn-success w-100">
              Search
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
              <th>Name</th>
              <th>Username</th>
              <th>Email</th>
              <th>Status</th>
              <th>Joined Treks</th>
              <th class="text-center">Actions</th>
            </tr>
          </thead>

          <tbody>
            <tr v-for="user in users">
              <td>{{ user.name }}</td>
              <td>{{ user.username }}</td>
              <td>{{ user.email }}</td>
              <td>
                <span class="badge" :class="{
                  'bg-primary': user.status === 'active',
                  'bg-secondary': user.status === 'blocked'
                }">{{ user.status }}</span>
              </td>
              <td>{{ user.treks }}</td>
              <td class="text-center">
                <button class="btn btn-sm btn-danger" v-if="user.status === 'active'" @click="makeBlacklisted(user.id)">
                  Blacklist
                </button>
                <button class="btn btn-sm btn-success" v-else @click="makeWhitelisted(user.id)">
                  Whitelist
                </button>
              </td>
            </tr>
            <tr>
              <td colspan="7" class="text-center py-5 text-muted" v-if="false">
                No users found.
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