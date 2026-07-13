<script>
  import axios from 'axios';
  import { useAuthStore } from '@/stores/auth';
  export default {
    data() {
      return {
        treks: [],
        alloted_treks: [],
        auth: useAuthStore(),
        key: import.meta.env.VITE_UNSPLASH_API_KEY,
        query: "mountains"
      }
    },
    methods: {
      async loadTreks() {
        const res = await axios.get("http://localhost:5000/get-treks");
        this.treks = res.data;

        for (const trek of this.treks) {
          trek.image = await this.loadImage(trek.location);
        }
      },
      async checkTreks() {
        const username = this.auth.username;
        const res = await axios.get(`http://localhost:5000/get-treks-by-username/${username}`);
        this.alloted_treks = res.data;
      },
      async loadImage(query) {
        const res = await axios.get(
          `https://api.unsplash.com/search/photos`,
          {
            params: {
              query,
              client_id: this.key,
              per_page: 1,
            }
          }
        );

        if (res.data.results.length > 0) {
          return res.data.results[0].urls.regular;
        }

        return "https://via.placeholder.com/800x500";
      }
    },
    async mounted() {
      await this.loadTreks();
      await this.checkTreks();
    }
  };
</script>

<template>
  <div class="container py-5">
    <div class="row justify-content-center">
      <div class="col-lg-10">

        <div class="text-center mb-5">
          <h2 class="fw-bold text-success">Book Your Trek</h2>
          <p class="text-muted">
            Select your preferred trek and reserve your adventure.
          </p>
        </div>

        <div class="row g-4">

          <div
            v-for="trek in treks"
            :key="trek.id"
            class="col-md-6 col-xl-4"
          >
            <div class="card h-100 shadow-sm border-0">

              <img
                :src="trek.image"
                class="card-img-top"
                alt="Trek"
              >

              <div class="card-body d-flex flex-column">

                <h5 class="fw-bold">
                  {{ trek.name }}
                </h5>

                <p class="text-muted mb-3">
                  📍 {{ trek.location }}
                </p>

                <div class="mb-2">
                  <span
                    class="badge"
                    :class="{
                      'bg-success': trek.difficulty === 'easy',
                      'bg-warning text-dark': trek.difficulty === 'moderate',
                      'bg-danger': trek.difficulty === 'hard'
                    }"
                  >
                    {{ trek.difficulty }}
                  </span>

                  <span
                    class="badge ms-2"
                    :class="{
                      'bg-primary': trek.status === 'open',
                      'bg-secondary': trek.status === 'closed'
                    }"
                  >
                    {{ trek.status }}
                  </span>
                </div>

                <ul class="list-group list-group-flush my-3">
                  <li class="list-group-item px-0">
                    <strong>Duration:</strong>
                    {{ trek.duration }} Days
                  </li>

                  <li class="list-group-item px-0">
                    <strong>Available Slots:</strong>
                    {{ trek.slots }}
                  </li>

                  <li class="list-group-item px-0">
                    <strong>Guide:</strong>
                    {{ trek.staff_name }}
                  </li>
                </ul>

                <RouterLink
                  class="btn btn-success mt-auto"
                  v-if="trek.status === 'open' && trek.slots !== 0 && !alloted_treks.includes(trek.id)"
                  :to="{ 
                    'name': 'booking-confirmation',
                    'query': {
                      'id': trek.id,
                      'image': trek.image,
                      'name': trek.name,
                      'location': trek.location,
                      'difficulty': trek.difficulty,
                      'status': trek.status,
                      'duration': trek.duration,
                      'slots': trek.slots,
                      'staff_name': trek.staff_name,
                    }
                  }"
                >
                  Book Now
                </RouterLink>
                <button class="btn btn-success mt-auto" disabled v-else-if="alloted_treks.includes(trek.id)">Already Booked</button>
                <button class="btn btn-secondary mt-auto" disabled v-else>Unavailable</button>
              </div>
            </div>
          </div>

        </div>

      </div>
    </div>
  </div>
</template>

<style scoped>
.card {
  border-radius: 15px;
  transition: 0.25s;
}

.card:hover {
  transform: translateY(-6px);
}

.card-img-top {
  height: 220px;
  object-fit: cover;
}

.btn {
  border-radius: 10px;
}

.list-group-item {
  border: none;
  padding-left: 0;
  padding-right: 0;
}
</style>