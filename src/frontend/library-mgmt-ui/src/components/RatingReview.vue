<script setup>
const props = defineProps(['rr'])

// const username = ref('John Doe')
// const reviewDate = ref('2024-04-21')
// const reviewText = ref('This product is amazing! I highly recommend it.')
// const rating = ref(4)

const starCount = 5

function getStars() {
  const stars = []
  for (let i = 0; i < starCount; i++) {
    stars.push(i <= props.rr.rating)
  }
  return stars
}
</script>

<template>
  <div class="review-card">
    <div class="review-header">
      <span class="reviewer-name">{{ rr.user_name }}</span>
      <span class="review-date">{{ rr.created_on }}</span>
    </div>
    <div class="review-body">
      <p class="review-text">{{ rr.review }}</p>
      <div class="review-rating">
        <span v-for="n in starCount" :key="n" class="rating-star" :class="{ filled: getStars()[n] }"
          >★</span
        >
      </div>
    </div>
  </div>
</template>

<style scoped>
.review-card {
  background-color: #f5f5f5;
  border-radius: 4px;
  padding: 16px;
  margin-bottom: 16px;
}

.review-header {
  display: flex;
  justify-content: space-between;
  margin-bottom: 8px;
}

.reviewer-name {
  font-weight: bold;
}

.review-date {
  color: #aaa;
}

.review-body {
  line-height: 1.5;
}

.review-rating {
  display: flex;
}

.rating-star {
  font-size: 20px;
  color: #ab9f6f;
  margin-right: 4px;
  cursor: default;
}

.rating-star.filled {
  color: gold;
}
</style>
