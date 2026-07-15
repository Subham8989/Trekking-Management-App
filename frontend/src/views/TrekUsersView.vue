<script>
  import axios from "axios";

  export default {
    data() {
      return {
        users: [],
        trekName: this.$route.query.trek_name
      };
    },

    methods: {
      async loadUsers() {
        const res = await axios.get(
          `http://localhost:5000/get-users-by-trek/${this.$route.query.trek_id}`
        );

        this.users = res.data;
      }
    },

    async mounted() {
      await this.loadUsers();
    }
  };
</script>

<template>
  <div class="container py-5">

    <div class="d-flex justify-content-between align-items-center mb-4">

      <div>
        <h2 class="fw-bold text-success">
          Users for {{ trekName }}
        </h2>

        <p class="text-muted mb-0">
          List of users who have booked this trek.
        </p>
      </div>

      <RouterLink
        :to="{ name: 'manage-treks-for-staffs' }"
        class="btn btn-outline-success"
      >
        ← Back
      </RouterLink>

    </div>

    <div class="card shadow-sm border-0">
      <div class="card-body p-0">
        <div class="table-responsive">
          <table class="table table-hover align-middle mb-0">
            <thead class="table-light">
              <tr>
                <th>#</th>
                <th>Name</th>
                <th>Username</th>
                <th>Email</th>
                <th>Status</th>
                <th>Booked On</th>
              </tr>

            </thead>

            <tbody>

              <tr
                v-for="(user, index) in users"
                :key="user.booking_id"
              >
                <td>{{ index + 1 }}</td>
                <td>{{ user.name }}</td>
                <td>{{ user.username }}</td>
                <td>{{ user.email }}</td>
                <td>
                  <span
                    class="badge"
                    :class="{
                      'bg-primary': user.status === 'booked',
                      'bg-success': user.status === 'completed',
                      'bg-danger': user.status === 'cancelled'
                    }"
                  >
                    {{ user.status }}
                  </span>
                </td>
                <td>{{ user.booked_on }}</td>
              </tr>
              <tr v-if="users.length === 0">

                <td colspan="6" class="text-center text-muted py-4">
                  No users have booked this trek.
                </td>
              </tr>
            </tbody>
          </table>
        </div>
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

.badge {
  font-size: 0.9rem;
}

.btn {
  border-radius: 8px;
}
</style>