<script setup>
import DataDisplayComponent from '@/components/DataDisplayComponent.vue'
import SalesChart from '@/components/SalesChart.vue'
import { useAdminStore } from '@/stores/admin.store'
import { onMounted, ref } from 'vue'

const adminStore = useAdminStore()
const salesData = ref()
const accessData = ref()
const activeUsers = ref()
const premiumUsers = ref()
const chartBgColor = ref('#ffb380')

onMounted(() => {
  getChartData()
})

function getChartData() {
  try {
    adminStore.getSalesDataForLast12Months().then((data) => {
      salesData.value = data.sales_data_last_12_months
      console.log(salesData.value)
    })
  } catch (error) {
    console.error('Error fetching sales data:', error)
  }

  adminStore.getNumberOfActiveUsers().then((data) => {
    activeUsers.value = data.active_users_count
  })
  adminStore.getNumberOfPremiumUsers().then((data) => {
    premiumUsers.value = data.active_premium_users_count
  })

  try {
    adminStore.getBookAccessDataForLast12Months().then((data) => {
      accessData.value = data.user_book_access_data_last_12_months
    })
  } catch (error) {
    console.error('Error fetching sales data:', error)
  }
}
</script>
<template>
  <div class="row">
    <div class="col py-3">
      <DataDisplayComponent :bgColor="'#00b359'">
        <div class="d-flex justify-content-center">
          <h1 class="display-5">
            <router-link to="/admin/users">Active users</router-link> : {{ activeUsers }}
          </h1>
        </div>
      </DataDisplayComponent>
    </div>
    <div class="col py-3">
      <DataDisplayComponent :bgColor="chartBgColor" :boxWidth="'400px'" :boxHeight="'250px'"
        >Last 12 months sales :<SalesChart :salesData="salesData"
      /></DataDisplayComponent>
    </div>
    <div class="col py-3">
      <DataDisplayComponent :bgColor="'#003399'">
        <div class="d-flex justify-content-center">
          <h1 class="display-5">
            <router-link to="/admin/users">Premium users</router-link> : {{ premiumUsers }}
          </h1>
        </div>
      </DataDisplayComponent>
    </div>
  </div>
  <div class="row">
    <div class="col py-3">
      <DataDisplayComponent>
        <h4 class="display-6 d-flex justify-content-center pt-5">
          <router-link class="link-warning" to="/admin/genre/manage">Manage Genres</router-link>
        </h4>
      </DataDisplayComponent>
    </div>
    <div class="col py-3">
      <DataDisplayComponent :bgColor="'#ffb3b3'" :boxWidth="'400px'" :boxHeight="'250px'"
        >Book accesses :<SalesChart :salesData="accessData"
      /></DataDisplayComponent>
    </div>
    <div class="col py-3">
      <DataDisplayComponent>
        <h4 class="display-6 d-flex justify-content-center pt-4">Add Books</h4>
        <div class="d-flex justify-content-center">
          <img style="height: 50px; width: 50px" src="../assets/plus.png" alt="" />
        </div>
      </DataDisplayComponent>
    </div>
  </div>
</template>
<style scoped>
.col {
  display: grid;
  place-items: center;
}
</style>
