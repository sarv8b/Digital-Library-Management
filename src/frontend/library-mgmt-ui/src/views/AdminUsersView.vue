<template>
  <div>
    <h2 class="container display-5 text-center bg-secondary-subtle text-dark p-2">
      Users of S-Library
    </h2>
    <div class="container">
      <span
        ><b
          ><p>Total Users : {{ totalUsers }}</p></b
        ></span
      >
      <div class="mb-3">
        <input
          v-model="searchTerm"
          type="text"
          class="form-control"
          placeholder="Search users..."
        />

        <div class="pt-3">
          <button class="btn btn-success btn-sm rounded-pill me-2" @click="setFilter('active')">
            Active Users</button
          >&nbsp;&nbsp;
          <button class="btn btn-danger btn-sm rounded-pill" @click="setFilter('inactive')">
            Inactive Users</button
          >&nbsp;&nbsp;
          <button class="btn btn-info btn-sm rounded-pill me-2" @click="setFilter('premium')">
            Premium Users</button
          >&nbsp;&nbsp;
          <button class="btn btn-secondary btn-sm rounded-pill" @click="setFilter('regular')">
            Regular Users</button
          >&nbsp;&nbsp;
          <button class="btn btn-warning btn-sm rounded-pill" @click="setFilter('all')">
            All Users</button
          >&nbsp;&nbsp;
          <button class="btn btn-light btn-sm" disabled>
            <b>Filtered results : {{ filteredUsers.length }}</b></button
          >&nbsp;&nbsp;
        </div>
      </div>

      <table class="table table-info table-striped table-hover text-center">
        <colgroup>
          <col span="1" style="width: 10%" />
          <col span="1" style="width: 30%" />
          <col span="1" style="width: 10%" />
          <col span="1" style="width: 15%" />
          <col span="1" style="width: 15%" />
          <col span="1" style="width: 20%" />
        </colgroup>
        <thead class="table-dark">
          <tr>
            <th>#Id</th>
            <th>Name</th>
            <th>Status</th>
            <th>Accessed Books</th>
            <th>Owned Books</th>
            <th>Type</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="user in paginatedUsers" :key="user.id">
            <td>
              <router-link
                class="link-success"
                :to="{ name: 'admin_user_view', params: { user_id: user.id } }"
                >{{ user.id }}</router-link
              >
            </td>
            <td>{{ user.first_name + ' ' + user.last_name }}</td>
            <td>
              <span
                v-if="user.is_active"
                @click="activationLogic(user)"
                data-bs-toggle="modal"
                data-bs-target="#exampleModal"
                style="cursor: pointer"
                >🟢</span
              >
              <span
                v-else
                @click="activationLogic(user)"
                data-bs-toggle="modal"
                data-bs-target="#exampleModal"
                style="cursor: pointer"
                >🔴</span
              >
            </td>
            <td>{{ user.no_accessed_books }} books</td>
            <td>{{ user.no_owned_books }} books</td>
            <td>
              <span style="color: blue" v-if="user.premium_user">PREMIUM🔰</span
              ><span v-else>REGULAR</span>
            </td>
          </tr>
          <tr v-if="!filteredUsers.length">
            <td colspan="6" class="text-center">No users found</td>
          </tr>
        </tbody>
      </table>
      <div class="d-flex justify-content-center">
        <ul class="pagination">
          <li class="page-item" :class="{ disabled: currentPage === 1 }">
            <button class="page-link" @click="prevPage">Previous</button>
          </li>
          <li v-for="n in numPages" :key="n" class="page-item">
            <button
              class="page-link"
              :class="{ active: currentPage === n }"
              @click="setCurrentPage(n)"
            >
              {{ n }}
            </button>
          </li>
          <li class="page-item" :class="{ disabled: currentPage === numPages }">
            <button class="page-link" @click="nextPage">Next</button>
          </li>
        </ul>
      </div>
    </div>
  </div>

  <!-- Modal -->
  <div
    class="modal fade"
    id="exampleModal"
    tabindex="-1"
    aria-labelledby="exampleModalLabel"
    aria-hidden="true"
  >
    <div class="modal-dialog">
      <div class="modal-content">
        <div class="modal-header">
          <h1 class="modal-title fs-5" id="exampleModalLabel">
            Account status modification confirmation
          </h1>
          <button
            type="button"
            class="btn-close"
            data-bs-dismiss="modal"
            aria-label="Close"
          ></button>
        </div>
        <div class="modal-body">
          Are you sure you want to
          <span v-if="selectedUser?.is_active" style="color: red">Deactivate</span>
          <span v-else style="color: green">Activate</span> {{ selectedUser?.first_name }}'s
          Account?
        </div>
        <div class="modal-footer">
          <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">Close</button>
          <button
            @click="activationChange"
            type="button"
            class="btn btn-primary"
            data-bs-dismiss="modal"
          >
            Yes
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import router from '@/router'
import { useAdminStore } from '@/stores/admin.store'
import { useAlertStore } from '@/stores/alert.store'
import { onMounted, ref, computed } from 'vue'

const adminStore = useAdminStore()
const alertStore = useAlertStore()
const users_list = ref([])
const searchTerm = ref('')
const currentPage = ref(1)
const numPerPage = 12 // Number of users to show per page
const userFilter = ref('all')
const totalUsers = computed(() => {
  return users_list.value.length
})
const selectedUser = ref()

const filteredUsers = computed(() => {
  let filtered = users_list.value.filter((user) => {
    const searchTextLower = searchTerm.value.toLowerCase()
    return (user.first_name + ' ' + user.last_name).toLowerCase().includes(searchTextLower)
  })
  if (userFilter.value !== 'all') {
    filtered = filtered.filter((user) => {
      if (userFilter.value === 'active') {
        return user.is_active
      } else if (userFilter.value === 'inactive') {
        return !user.is_active
      } else if (userFilter.value === 'premium') {
        return user.premium_user
      } else if (userFilter.value === 'regular') {
        return !user.premium_user
      }
      return false
    })
  }

  return filtered
})

const paginatedUsers = computed(() => {
  const start = (currentPage.value - 1) * numPerPage
  const end = Math.min(start + numPerPage, filteredUsers.value.length)
  return filteredUsers.value.slice(start, end)
})

function setFilter(val) {
  userFilter.value = val
}

const numPages = computed(() => Math.ceil(filteredUsers.value.length / numPerPage))

onMounted(async () => {
  users_list.value = await adminStore.getActiveUsers()
})

const setCurrentPage = (page) => {
  currentPage.value = Math.max(1, Math.min(page, numPages.value))
}

const prevPage = () => {
  setCurrentPage(currentPage.value - 1)
}

const nextPage = () => {
  setCurrentPage(currentPage.value + 1)
}

const activationLogic = (user) => {
  selectedUser.value = user
}
const activationChange = () => {
  adminStore.toggleActivationUser(selectedUser.value.id).then((data) => {
    alertStore.success(data.message)
    setTimeout(() => {
      router.go()
    }, 3000)
  })
}
</script>

<style scoped>
th,
td {
  white-space: nowrap; /* Prevent text wrapping */
  overflow: hidden; /* Hide overflowing content */
  text-overflow: ellipsis; /* Display ellipsis for overflowing content */
}
</style>
