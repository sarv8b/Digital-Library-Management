<script setup>
import BookComponent from '@/components/BookComponent.vue'
import { useBookStore } from '@/stores/books.store'
import { onMounted, ref } from 'vue'

const bookStore = useBookStore()
const trendingBooks = ref()
const bestSellerBooks = ref()
const topRatedBooks = ref()
const newReleaseBooks = ref()

onMounted(() => {
  getData()
})
function getData() {
  bookStore.getBooksbyCategoryName('trending').then((data) => {
    trendingBooks.value = data.books
  })
  bookStore.getBooksbyCategoryName('bestsellers').then((data) => {
    bestSellerBooks.value = data.books
  })
  bookStore.getBooksbyCategoryName('top_rated').then((data) => {
    topRatedBooks.value = data.books
  })
  bookStore.getBooksbyCategoryName('new_releases').then((data) => {
    newReleaseBooks.value = data.books
  })
}
</script>

<template>
  <div class="container-fluid">
    <div class="p-4 mb-4 bg-body-tertiary rounded-3">
      <div class="container-fluid py-3">
        <h1 class="display-3 fw-bold">Keep reading</h1>
        <h2 class="display-6">On the go, anywhere...</h2>
        <p class="col-md-8 fs-4">
          Never stop reading because S-Library brings you a vast array of e-books from a variety of
          genres.
        </p>
        <button
          @click="$router.push('/books/advanced_search')"
          class="btn btn-primary btn-lg"
          type="button"
        >
          Search S-library
        </button>
      </div>
    </div>

    <br />
    <!-- <button type="button" @click="handleClick" class="btn btn-primary">Primary</button> -->
    <h3 class="container-fluid">Trending on S-Library</h3>
    <hr />
    <div class="row mb-3 text-center container-fluid">
      <div v-for="book in trendingBooks" :key="book.id" class="col-md-4 col-lg-2 col-sm-6">
        <BookComponent :book="book" />
      </div>
      <div class="col d-flex flex-row-reverse">
        <router-link to="/categories/trending">View more>></router-link>
      </div>
    </div>
    <br />
    <h3 class="container-fluid">Best Sellers</h3>
    <hr />
    <div class="row mb-3 text-center container-fluid">
      <div v-for="book in bestSellerBooks" :key="book.id" class="col-md-4 col-lg-2 col-sm-6">
        <BookComponent :book="book" />
      </div>
      <div class="col d-flex flex-row-reverse">
        <router-link to="/categories/bestsellers">View more>></router-link>
      </div>
    </div>
    <br />
    <h3 class="container-fluid">Top Rated</h3>
    <hr />
    <div class="row mb-3 text-center container-fluid">
      <div v-for="book in topRatedBooks" :key="book.id" class="col-md-4 col-lg-2 col-sm-6">
        <BookComponent :book="book" />
      </div>
      <div class="col d-flex flex-row-reverse">
        <router-link to="/categories/top_rated">View more>></router-link>
      </div>
    </div>
    <br />
    <h3 class="container-fluid">New Releases</h3>
    <hr />
    <div class="row mb-3 text-center container-fluid">
      <div v-for="book in newReleaseBooks" :key="book.id" class="col-md-4 col-lg-2 col-sm-6">
        <BookComponent :book="book" />
      </div>
      <div class="col d-flex flex-row-reverse">
        <router-link to="/categories/new_releases">View more>></router-link>
      </div>
    </div>
    <br />
  </div>
</template>
