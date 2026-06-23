<script setup>
import { ref, onMounted, computed } from 'vue'

const coverStyle = ref('none') // Use ref for cover background
const props = defineProps(['book'])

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

onMounted(() => {
  updateCoverStyle()
  // console.log(props.book)
})

const authorList = computed(() => {
  return props.book.authors?.join(', ') || 'Unknown Author'
})

const price = ref(props.book.price || 0)
const formattedPrice = computed(() => price.value.toFixed(2))

const rating = ref(props.book.average_rating || 0.0)
const roundedRating = computed(() => rating.value.toFixed(1))
</script>

<template>
  <div class="container-fluid">
    <div class="d-flex justify-content-center">
      <div class="book">
        <div class="cover"></div>
        <div class="pages" :style="{ background: coverStyle }">
          <h5>{{ book.name.replace(/\.$/, '') }}</h5>
        </div>
        <div class="spine"></div>
      </div>
    </div>
    <div class="book-details-container">
      <div class="book-component">
        <div class="book-details" style="text-align: left">
          <h6>
            <router-link
              class="link-info"
              :to="{ name: 'book_view', params: { book_id: book.id } }"
              >{{ book.name.replace(/\.$/, '') }}</router-link
            >
          </h6>
          <p>by {{ authorList }}</p>
          <p class="price">₹{{ formattedPrice }}</p>
          <div class="rating">
            <span v-for="n in 5" :key="n" class="star" :class="{ filled: rating >= n }">★</span>
            <span class="rating-value">{{ roundedRating }}/5</span>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
/* .container {
  display: flex;
  justify-content: space-between;
  align-items : flex-start;
} */
.book {
  width: 140px; /* Adjust width as needed */
  height: 215px; /* Adjust height as needed */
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
.book-details-container {
  flex: 1;
  /* Adjust spacing */
}

.book-details {
  background-color: #fff;
  padding: 5px;
  border-radius: 8px;
  box-shadow: 0 2px 4px rgba(0, 0, 0, 0.1);
}

.book-details h3 {
  margin: 0 0 10px;
}

.book-details p {
  margin: 0;
}

.price {
  font-weight: bold;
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
