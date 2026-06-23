<script setup>
import { ref, computed, onMounted, watch } from 'vue'
import { useUserLibraryStore } from '@/stores/user_library.store'
import { useRoute } from 'vue-router'
import { useAuthStore } from '@/stores/auth.store'

const route = useRoute()
const userLibraryStore = useUserLibraryStore()
const authStore = useAuthStore()
const book = ref()
const book_id = ref(route.params.book_id)
onMounted(() => {
  userLibraryStore.getBookToReadNow(authStore.user.id, book_id.value).then((data) => {
    console.log(data)
    book.value = data
  })
})

const pageLength = 1800 // Adjust as needed

const totalPages = computed(() => Math.ceil(book.value.file.length / pageLength))

const currentPage = ref(0)
const pickedPage = defineModel()

const pages = computed(() => {
  const pageContents = []
  for (let i = 0; i < totalPages.value; i++) {
    const start = i * pageLength
    const end = start + pageLength
    pageContents.push(book.value.file.substring(start, end))
  }
  return pageContents
})

function nextPage() {
  if (currentPage.value < totalPages.value - 1) {
    currentPage.value += 2
  }
}

function prevPage() {
  if (currentPage.value > 0) {
    currentPage.value -= 2
  }
}

watch(pickedPage, (newPage) => {
  if (newPage <= totalPages.value) {
    currentPage.value = newPage
  }
})
</script>

<template>
  <div style="display: flex; align-items: center" v-if="book">
    <button class="btn btn-primary btn-sm rounded-pill m-2" type="button">
      <router-link
        style="text-decoration: none; color: inherit"
        class="text-dark-emphasis"
        to="/my_library"
        >Back to library</router-link
      >
    </button>
    <div style="margin-left: 35%">
      <h5>{{ book.name }}</h5>
    </div>
    <div style="margin-left: 10%">
      <span>Total pages : {{ totalPages }}</span>
    </div>
    <div class="ms-auto">
      <label for="numberPicker">Jump to page</label>
      <input type="number" v-model="pickedPage" id="numberPicker" min="0" :max="totalPages" />
      <br />
    </div>
  </div>

  <div class="book" v-if="book">
    <div class="vh-100" v-if="currentPage == 0">
      <h1 class="display-1">{{ book.name }}</h1>
      <h2 class="display-5">by {{ book.authors.join(' and ') }}</h2>
      <hr />
      <h5>{{ book.description }}</h5>
    </div>
    <div class="left-page vh-100" v-if="currentPage > 0">
      <div class="page-content" v-html="pages[currentPage - 1]"></div>
      <hr />
      {{ currentPage - 1 }}
    </div>
    <div class="right-page vh-100" v-if="currentPage < totalPages - 1 && currentPage != 0">
      <div class="page-content" v-html="pages[currentPage]"></div>
      <hr />
      {{ currentPage }}
    </div>
    <div class="navigation">
      <button @click="prevPage" :disabled="currentPage === 0">Previous</button>
      <button @click="nextPage" :disabled="currentPage === totalPages - 1">Next</button>
    </div>
  </div>
</template>

<style scoped>
.book {
  display: flex;
  justify-content: space-between;
  border: 1px solid #ccc;
  padding: 20px;
}

.left-page,
.right-page {
  flex: 1;
  border: 1px solid #ccc;
  padding: 20px;
  background-color: #f9f9f9;
  box-shadow: 2px 2px 5px rgba(0, 0, 0, 0.1);
}

.left-page {
  border-radius: 10px 0 0 10px;
}

.right-page {
  border-radius: 0 10px 10px 0;
  margin-right: 10px;
}

.navigation {
  margin-top: 20px;
}

button {
  /* margin-right: 10px;
    margin-left: 10px; */
  margin: auto;
}
</style>
