<script setup>
import HeaderComponent from './components/HeaderComponent.vue'
import FooterComponent from './components/FooterComponent.vue'
import { RouterView } from 'vue-router'
import AlertComponent from './components/AlertComponent.vue'
import { useAlertStore } from './stores/alert.store'

var specialPages = ['/login']
const alertStore = useAlertStore()
</script>
<template>
  <!-- <div class="d-flex flex-column min-vh-100"> -->
  <div>
    <HeaderComponent v-if="!specialPages.includes($route.fullPath)" />
    <AlertComponent v-if="alertStore.alert" />
    <main><RouterView /></main>
  </div>

  <FooterComponent v-if="!specialPages.includes($route.fullPath)" />
</template>
<style scoped>
main {
  /* padding-top: 60px;  */
  /* padding-bottom: 50px;  */
  /* overflow-y: auto; */
  /* background-color: rgb(242, 222, 242); */
}
</style>
