<template>
  <div>
    <h2 class="container display-6 text-center bg-secondary-subtle text-dark p-2">Users Details</h2>

    <div v-if="userDetails" class="user-information container">
      <ul>
        <li>
          <span class="label">Id:</span>
          <span>{{ userDetails.id }}</span>
        </li>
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
  </div>
</template>

<script setup>
import { onMounted, ref } from 'vue'
import { useUserLibraryStore } from '@/stores/user_library.store'
import { useAuthStore } from '@/stores/auth.store'

const userDetails = ref()
const userLibraryStore = useUserLibraryStore()
const authStore = useAuthStore()
onMounted(() => {
  userLibraryStore.getUserInfo(authStore.user.id).then((data) => {
    userDetails.value = data
  })
})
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
