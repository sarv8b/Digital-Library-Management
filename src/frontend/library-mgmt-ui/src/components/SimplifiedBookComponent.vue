<script setup>
import { ref, onMounted } from 'vue'

const coverStyle = ref('none') // Use ref for cover background
defineProps(['book'])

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

// const authorList = computed(() => {
//   return props.book.authors?.join(', ') || 'Unknown Author'
// })
function formatDate(dateString) {
  // Create a Date object from the string
  const date = new Date(dateString)

  // Get hours (12-hour format), minutes, AM/PM indicator, month, day, and year
  const hours = date.getHours() % 12 || 12
  const minutes = date.getMinutes().toString().padStart(2, '0')
  const ampm = date.getHours() >= 12 ? 'pm' : 'am'
  const month = date.toLocaleString('default', { month: 'short' })
  const day = date.getDate()
  const year = date.getFullYear()

  // Format the date string
  return `${hours}:${minutes} ${ampm} on ${day} ${month}, ${year}`
}
// function isDatetimeBetween(startDatetime, endDatetime) {
//   // Convert strings to Date objects
//   const datetime = new Date()
//   const start = new Date(startDatetime)
//   const end = new Date(endDatetime)

//   // const datetimeGMT = new Date(datetime.toLocaleString("en-US", {timeZone: "GMT"}));
//   const startGMT = new Date(start.toLocaleString('en-US', { timeZone: 'GMT' }))
//   const endGMT = new Date(end.toLocaleString('en-US', { timeZone: 'GMT' }))

//   // Check if current datetime is between start and end in GMT timezone
//   return datetime >= startGMT && datetime <= endGMT
// }
</script>

<template>
  <div class="container-fluid">
    <div class="d-flex justify-content-center">
      <div class="book">
        <div class="cover"></div>
        <div class="pages" :style="{ background: coverStyle }"></div>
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
          <button
            type="button"
            @click="$router.push(`/book/read/${book.id}`)"
            class="btn btn-primary btn-sm rounded-pill px-3"
          >
            Read Now
          </button>
          <p style="color: orange">Last read : {{ formatDate(book.last_touched) }}</p>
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
  width: 70px; /* Adjust width as needed */
  height: 105px; /* Adjust height as needed */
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
