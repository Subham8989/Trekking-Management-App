<template>
  <div>
    <section class="hero">
      <div class="container">
        <div class="row align-items-center min-vh-75">
          <div class="col-lg-6">
            <span class="badge bg-success-subtle text-success px-3 py-2 mb-3">
              Explore • Trek • Adventure
            </span>

            <h1 class="display-4 fw-bold mb-3">
              Discover Your Next Adventure with
              <span class="text-success">SkyRidge</span>
            </h1>

            <p class="lead text-secondary mb-4">
              Book breathtaking trekking experiences, discover scenic trails,
              connect with experienced guides, and create unforgettable
              memories.
            </p>

            <div class="d-flex flex-wrap gap-3">
              <button class="btn btn-success btn-lg px-4">Explore Treks</button>

              <button class="btn btn-outline-success btn-lg px-4">
                Become a Guide
              </button>
            </div>
          </div>

          <div class="col-lg-6 text-center mt-5 mt-lg-0">
            <img
              src="https://images.unsplash.com/photo-1464822759023-fed622ff2c3b?w=900"
              class="img-fluid rounded-4 shadow"
              alt="Trekking"
            />
          </div>
        </div>
      </div>
    </section>

    <section class="py-5 bg-light">
      <div class="container">
        <div class="text-center mb-5">
          <h2 class="fw-bold">Why Choose SkyRidge?</h2>
          <p class="text-secondary">
            Everything you need for your next trekking adventure.
          </p>
        </div>

        <div class="row g-4">
          <div class="col-md-4">
            <div class="card h-100 border-0 shadow-sm">
              <div class="card-body text-center p-4">
                <div class="feature-icon">🥾</div>
                <h4 class="mt-3">Premium Trails</h4>
                <p class="text-secondary">
                  Explore hundreds of trekking routes ranging from beginner to
                  expert level.
                </p>
              </div>
            </div>
          </div>

          <div class="col-md-4">
            <div class="card h-100 border-0 shadow-sm">
              <div class="card-body text-center p-4">
                <div class="feature-icon">🧭</div>
                <h4 class="mt-3">Certified Guides</h4>
                <p class="text-secondary">
                  Trek confidently with experienced local guides and organized
                  expeditions.
                </p>
              </div>
            </div>
          </div>

          <div class="col-md-4">
            <div class="card h-100 border-0 shadow-sm">
              <div class="card-body text-center p-4">
                <div class="feature-icon">🏕️</div>
                <h4 class="mt-3">Easy Booking</h4>
                <p class="text-secondary">
                  Book treks, camps, and adventure packages with just a few
                  clicks.
                </p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section class="py-5">
      <div class="container">
        <div class="text-center mb-5">
          <h2 class="fw-bold">Popular Destinations</h2>
        </div>

        <div class="row g-4">
          <div class="col-md-4">
            <div class="card shadow-sm border-0">
              <img
                src="https://images.unsplash.com/photo-1500530855697-b586d89ba3ee?w=700"
                class="card-img-top"
              />
              <div class="card-body">
                <h5 class="fw-bold">Himalayas</h5>
                <p class="text-secondary">
                  Snow-capped peaks and breathtaking landscapes.
                </p>
              </div>
            </div>
          </div>

          <div class="col-md-4">
            <div class="card shadow-sm border-0">
              <img
                src="https://images.unsplash.com/photo-1506744038136-46273834b3fb?w=700"
                class="card-img-top"
              />
              <div class="card-body">
                <h5 class="fw-bold">Western Ghats</h5>
                <p class="text-secondary">
                  Lush forests, waterfalls, and scenic mountain trails.
                </p>
              </div>
            </div>
          </div>

          <div class="col-md-4">
            <div class="card shadow-sm border-0">
              <img
                src="https://images.unsplash.com/photo-1470770841072-f978cf4d019e?w=700"
                class="card-img-top"
              />
              <div class="card-body">
                <h5 class="fw-bold">Sandakphu</h5>
                <p class="text-secondary">
                  Witness four of the world's tallest peaks in one trek.
                </p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </section>

    <section class="bg-success text-white py-5">
      <div class="container text-center">
        <h2 class="fw-bold mb-3">Ready for Your Next Adventure?</h2>

        <p class="lead mb-4">
          Join thousands of trekkers discovering incredible destinations with
          SkyRidge.
        </p>

        <button class="btn btn-light btn-lg px-5">Start Exploring</button>
      </div>
    </section>
  </div>
</template>

<style scoped>
.hero {
  background: #f8f9fa;
  padding: 80px 0;
}

.min-vh-75 {
  min-height: 75vh;
}

.feature-icon {
  font-size: 3rem;
}

.card {
  transition: 0.3s;
}

.card:hover {
  transform: translateY(-8px);
}

.card-img-top {
  height: 230px;
  object-fit: cover;
}

.btn {
  border-radius: 10px;
}
</style>
