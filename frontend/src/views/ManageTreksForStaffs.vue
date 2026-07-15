<script>
  import axios from 'axios';
  import { useAuthStore } from '@/stores/auth';
  export default {
    data() {
      return {
        "auth": useAuthStore(),
        "treks": []
      };
    },
    methods: {
      async loadData() {
        const res = await axios.get(`http://localhost:5000/get-treks-by-staff-username/${this.auth.username}`);
        this.treks = res.data;
      },
      editTrek(trek) {
        this.$router.push({
          name: "edit-treks-for-staffs",
          query: {
            id: trek.trek_id,
            name: trek.name,
            location: trek.location,
            difficulty: trek.difficulty,
            duration: trek.duration,
            slots: trek.slots,
            status: trek.status,
          },
        });
      },
      async deleteTrek(trek) {
        const confirmDelete = confirm(
          `Are you sure you want to delete "${trek.name}"?`
        );

        if (!confirmDelete) return;

        try {
          await axios.delete(
            `http://localhost:5000/delete-treks/${trek.trek_id}`
          );
          this.treks = this.treks.filter(
            t => t.trek_id !== trek.trek_id
          );

          alert("Trek deleted successfully.");
        }
        catch (err) {
          console.error(err);
          alert("Unable to delete trek.");
        }
      },
      async markCompleted(trek) {
        if (trek.status === "closed") {
          alert("This trek has already been completed.");
          return;
        }

        const confirmComplete = confirm(
          `Are you sure you want to mark "${trek.name}" as completed?`
        );

        if (!confirmComplete) return;

        try {
          await axios.put(
            `http://localhost:5000/complete-trek/${trek.trek_id}`
          );

          trek.status = "closed";

          alert("Trek marked as completed successfully.");
        }
        catch (err) {
          console.error(err);
          alert("Unable to mark trek as completed.");
        }
      },
      viewUsers(trek) {
        this.$router.push({
          name: "trek-users",
          query: {
            trek_id: trek.trek_id,
            trek_name: trek.name
          }
        });
      }
    },
    async mounted() {
      await this.loadData();
    }
  };
</script>

<template>
  <div class="container py-5">

    <div class="d-flex justify-content-between align-items-center mb-4">
      <div>
        <h2 class="fw-bold text-success mb-1">Manage My Treks</h2>
        <p class="text-muted mb-0">
          View and manage all treks assigned to you.
        </p>
      </div>
    </div>

    <div class="card shadow-sm border-0 mb-4">
      <div class="card-body">

        <div class="row g-3">

          <div class="col-md-5">
            <input
              class="form-control"
              placeholder="Search trek..."
            >
          </div>

          <div class="col-md-3">
            <select class="form-select">
              <option>All Status</option>
              <option>Open</option>
              <option>Closed</option>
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
              <th>Location</th>
              <th>Difficulty</th>
              <th>Duration</th>
              <th>Slots</th>
              <th>Status</th>
              <th>Bookings</th>
              <th class="text-center">Actions</th>
              <th class="text-center">Users</th>
            </tr>
          </thead>

          <tbody>

            <tr v-for="trek in treks" :key="trek.trek_id">

              <td>{{ trek.name }}</td>

              <td>{{ trek.location }}</td>

              <td>
                <span class="badge" :class="{
                  'bg-success': trek.difficulty === 'easy',
                  'bg-warning text-black': trek.difficulty === 'moderate',
                  'bg-danger': trek.difficulty === 'hard'
                }">
                  {{ trek.difficulty }}
                </span>
              </td>

              <td>{{ trek.duration }} Days</td>

              <td>{{ trek.slots }}</td>

              <td>
                <span class="badge" :class="{
                  'bg-primary': trek.status === 'open',
                  'bg-secondary': trek.status === 'closed'
                }">
                  {{ trek.status }}
                </span>
              </td>

              <td>{{ trek.bookings }}</td>

              <td class="text-center">
                <button class="btn btn-sm btn-primary me-2" @click="editTrek(trek)">
                  Edit
                </button>
                <button class="btn btn-sm btn-danger me-2" @click="deleteTrek(trek)">
                  Delete
                </button>
                <button
                  class="btn btn-sm"
                  :class="trek.status === 'closed'
                    ? 'btn-secondary'
                    : 'btn-outline-success'"
                  :disabled="trek.status === 'closed'"
                  @click="markCompleted(trek)"
                >
                  {{ trek.status === "closed" ? "Completed" : "Mark Completed" }}
                </button>
              </td>
              <td>
                <button
                  class="btn btn-sm btn-outline-primary"
                  @click="viewUsers(trek)"
                >
                  Find
                </button>
              </td>
            </tr>

          </tbody>

        </table>

      </div>

    </div>

  </div>
</template>

<style scoped>
.card{
    border-radius:15px;
}

.table th{
    font-weight:600;
}

.form-control:focus,
.form-select:focus{
    border-color:#198754;
    box-shadow:none;
}

.btn{
    border-radius:8px;
}
</style>