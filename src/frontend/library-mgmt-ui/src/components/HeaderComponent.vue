<template>
  <header
    class="navbar navbar-expand-md text-bg-danger"
    :class="authStore.user?.role === 'Admin' ? '' : 'menu'"
  >
    <div class="container">
      <router-link to="/" style="padding: 0px; margin: 0px" class="navbar-brand"
        ><img height="62px" width="62px" src="../assets/logo.png" alt="logo"
      /></router-link>

      <span style="color: blue" v-if="authStore.user?.premium_user == true">🔰Premium</span>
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
      <div class="collapse navbar-collapse" id="navbarNav">
        <div class="search-bar d-flex ms-auto" style="width: 400px">
          <input
            type="text"
            class="form-control search-input"
            placeholder="Search S-Library..."
            v-model="searchTerm"
            @keyup.enter="handleSearch"
            @focusin="isFocused = true"
          />
          <ul v-if="results.length > 0 && isFocused" class="search-results">
            <li
              v-for="suggestion in results"
              @click="handleSearchTitleClick, router.go()"
              :key="suggestion"
            >
              <router-link
                style="text-decoration: none; color: inherit"
                :to="{ name: 'book_view', params: { book_id: suggestion.id } }"
                >{{ suggestion.name }}</router-link
              >
            </li>
          </ul>
          <a v-if="isFocused == true" @click="focusOff" href="#"
            ><button class="btn btn-dark close">
              <span style="color: red; font-weight: bolder">x</span>
            </button></a
          >
          <a v-else href="#" @click="handleSearch"
            ><img src="../assets/sicon.webp" style="width: 43px; height: 43px" alt=""
          /></a>
          <!-- <div v-if="isLoading">Loading...</div> -->
        </div>

        <ul class="navbar-nav nav-underline ms-auto">
          <li class="nav-item">
            <router-link to="/" class="nav-link link-light" aria-current="page">Home</router-link>
          </li>
          <li class="nav-item" v-if="!!authStore.user">
            <div v-if="authStore.user.role === 'Admin'">
              <strong
                ><router-link to="/admin/dashboard" class="nav-link link-light"
                  >ADMIN</router-link
                ></strong
              >
            </div>
            <div v-else>
              <router-link to="/my_library" class="nav-link link-light"
                >{{ authStore.user.first_name }}'s Library</router-link
              >
            </div>
          </li>
          <li class="nav-item dropdown" v-if="!!authStore.user">
            <a
              class="nav-link dropdown-toggle link-light"
              data-bs-toggle="dropdown"
              role="button"
              aria-expanded="false"
              >Account</a
            >
            <ul class="dropdown-menu">
              <li>
                <router-link class="dropdown-item" to="/user_details">My Account</router-link>
              </li>
              <li>
                <router-link class="dropdown-item" to="/get_premium"
                  >Upgrade to Premium</router-link
                >
              </li>
              <li><hr class="dropdown-divider" /></li>
              <li><a @click="handleLogout" class="dropdown-item" href="#">Logout</a></li>
            </ul>
          </li>
          <li v-else>
            <button
              @click="loginPage"
              type="button"
              class="nav-link btn btn-outline-success btn-sm bg-light"
            >
              Sign In
            </button>
          </li>
        </ul>
      </div>
    </div>
  </header>
  <GenreHeader />
</template>

<script setup>
import { useAuthStore } from '../stores/auth.store.js'
import { router } from '@/router/index'
import GenreHeader from '@/components/GenreHeader.vue'

import { onBeforeMount, ref, watch } from 'vue'
import { useBookStore } from '@/stores/books.store.js'

// const pageLoaded = ref(true);
const authStore = useAuthStore()
const bookStore = useBookStore()
const searchTerm = ref('')
const results = ref([])
const isLoading = ref(false)
const isFocused = ref(false)

onBeforeMount(async () => {
  // Simulate initial suggestions
  // await fetchSuggestions('')
})

const fetchSuggestions = async (query) => {
  isLoading.value = true
  // Simulate API call with a delay
  // await new Promise((resolve) => setTimeout(resolve, 500))
  bookStore.searchBooks(query).then((data) => {
    results.value = data
  })

  // results.value = [
  //   `Search for "${query}"`,
  //   `Suggestion 1 for "${query}"`,
  //   `Suggestion 2 for "${query}"`
  // ]
  isLoading.value = false
}

const handleSearch = () => {
  isFocused.value = false
  router.push('/books/advanced_search')
  console.log(searchTerm.value)
}

const focusOff = () => {
  isFocused.value = false
}

const handleSearchTitleClick = () => {
  isFocused.value = false
}

watch(searchTerm, async (newTerm) => {
  if (isFocused.value && newTerm.length > 2) {
    await fetchSuggestions(newTerm)
  } else {
    results.value = []
  }
})

const handleLogout = () => {
  authStore.logout()
  // abc.then(re => alert(JSON.stringify(re))).catch(e => alert(JSON.stringify(e)))
  // alert(JSON.stringify(abc.user))
}
const loginPage = () => {
  router.push('/login')
}

// const isActive = (route) => {
//   pageLoaded.value = false;
//   return router.route === route;
// }
</script>

<style scoped>
.menu {
  background: linear-gradient(to right, orange, rgb(152, 232, 13));
}
.search-results {
  position: absolute;
  top: 77%; /* Position below the input field */
  /* left: 0; */
  background-color: whitesmoke;
  border: 1px solid #ddd;
  list-style: none;
  padding: 0;
  margin: 0;
  max-height: 300px; /* Limit the height of suggestions list */
  overflow-y: auto; /* Enable scrolling if suggestions overflow */
  width: 400px; /* Match the width of the input field */
  z-index: 1; /* Ensure suggestions appear above other elements */
  color: rgb(3, 90, 112);
}

.search-results li:hover {
  background-color: rgb(210, 251, 128);
}
</style>
