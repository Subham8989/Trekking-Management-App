<script>
import axios from 'axios';

  export default {
    data() {
      return {
        treks: []
      }
    },
    methods: {
      async loadTrek() {
        try {
          const res = await axios.get("http://localhost:5000/get-treks");
          this.treks = res.data;
        } catch(error) {
          console.error(error);
        }
      },
      async deleteTrek(id) {
        const res = await axios.delete(`http://localhost:5000/delete-treks/${id}`);
        console.log(res.data.message);
        await this.loadTrek();
      },
      async editTrek(trek) {
        this.$router.push({
          name: "edit-treks-for-admins",
          query: {
            id: trek.id,
            name: trek.name,
            location: trek.location,
            difficulty: trek.difficulty,
            duration: trek.duration,
            slots: trek.slots,
            status: trek.status,
            staff_username: trek.staff_username,
          },
        });
      }
    },
    async mounted() {
      await this.loadTrek()
    }
  };
</script>

<template>
  <div class="container py-5">
    <div class="d-flex justify-content-between align-items-center mb-4">
      <div>
        <h2 class="fw-bold text-success mb-1">All Treks</h2>
        <p class="text-muted mb-0">
          Explore and manage all trekking adventures.
        </p>
      </div>

      <RouterLink
        :to="{ name: 'trek-registration' }"
        class="btn btn-success"
      >
        + Create Trek
      </RouterLink>
    </div>

    <div class="card shadow-sm border-0 mb-4">
      <div class="card-body">
        <div class="row g-3">
          <div class="col-md-4">
            <input
              type="text"
              class="form-control"
              placeholder="Search by trek name..."
            />
          </div>

          <div class="col-md-3">
            <select class="form-select">
              <option>All Difficulties</option>
              <option>Easy</option>
              <option>Moderate</option>
              <option>Hard</option>
            </select>
          </div>

          <div class="col-md-3">
            <select class="form-select">
              <option>All Status</option>
              <option>Open</option>
              <option>Closed</option>
              <option>Cancelled</option>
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
              <th>Location</th>
              <th>Difficulty</th>
              <th>Duration</th>
              <th>Slots</th>
              <th>Status</th>
              <th>Guide</th>
              <th class="text-center">Actions</th>
            </tr>
          </thead>

          <tbody>
            <tr v-for="trek in this.treks" :key="trek.id">
              <td>{{ trek.name }}</td>
              <td>{{ trek.location }}</td>
              <td >
                <span
                  class="badge"
                  :class="{
                    'bg-success': trek.difficulty === 'easy',
                    'bg-warning': trek.difficulty === 'moderate',
                    'bg-danger': trek.difficulty === 'hard'
                  }"
                >
                  {{ trek.difficulty }}
                </span>
              </td>
              <td>{{ trek.duration }}</td>
              <td>{{ trek.slots }}</td>
              <td>
                <span class="badge" :class="{
                  'bg-primary': trek.status === 'open',
                  'bg-secondary': trek.status === 'closed'
                }">{{ trek.status }}</span>
              </td>
              <td>{{ trek.staff_name }}</td>
              <td class="text-center">
                <button class="btn btn-sm btn-primary me-2" @click="editTrek(trek)">Edit</button>
                <button class="btn btn-sm btn-danger" @click="deleteTrek(trek.id)">
                  Delete
                </button>
              </td>
            </tr>

            <tr v-if="false">
              <td colspan="8" class="text-center py-5 text-muted">
                No treks found.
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