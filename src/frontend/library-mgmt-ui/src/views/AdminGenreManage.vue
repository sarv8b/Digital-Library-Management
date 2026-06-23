<template>
  <div>
    <h2 class="container display-6 text-center bg-secondary-subtle text-dark p-2">Manage Genres</h2>
    <div class="container-fluid text-center mt-3 mb-3">
      <div class="row">
        <div v-for="genre in genresByPopularity" :key="genre.id" class="col-lg-2">
          <DataDisplayComponent
            class="m-3"
            :boxWidth="'180px'"
            :boxHeight="'180px'"
            :bgColor="generatePastelHexCode()"
          >
            <div class="mt-2">
              <div>{{ genre.name }}</div>
              <div class="mt-5">
                <div class="d-flex justify-content-between align-items-center w-100">
                  <button
                    type="button"
                    class="btn btn-sm btn-edit me-auto"
                    @click="openEditModal(genre)"
                    data-bs-toggle="modal"
                    data-bs-target="#editGenreModal"
                  >
                    ✏️
                  </button>
                  <div></div>
                  <button
                    @click="openDeleteModal(genre)"
                    type="button"
                    class="btn btn-sm btn-delete ms-auto"
                    data-bs-toggle="modal"
                    data-bs-target="#deleteGenreModal"
                  >
                    🗑️
                  </button>
                </div>
              </div>
            </div>
          </DataDisplayComponent>
        </div>
        <div class="col=lg-2">
          <DataDisplayComponent class="m-3" :boxWidth="'190px'" :boxHeight="'195px'">
            <div class="d-flex justify-content-center mt-5">
              <a href="" data-bs-toggle="modal" data-bs-target="#addGenreModal"
                ><img style="height: 50px; width: 50px" src="../assets/plus.png" alt=""
              /></a>
            </div>
          </DataDisplayComponent>
        </div>
      </div>
    </div>

    <!-- Edit Genre Modal -->
    <div
      class="modal fade"
      id="editGenreModal"
      tabindex="-1"
      aria-labelledby="editGenreModalLabel"
      aria-hidden="true"
    >
      <div class="modal-dialog">
        <div class="modal-content">
          <div class="modal-header">
            <h5 class="modal-title" id="editGenreModalLabel">Edit Genre</h5>
            <button
              type="button"
              class="btn-close"
              data-bs-dismiss="modal"
              aria-label="Close"
            ></button>
          </div>
          <div class="modal-body">
            <form @submit.prevent="submitEditGenre">
              <div class="mb-3">
                <label for="genreName" class="form-label">Name</label>
                <input
                  type="text"
                  class="form-control"
                  id="genreName"
                  v-model="editedGenre.name"
                  required
                />
              </div>
              <div class="mb-3">
                <label for="genreDescription" class="form-label">Description</label>
                <textarea
                  class="form-control"
                  id="genreDescription"
                  v-model="editedGenre.description"
                  required
                ></textarea>
              </div>
              <button type="submit" class="btn btn-primary" data-bs-dismiss="modal">Submit</button>
            </form>
          </div>
        </div>
      </div>
    </div>

    <!-- Delete Genre Modal -->
    <div
      class="modal fade"
      id="deleteGenreModal"
      tabindex="-1"
      aria-labelledby="deleteGenreModalLabel"
      aria-hidden="true"
    >
      <div class="modal-dialog">
        <div class="modal-content">
          <div class="modal-header">
            <h5 class="modal-title" id="deleteGenreModalLabel">
              Are you sure you want to DELETE this Genre?
            </h5>
            <button
              type="button"
              class="btn-close"
              data-bs-dismiss="modal"
              aria-label="Close"
            ></button>
          </div>
          <div class="modal-body">
            <form @submit.prevent="deleteGenre">
              <div class="mb-3">
                <label for="genreName" class="form-label">Name</label>
                <input
                  type="text"
                  class="form-control"
                  id="genreName"
                  v-model="genreToDelete.name"
                  required
                />
              </div>
              <div class="mb-3">
                <label for="genreDescription" class="form-label">Description</label>
                <textarea
                  class="form-control"
                  id="genreDescription"
                  v-model="genreToDelete.description"
                  required
                ></textarea>
              </div>
              <button type="submit" class="btn btn-primary" data-bs-dismiss="modal">Yes</button>
            </form>
          </div>
        </div>
      </div>
    </div>

    <!-- Add Genre Modal -->
    <div
      class="modal fade"
      id="addGenreModal"
      tabindex="-1"
      aria-labelledby="addGenreModalLabel"
      aria-hidden="true"
    >
      <div class="modal-dialog">
        <div class="modal-content">
          <div class="modal-header">
            <h5 class="modal-title" id="addGenreModalLabel">Add Genre</h5>
            <button
              type="button"
              class="btn-close"
              data-bs-dismiss="modal"
              aria-label="Close"
            ></button>
          </div>
          <div class="modal-body">
            <form @submit.prevent="submitAddGenre">
              <div class="mb-3">
                <label for="genreName" class="form-label">Name</label>
                <input
                  type="text"
                  class="form-control"
                  id="genreName"
                  v-model="addGenre.name"
                  required
                />
              </div>
              <div class="mb-3">
                <label for="genreDescription" class="form-label">Description</label>
                <textarea
                  class="form-control"
                  id="genreDescription"
                  v-model="addGenre.description"
                  required
                ></textarea>
              </div>
              <button type="submit" class="btn btn-primary" data-bs-dismiss="modal">Submit</button>
            </form>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import DataDisplayComponent from '@/components/DataDisplayComponent.vue'
import { onBeforeMount, ref } from 'vue'
import { useAlertStore } from '@/stores/alert.store'
import { useBookStore } from '@/stores/books.store.js'
import { useAdminStore } from '@/stores/admin.store.js'
import router from '@/router'

const booksStore = useBookStore()
const adminStore = useAdminStore()
const alertStore = useAlertStore()
const genresByPopularity = ref([])
const editedGenre = ref({})
const genreToDelete = ref({})
const addGenre = ref({ name: '', description: '' })

onBeforeMount(() => {
  booksStore.getAllGenresByPopularity().then((data) => {
    genresByPopularity.value = data
  })
})

const openEditModal = (genre) => {
  editedGenre.value = { ...genre }
}
const openDeleteModal = (genre) => {
  genreToDelete.value = { ...genre }
}
const submitAddGenre = () => {
  console.log(addGenre.value.name, addGenre.value.description)
  adminStore.addGenre(addGenre.value.name, addGenre.value.description).then((data) => {
    alertStore.success(data.message)
    setTimeout(() => {
      router.go()
    }, 3000)
  })
  addGenre.value = { name: '', description: '' }
}

const submitEditGenre = () => {
  adminStore
    .editGenre(editedGenre.value.name, editedGenre.value.description, editedGenre.value.id)
    .then((data) => {
      alertStore.success(data.message)
      setTimeout(() => {
        router.go()
      }, 3000)
    })
}

const deleteGenre = () => {
  adminStore.deleteGenre(genreToDelete.value.id).then((data) => {
    alertStore.success(data.message)
    setTimeout(() => {
      router.go()
    }, 3000)
  })
}
function generatePastelHexCode() {
  // Generate random values for RGB components
  var r = Math.floor(Math.random() * 128) + 128 // Red component between 128 and 255
  var g = Math.floor(Math.random() * 128) + 128 // Green component between 128 and 255
  var b = Math.floor(Math.random() * 128) + 128 // Blue component between 128 and 255

  // Convert RGB to hexadecimal format
  var hex = '#' + componentToHex(r) + componentToHex(g) + componentToHex(b)

  return hex
}

// Function to convert a decimal color component to hexadecimal
function componentToHex(c) {
  var hex = c.toString(16)
  return hex.length == 1 ? '0' + hex : hex
}
</script>

<style scoped>
.col-lg-2 {
  display: grid;
  place-items: center;
}
</style>
