<script setup>
import BookComponent from '@/components/BookComponent.vue'
import { useAlertStore } from '@/stores/alert.store'
import { useBookStore } from '@/stores/books.store'
import { ref, computed, watch, onBeforeMount } from 'vue'
import { useRoute } from 'vue-router'

const route = useRoute()

const categoryToDisplay = ref()
const categoryDescription = ref()
const bookStore = useBookStore()
const alertStore = useAlertStore()
const bookData = ref()
const page = ref(1)
const per_page = ref(16)
const totalResults = ref()
const totalPages = computed(() => Math.ceil(totalResults.value / per_page.value))

const category_name_id = ref(route.params.category_name_id)

onBeforeMount(() => {
  getData()
})
// onBeforeUpdate(() => {
//   getData()
// })
watch(page, () => {
  getData()
})
function getData() {
  if (!isNaN(category_name_id.value)) {
    bookStore.getBooksbyGenreId(category_name_id.value, page.value, per_page.value).then((data) => {
      bookData.value = data?.books
      totalResults.value = data?.total
    })

    bookStore.getGenrebyId(category_name_id.value).then((data) => {
      categoryToDisplay.value = data.name
      categoryDescription.value = data.description
    })
  } else {
    switch (category_name_id.value) {
      case 'trending':
        categoryToDisplay.value = 'Trending'
        bookStore
          .getBooksbyCategoryName(category_name_id.value, page.value, per_page.value)
          .then((data) => {
            bookData.value = data.books
            totalResults.value = data.total
          })
        break
      case 'bestsellers':
        categoryToDisplay.value = 'Best Sellers'
        bookStore
          .getBooksbyCategoryName(category_name_id.value, page.value, per_page.value)
          .then((data) => {
            bookData.value = data.books
            totalResults.value = data.total
          })
        break
      case 'top_rated':
        categoryToDisplay.value = 'Top Rated'
        bookStore
          .getBooksbyCategoryName(category_name_id.value, page.value, per_page.value)
          .then((data) => {
            bookData.value = data.books
            totalResults.value = data.total
          })
        break
      case 'new_releases':
        categoryToDisplay.value = 'New Releases'
        bookStore
          .getBooksbyCategoryName(category_name_id.value, page.value, per_page.value)
          .then((data) => {
            bookData.value = data.books
            totalResults.value = data.total
          })
        break
      default:
        categoryToDisplay.value = 'Not Found'
        alertStore.error('The requested page not found')
    }
  }
}
const totalPagesArray = computed(() => {
  const pages = []
  for (let i = 1; i <= totalPages.value; i++) {
    pages.push(i)
  }
  return pages
})
function goToPage(page_no) {
  if (page_no >= 1 && page_no <= totalPages.value) {
    page.value = page_no
  }
}

function nextPage() {
  if (page.value < totalPages.value) {
    page.value++
  }
}

function prevPage() {
  if (page.value > 1) {
    page.value--
  }
}
</script>
<template>
  <div class="container-fluid">
    <div class="display-1">
      {{ categoryToDisplay }}
    </div>
    <blockquote class="blockquote">
      <p>{{ categoryDescription }}</p>
    </blockquote>
    <hr />
    <div class="container-fluid">
      <nav aria-label="Page navigation example">
        <ul class="pagination justify-content-center">
          <li class="page-item" :class="{ disabled: page === 1 }">
            <a class="page-link" href="#" @click.prevent="prevPage">Previous</a>
          </li>
          <li
            v-for="page_no in totalPagesArray"
            :key="page_no"
            class="page-item"
            :class="{ active: page_no === page }"
          >
            <a class="page-link" href="#" @click.prevent="goToPage(page_no)">{{ page_no }}</a>
          </li>
          <li class="page-item" :class="{ disabled: page === totalPages }">
            <a class="page-link" href="#" @click.prevent="nextPage">Next</a>
          </li>
        </ul>
      </nav>
      <div class="row mb-3 text-center">
        <div v-for="(book, index) in bookData" :key="index" class="col-md-3 col-sm-6">
          <BookComponent :book="book" />
        </div>
      </div>
      <nav aria-label="Page navigation example">
        <ul class="pagination justify-content-center">
          <li class="page-item" :class="{ disabled: page === 1 }">
            <a class="page-link" href="#" @click.prevent="prevPage">Previous</a>
          </li>
          <li
            v-for="page_no in totalPagesArray"
            :key="page_no"
            class="page-item"
            :class="{ active: page_no === page }"
          >
            <a class="page-link" href="#" @click.prevent="goToPage(page_no)">{{ page_no }}</a>
          </li>
          <li class="page-item" :class="{ disabled: page === totalPages }">
            <a class="page-link" href="#" @click.prevent="nextPage">Next</a>
          </li>
        </ul>
      </nav>
    </div>
  </div>
</template>

<style scoped></style>
