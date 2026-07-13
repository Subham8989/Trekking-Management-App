<script>
  import axios from "axios";
  export default {
    data() {
      return {
        staffs: []
      }
    },
    methods: {
      async loadData() {
        const res = await axios.get("http://localhost:5000/get-staff-credentials");
        this.staffs = res.data;
      },
      async makeBlacklisted(id) {
        await axios.post("http://localhost:5000/make-staff-blacklisted", { "id": id });
        await this.loadData();
      },
      async makeWhitelisted(id) {
        await axios.post("http://localhost:5000/make-staff-whitelisted", { "id": id });
        await this.loadData();
      }
    },
    async mounted() {
      await this.loadData();
    }
  }
</script>

<template>
  <div class="container py-5">
    <div class="d-flex justify-content-between align-items-center mb-4">
      <div>
        <h2 class="fw-bold text-success mb-1">All Staff Members</h2>
        <p class="text-muted mb-0">
          Manage all registered SkyRidge staff members.
        </p>
      </div>

      <RouterLink
        :to="{ name: 'staff-registration' }"
        class="btn btn-success"
      >
        + Add Staff
      </RouterLink>
    </div>

    <div class="card shadow-sm border-0 mb-4">
      <div class="card-body">
        <div class="row g-3">
          <div class="col-md-5">
            <input
              type="text"
              class="form-control"
              placeholder="Search by name or username..."
            />
          </div>

          <div class="col-md-3">
            <select class="form-select">
              <option>All Status</option>
              <option>Active</option>
              <option>Inactive</option>
              <option>Suspended</option>
            </select>
          </div>

          <div class="col-md-2">
            <button class="btn btn-success w-100">
              Search
            </button>
          </div>

          <div class="col-md-2">
            <button class="btn btn-outline-secondary w-100">
              Reset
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
              <th>Contact</th>
              <th>Experience</th>
              <th>Status</th>
              <th>Assigned Treks</th>
              <th class="text-center">Actions</th>
            </tr>
          </thead>

          <tbody>
            <tr v-for="staff in staffs" :key="staff.id">
              <td>{{ staff.name }}</td>
              <td>{{ staff.username }}</td>
              <td>{{ staff.email }}</td>
              <td>{{ staff.contact }}</td>
              <td>{{ staff.experience }}</td>
              <td>
                <span class="badge" :class="{
                  'bg-primary': staff.status === 'active',
                  'bg-secondary': staff.status === 'blocked'
                }">{{ staff.status }}</span>
              </td>
              <td>{{ staff.treks }}</td>
              <td class="text-center">
                <button class="btn btn-sm btn-danger" v-if="staff.status === 'active'" @click="makeBlacklisted(staff.id)">
                  Blacklist
                </button>
                <button class="btn btn-sm btn-success" v-else @click="makeWhitelisted(staff.id)">
                  Whitelist
                </button>
              </td>
            </tr>
            <!-- <tr>
              <td>Rahul Das</td>
              <td>rahuldas</td>
              <td>rahul@example.com</td>
              <td>9876543210</td>
              <td>6 Years</td>
              <td>
                <span class="badge bg-success">
                  Active
                </span>
              </td>
              <td>5</td>
              <td class="text-center">
                <button class="btn btn-sm btn-outline-primary me-2">
                  View
                </button>

                <button class="btn btn-sm btn-outline-warning me-2">
                  Edit
                </button>

                <button class="btn btn-sm btn-outline-danger">
                  Delete
                </button>
              </td>
            </tr>

            <tr>
              <td>John Smith</td>
              <td>johnsmith</td>
              <td>john@example.com</td>
              <td>9123456789</td>
              <td>3 Years</td>
              <td>
                <span class="badge bg-success">
                  Active
                </span>
              </td>
              <td>2</td>
              <td class="text-center">
                <button class="btn btn-sm btn-outline-primary me-2">
                  View
                </button>

                <button class="btn btn-sm btn-outline-warning me-2">
                  Edit
                </button>

                <button class="btn btn-sm btn-outline-danger">
                  Delete
                </button>
              </td>
            </tr>

            <tr>
              <td>Jane Wilson</td>
              <td>janew</td>
              <td>jane@example.com</td>
              <td>9988776655</td>
              <td>10 Years</td>
              <td>
                <span class="badge bg-secondary">
                  Inactive
                </span>
              </td>
              <td>0</td>
              <td class="text-center">
                <button class="btn btn-sm btn-outline-primary me-2">
                  View
                </button>

                <button class="btn btn-sm btn-outline-warning me-2">
                  Edit
                </button>

                <button class="btn btn-sm btn-outline-danger">
                  Delete
                </button>
              </td>
            </tr> -->

            <tr v-if="false">
              <td colspan="8" class="text-center py-5 text-muted">
                No staff members found.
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

.btn {
  border-radius: 8px;
}

.form-control:focus,
.form-select:focus {
  border-color: #198754;
  box-shadow: none;
}
</style>