  <template>
    <div class="error-page">
      <div class="container">
        <div class="row justify-content-center align-items-center min-vh-100">
          <div class="col-lg-6 text-center">
            <h1 class="display-1 fw-bold text-success">{{ code }}</h1>

            <h2 class="fw-bold mb-3">{{ title }}</h2>

            <p class="text-secondary mb-4">
              {{ message }}
            </p>

            <div class="d-flex justify-content-center gap-3">
              <RouterLink
                :to="{ name: 'home' }"
                class="btn btn-success px-4"
              >
                Go Home
              </RouterLink>

              <button
                class="btn btn-outline-success px-4"
                @click="$router.back()"
              >
                Go Back
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>
  </template>

  <script>
  export default {
    name: "ErrorPage",

    props: {
      code: {
        type: [Number, String],
        default: 404,
      },

      title: {
        type: String,
        default: "Page Not Found",
      },

      message: {
        type: String,
        default: "The page you're looking for doesn't exist or may have been moved.",
      },
    },
  };
  </script>

  <style scoped>
  .error-page {
    min-height: 100vh;
    background: linear-gradient(to bottom, #f8f9fa, #ffffff);
  }

  .display-1 {
    font-size: 8rem;
  }

  .btn {
    border-radius: 10px;
    min-width: 140px;
  }

  @media (max-width: 768px) {
    .display-1 {
      font-size: 5rem;
    }

    .btn {
      width: 100%;
    }

    .d-flex {
      flex-direction: column;
    }
  }
  </style>