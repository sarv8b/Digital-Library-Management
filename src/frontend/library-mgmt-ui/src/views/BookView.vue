<template>
  <div v-if="book">
    <!-- First row -->
    <div class="row">
      <div class="col-lg-3 col-md-3">
        <div class="container">
          <div class="d-flex justify-content-center">
            <div class="book">
              <div class="cover"></div>
              <div class="pages" :style="{ background: coverStyle }">
                <h5>{{ book.name.replace(/\.$/, '') }}</h5>
              </div>
              <div class="spine"></div>
            </div>
          </div>
          <!-- Content for container 1 -->
        </div>
      </div>
      <div class="col-lg-6 col-md-6">
        <div class="container-fluid">
          <h3 class="display-6 mt-3">{{ book.name.replace(/\.$/, '') }}</h3>
          <p>
            by <span style="color: blueviolet">{{ authorList }}</span>
          </p>
          <div class="rating mt-0">
            <span v-for="n in 5" :key="n" class="star" :class="{ filled: rating >= n }">★</span>
            <span class="rating-value">{{ roundedRating }}/5</span>
            <span class="ms-3" style="color: darksalmon"
              >{{ book.rating_reviews.length }} reviews</span
            >
          </div>
          <hr />
          <p>{{ book.description }}</p>
          <p>
            Here, avid readers can lose themselves in a boundless ocean of stories. From classic
            tales to cutting-edge science fiction, Whether you prefer the gentle turn of a physical
            page or the convenience of an e-reader.
          </p>
          <p>
            Within the warm glow of Evernight Library, endless rows of digital shelves stretch
            towards the high ceiling. Sunlight streams through stained glass windows.
          </p>
          <hr />
          <div class="container mb-4">
            <div class="row">
              <table>
                <tr>
                  <th class="col"><strong>Language</strong></th>
                  <th class="col"><strong>Publication Date</strong></th>
                </tr>
                <tr>
                  <td class="col">{{ book.language }}</td>
                  <td class="col">{{ formatDate(book.publication_date) }}</td>
                </tr>
              </table>
            </div>
          </div>

          <!-- Content for container 2 -->
        </div>
      </div>
      <div class="col-lg-3 col-md-3">
        <div class="container">
          <div class="container border border-5 mt-4">
            <h6 class="mt-3">You can get access for upto 5 books</h6>
            <div class="d-grid gap-2 col-12 mb-4 mx-auto">
              <button
                data-bs-toggle="modal"
                data-bs-target="#AccessModal"
                class="btn btn-primary"
                type="button"
              >
                Get Access for free
              </button>
            </div>
            <h4 class="mt-3" style="color: royalblue">Go Premium</h4>
            <p style="color: lightseagreen">
              Get unlimited access to all the e-books in S-Library with our premium subscription
            </p>
            <div class="container mx-auto mb-2 border border-2">
              <span>Price :</span>
              <div class="display-6">₹{{ formattedPrice }}</div>
            </div>
            <div class="d-grid gap-2 col-12 mb-2 mx-auto">
              <button
                class="btn btn-warning rounded-pill"
                data-bs-toggle="modal"
                data-bs-target="#BuyModal"
                type="button"
              >
                Buy Now
              </button>
              <p style="color: goldenrod">You can buy the book to get full access</p>
            </div>
          </div>
          <!-- Content for container 3 -->
        </div>
      </div>
    </div>
    <hr />
    <!-- Second row -->
    <div class="row">
      <div class="col-md-12">
        <div class="container" id="rr">
          <div class="d-flex align-items-center">
            <div class="display-6 mb-3">Ratings and Reviews</div>
            <span class="ms-3" style="color: darksalmon"
              >{{ book.rating_reviews.length }} reviews</span
            >
          </div>

          <div v-for="(rating, index) in book.rating_reviews" :key="index">
            <RatingReview :rr="rating"></RatingReview>
          </div>
          <!-- Content for container 4 -->
        </div>
      </div>
    </div>
  </div>
  <div v-else class="d-flex justify-content-center">
    <div class="spinner-border" role="status">
      <span class="visually-hidden">Loading...</span>
    </div>
  </div>

  <!--Buy Modal -->
  <div
    class="modal fade"
    id="BuyModal"
    tabindex="-1"
    aria-labelledby="BuyModalLabel"
    aria-hidden="true"
  >
    <div class="modal-dialog">
      <div class="modal-content">
        <div class="modal-header">
          <h1 class="modal-title fs-5" id="BuyModalLabel">Book Purchase Confirmation</h1>
          <button
            type="button"
            class="btn-close"
            data-bs-dismiss="modal"
            aria-label="Close"
          ></button>
        </div>
        <div class="modal-body">Are you sure you want to purchase this book?</div>
        <div class="modal-footer">
          <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">Close</button>
          <button
            @click="getBookOwnership"
            type="button"
            class="btn btn-warning"
            data-bs-dismiss="modal"
          >
            Buy Now
          </button>
        </div>
      </div>
    </div>
  </div>

  <!--Access Modal -->
  <div
    class="modal fade"
    id="AccessModal"
    tabindex="-1"
    aria-labelledby="AccessModalLabel"
    aria-hidden="true"
  >
    <div class="modal-dialog">
      <div class="modal-content">
        <div class="modal-header">
          <h1 class="modal-title fs-5" id="AccessModalLabel">Book Access Request Confirmation</h1>
          <button
            type="button"
            class="btn-close"
            data-bs-dismiss="modal"
            aria-label="Close"
          ></button>
        </div>
        <div class="modal-body">Are you sure you want to request access to this book?</div>
        <div class="modal-footer">
          <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">Close</button>
          <button
            @click="getBookAccess"
            type="button"
            class="btn btn-primary"
            data-bs-dismiss="modal"
          >
            Get Access
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import RatingReview from '@/components/RatingReview.vue'
import { useAlertStore } from '@/stores/alert.store'
import { useAuthStore } from '@/stores/auth.store'
import { useBookStore } from '@/stores/books.store'
import { onMounted, ref, computed } from 'vue'
import { useRoute } from 'vue-router'

const route = useRoute()
const book_id = ref(route.params.book_id)
const coverStyle = ref('none') // Use ref for cover background
const book = ref()
const bookStore = useBookStore()
const authStore = useAuthStore()
const alertStore = useAlertStore()
const rating = ref()
const roundedRating = computed(() => rating.value.toFixed(1))
const price = ref()
const formattedPrice = computed(() => price.value.toFixed(2))

onMounted(() => {
  updateCoverStyle()
  bookStore.getBookById(book_id.value).then((data) => {
    book.value = data
    rating.value = book.value.average_rating || 0.0
    price.value = book.value.price || 0
  })
})

const authorList = computed(() => {
  return book.value.authors?.join(', ') || 'Unknown Author'
})

function generateRandomColor() {
  const letters = '0123456789ABCDEF'
  let color = '#'
  for (let i = 0; i < 6; i++) {
    color += letters[Math.floor(Math.random() * 16)]
  }
  return color
}

function generateRandomGradientDirection() {
  return Math.floor(Math.random() * 360) + 'deg'
}

function updateCoverStyle() {
  const color1 = generateRandomColor()
  const color2 = generateRandomColor()
  const direction = generateRandomGradientDirection()
  coverStyle.value = `linear-gradient(${direction}, ${color1}, ${color2})`
}

function formatDate(dateString) {
  const months = [
    'Jan',
    'Feb',
    'Mar',
    'Apr',
    'May',
    'Jun',
    'Jul',
    'Aug',
    'Sep',
    'Oct',
    'Nov',
    'Dec'
  ]

  const date = new Date(dateString)
  const day = date.getDate() // Add leading zero if necessary
  const month = months[date.getMonth()]
  const year = date.getFullYear()

  return `${month} ${day}, ${year}`
}

function getBookAccess() {
  bookStore.getAccessToBook(book_id.value, authStore.user.id).then((data) => {
    alertStore.success(data.message)
  })
}
function getBookOwnership() {
  bookStore.buyBook(book_id.value, authStore.user.id).then((data) => {
    alertStore.success(data.message)
  })
}
</script>

<style scoped>
/* Custom styling can be added here if needed */
.book {
  width: 200px; /* Adjust width as needed */
  height: 300px; /* Adjust height as needed */
  perspective: 800px; /* Adjust perspective for depth */
  margin: 20px;
  transform-style: preserve-3d;
  /* position: relative; */
}

.book .cover {
  position: absolute;
  width: 100%;
  height: 100%;
  background: none; /* Removed as style is set dynamically */
}

.book .pages {
  position: absolute;
  width: calc(100% - 4px); /* Account for border */
  height: calc(100% - 4px);
  background-color: #fff; /* Change for page color */
  box-shadow: -3px 3px 5px rgba(0, 0, 0, 0.2); /* Add inner shadow */
  transform: translateZ(-100%); /* Position pages behind cover */

  display: flex;
  justify-content: center;
  align-content: center;
  flex-direction: column;
  text-align: center;
}

.book .spine {
  position: absolute;
  width: 4px; /* Adjust spine width */
  height: 100%;
  background-color: #bbb; /* Change for spine color */
  right: 0; /* Position spine on right edge */
  transform: translateZ(-50%); /* Align spine in center */
}

.rating {
  display: flex;
  align-items: center;
}

.star {
  color: #ab9f6f; /* gold */
}

.star.filled {
  color: #ffdd00; /* darker gold */
}

.rating-value {
  margin-left: 5px;
  color: #888;
  font-size: 0.9rem;
}
</style>
