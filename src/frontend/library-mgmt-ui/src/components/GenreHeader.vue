<template>
  <!-- Navbar 2 -->
  <nav class="navbar navbar-expand-lg" style="background-color: #e3f2fd">
    <div class="container-fluid">
      <button
        class="navbar-toggler"
        type="button"
        data-bs-toggle="collapse"
        data-bs-target="#navbarNav"
        aria-controls="navbarNav"
        aria-expanded="false"
        aria-label="Toggle navigation"
      >
        <span class="navbar-toggler-icon"></span>
      </button>
      <div class="collapse navbar-collapse justify-content-center" id="navbarNav">
        <ul class="navbar-nav nav-underline">
          <li class="nav-item" v-for="genre in visibleGenres" :key="genre.id">
            <!-- <routerlink :to class="nav-link">{{ genre.name }}</routerlink> -->
            <router-link
              @vue:updated="router.go()"
              class="nav-link"
              :to="{ name: 'category_page', params: { category_name_id: genre.id } }"
              >{{ genre.name }}</router-link
            >
          </li>
          <li class="nav-item dropdown">
            <a
              class="nav-link dropdown-toggle"
              href="#"
              id="navbarDropdown"
              role="button"
              data-bs-toggle="dropdown"
              aria-expanded="false"
              v-if="hiddenGenres.length > 0"
            >
              More Genres
            </a>
            <ul class="dropdown-menu" aria-labelledby="navbarDropdown">
              <li v-for="genre in hiddenGenres" :key="genre.id">
                <router-link
                  @vue:updated="router.go()"
                  class="dropdown-item"
                  :to="{ name: 'category_page', params: { category_name_id: genre.id } }"
                  >{{ genre.name }}</router-link
                >
              </li>
            </ul>
          </li>
        </ul>
      </div>
    </div>
  </nav>
</template>

<script setup>
import { onBeforeMount, ref, computed } from 'vue'
import { useBookStore } from '@/stores/books.store.js'
import { router } from '@/router/index'

const booksStore = useBookStore()
const genresByPopularity = ref([])

onBeforeMount(() => {
  booksStore.getAllGenresByPopularity().then((data) => {
    genresByPopularity.value = data
  })
})

const visibleGenres = computed(() => genresByPopularity.value.slice(0, 12))
const hiddenGenres = computed(() => genresByPopularity.value.slice(12))
</script>

<style scoped></style>
