<template>
  <div>
    <h2 class="container display-6 text-center bg-secondary-subtle text-dark p-2">Users Details</h2>

    <div v-if="userDetails" class="user-information container">
      <ul>
        <li>
          <span class="label">Name:</span>
          <span>{{ userDetails.first_name + ' ' + userDetails.last_name }}</span>
        </li>
        <li>
          <span class="label">Account Status:</span>
          <span v-if="userDetails.is_active">Active</span><span v-else>Inactive</span>
        </li>
        <li>
          <span class="label">Phone Number:</span>
          <span>{{ userDetails.phone_no }}</span>
        </li>
        <li>
          <span class="label">Email:</span>
          <span>{{ userDetails.email }}</span>
        </li>
        <li v-if="userDetails.premium_user">
          <span class="label">Premium User:</span>
          <span>🔰</span>
        </li>
        <li v-if="userDetails.premium_started">
          <span class="label">Premium Start Date:</span>
          <span>{{ userDetails.premium_started }}</span>
        </li>
        <li v-if="userDetails.premium_expiration">
          <span class="label">Premium Expiration Date:</span>
          <span>{{ userDetails.premium_expiration }}</span>
        </li>
      </ul>
    </div>

    <div>
      <div class="container text-center">
        <div class="row">
          <div class="col">
            <button class="btn bg-info-subtle rounded-pill px-3" style="pointer-events: none">
              <h5 class="pt-1">User Books</h5>
            </button>
            <table class="table">
              <thead>
                <tr>
                  <th scope="col">Title</th>
                  <th scope="col">Expiry</th>
                  <th scope="col">Access</th>
                </tr>
              </thead>
              <tbody v-if="myBooks">
                <tr v-for="book in myBooks" :key="book.id">
                  <td>
                    <strong
                      ><router-link
                        class="link-info"
                        :to="{ name: 'book_view', params: { book_id: book.book_id } }"
                        >{{ book.book_name }}</router-link
                      ></strong
                    >
                  </td>
                  <td v-if="isDatetimeBetween(book.access_started, book.access_expiration)">
                    {{ book.access_expiration }}
                  </td>
                  <td v-else><span style="color: red">access expired</span></td>
                  <td v-if="isDatetimeBetween(book.access_started, book.access_expiration)">
                    <button
                      type="button"
                      @click="revokeAccess(user_id, book.book_id)"
                      class="btn btn-danger btn-sm rounded-pill px-3"
                      :disabled="!isDatetimeBetween(book.access_started, book.access_expiration)"
                    >
                      Revoke
                    </button>
                  </td>
                  <td v-else><span>✖</span></td>
                </tr>
              </tbody>
            </table>
          </div>
          <div class="col">
            <button class="btn bg-warning-subtle rounded-pill px-3" style="pointer-events: none">
              <h5 class="pt-1">User Purchases</h5>
            </button>
            <table class="table">
              <thead>
                <tr>
                  <th scope="col">Title</th>
                  <th scope="col">Buy date</th>
                  <th scope="col">Payment status</th>
                </tr>
              </thead>
              <tbody>
                <tr v-for="book in myPurchases" :key="book.id">
                  <td>
                    <strong
                      ><router-link
                        class="link-info"
                        :to="{ name: 'book_view', params: { book_id: book.book_id } }"
                        >{{ book.book_name }}</router-link
                      ></strong
                    >
                  </td>
                  <td>{{ book.buy_date }}</td>
                  <td>✔</td>
                </tr>
              </tbody>
            </table>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>
<script setup>
import { useRoute } from 'vue-router'
import { useAdminStore } from '@/stores/admin.store'
import { useAlertStore } from '@/stores/alert.store'
import { onMounted, ref } from 'vue'
import router from '@/router'

const route = useRoute()
const user_id = ref(route.params.user_id)
const adminStore = useAdminStore()
const alertStore = useAlertStore()
const myBooks = ref()
const myPurchases = ref()
const userDetails = ref()
onMounted(() => {
  getData()
})

function getData() {
  //This data : Store it in redis cache ispossible
  adminStore.getUserInfo(user_id.value).then((data) => {
    userDetails.value = data
  })

  adminStore.getUserBooks(user_id.value).then((data) => {
    myBooks.value = data
  })
  adminStore.getUserPurchases(user_id.value).then((data) => {
    myPurchases.value = data
  })
}

function isDatetimeBetween(startDatetime, endDatetime) {
  // Convert strings to Date objects
  const datetime = new Date()
  const start = new Date(startDatetime)
  const end = new Date(endDatetime)

  // const datetimeGMT = new Date(datetime.toLocaleString("en-US", {timeZone: "GMT"}));
  const startGMT = new Date(start.toLocaleString('en-US', { timeZone: 'GMT' }))
  const endGMT = new Date(end.toLocaleString('en-US', { timeZone: 'GMT' }))

  // Check if current datetime is between start and end in GMT timezone
  return datetime >= startGMT && datetime <= endGMT
}

function revokeAccess(user_id, book_id) {
  adminStore.revokeBookAccess(user_id, book_id).then((data) => {
    alertStore.success(data.message)
    setTimeout(() => {
      router.go()
    }, 3000)
  })
}
</script>
<style scoped>
.user-information {
  border: 1px solid #ddd;
  padding: 20px;
  border-radius: 5px;
  box-shadow: 0 0 2px rgba(0, 0, 0, 0.1);
  margin-bottom: 20px;
}

.label {
  font-weight: bold;
  display: inline-block;
  width: 150px;
}

.user-information ul {
  list-style: none;
  padding: 0;
  margin: 0;
}

.user-information li {
  margin-bottom: 10px;
}
</style>
