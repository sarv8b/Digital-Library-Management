<template>
  <div class="container">
    <header>
      <div class="pricing-header p-3 pb-md-4 mx-auto text-center">
        <h1 class="display-4 fw-normal text-body-emphasis">Pricing</h1>
        <p class="fs-5 text-body-secondary">
          Check out our pricing plans, and choose according to your conveninece. Check out Premium
          for extra privileges.
        </p>
      </div>
    </header>

    <main>
      <div class="row row-cols-1 row-cols-md-2 mb-3 text-center">
        <div class="col">
          <div class="card mb-4 rounded-3 shadow-sm">
            <div class="card-header py-3">
              <h4 class="my-0 fw-normal">Free</h4>
            </div>
            <div class="card-body">
              <h1 class="card-title pricing-card-title">
                $0<small class="text-body-secondary fw-light">/mo</small>
              </h1>
              <ul class="list-unstyled mt-3 mb-4">
                <li>5 books access at a time</li>
              </ul>
            </div>
          </div>
        </div>
        <!-- <div class="col">
        <div class="card mb-4 rounded-3 shadow-sm">
          <div class="card-header py-3">
            <h4 class="my-0 fw-normal">Pro</h4>
          </div>
          <div class="card-body">
            <h1 class="card-title pricing-card-title">$15<small class="text-body-secondary fw-light">/mo</small></h1>
            <ul class="list-unstyled mt-3 mb-4">
              <li>20 users included</li>
              <li>10 GB of storage</li>
              <li>Priority email support</li>
              <li>Help center access</li>
            </ul>
            <button type="button" class="w-100 btn btn-lg btn-primary">Get started</button>
          </div>
        </div>
      </div> -->
        <div class="col">
          <div class="card mb-4 rounded-3 shadow-sm border-primary">
            <div class="card-header py-3 text-bg-primary border-primary">
              <h4 class="my-0 fw-normal">PREMIUM🔰</h4>
            </div>
            <div class="card-body">
              <h1 class="card-title pricing-card-title">
                ₹ xx<small class="text-body-secondary fw-light">/yr</small>
              </h1>
              <ul class="list-unstyled mt-3 mb-4">
                <li>Get unlimited access to S-Library</li>
              </ul>
              <button
                type="button"
                data-bs-toggle="modal"
                data-bs-target="#exampleModal"
                class="w-100 btn btn-lg btn-primary"
              >
                Get Premium
              </button>
            </div>
          </div>
        </div>
      </div>

      <h2 class="display-6 text-center mb-4">Compare plans</h2>

      <div class="table-responsive">
        <table class="table text-center">
          <thead>
            <tr>
              <th style="width: 34%"></th>
              <th style="width: 22%">Free</th>
              <th style="width: 22%">Premium</th>
            </tr>
          </thead>
          <tbody>
            <tr>
              <th scope="row" class="text-start">Access</th>
              <td>Upto 5 books</td>
              <td>Unlimited access to all books</td>
            </tr>
            <tr>
              <th scope="row" class="text-start">Access</th>
              <td>Upto 5 books</td>
              <td>Unlimited access to all books</td>
            </tr>
          </tbody>
        </table>
      </div>
    </main>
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
          <h1 class="modal-title fs-5" id="exampleModalLabel">Premium confirmation</h1>
          <button
            type="button"
            class="btn-close"
            data-bs-dismiss="modal"
            aria-label="Close"
          ></button>
        </div>
        <div class="modal-body">You are about to go premium</div>
        <div class="modal-footer">
          <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">Close</button>
          <button @click="getPremium" type="button" class="btn btn-primary" data-bs-dismiss="modal">
            Go Premium!
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { useUserLibraryStore } from '@/stores/user_library.store'
import { useAuthStore } from '@/stores/auth.store'
import { useAlertStore } from '@/stores/alert.store'
import router from '@/router'
const userLibraryStore = useUserLibraryStore()
const authStore = useAuthStore()
const alertStore = useAlertStore()
const getPremium = () => {
  userLibraryStore.upgradeToPremium(authStore.user.id).then((data) => {
    alertStore.success(data.message)
    setTimeout(() => {
      router.go()
    }, 3000)
  })
}
</script>

<style scoped></style>
