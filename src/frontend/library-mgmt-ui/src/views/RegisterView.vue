<template>
  <section class="text-center text-lg-start">
    <div class="card m-4">
      <div class="row g-0 d-flex align-items-center bg-warning-subtle">
        <div class="col-lg-4 d-none d-lg-flex">
          <!-- Your image -->
          <img
            src="https://images.unsplash.com/photo-1604866830893-c13cafa515d5?w=500&auto=format&fit=crop&q=60&ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxzZWFyY2h8MXx8dXJsJTIwYm9va3N8ZW58MHx8MHx8fDA%3D"
            alt="Trendy Pants and Shoes"
            class="w-100"
          />
        </div>
        <div class="col-md">
          <div class="card-body py-5 px-md-5">
            <img src="../assets/logo.png" alt="logo" />
            <form>
              <!-- First Name -->
              <div class="form-outline mb-4">
                <label class="form-label" for="firstName">First Name</label>
                <input type="text" id="firstName" v-model.trim="firstName" class="form-control" />
                <span class="text-danger">{{ firstNameError }}</span>
              </div>
              <!-- Last Name -->
              <div class="form-outline mb-4">
                <label class="form-label" for="lastName">Last Name</label>
                <input type="text" id="lastName" v-model.trim="lastName" class="form-control" />
                <span class="text-danger">{{ lastNameError }}</span>
              </div>
              <!-- Email -->
              <div class="form-outline mb-4">
                <label class="form-label" for="email">Email</label>
                <input type="email" id="email" v-model.trim="email" class="form-control" />
                <span class="text-danger">{{ emailError }}</span>
              </div>
              <!-- Phone Number -->
              <div class="form-outline mb-4">
                <label class="form-label" for="phone">Phone Number</label>
                <input type="text" id="phone" v-model.trim="phone" class="form-control" />
                <span class="text-danger">{{ phoneError }}</span>
              </div>
              <!-- Password -->
              <div class="form-outline mb-4">
                <label class="form-label" for="password">Password</label>
                <input type="password" id="password" v-model.trim="password" class="form-control" />
                <span class="text-danger">{{ passwordError }}</span>
              </div>
              <!-- Premium -->
              <div class="form-check mb-4">
                <!-- <input type="checkbox" class="form-check-input" id="premium" v-model="premium" />
                <label class="form-check-label" for="premium">Opt for Premium</label> -->
                <a href="" class="link-info" data-bs-toggle="modal" data-bs-target="#premiumModal"
                  ><b>Go Premium!</b></a
                >
              </div>
              <button type="button" class="btn btn-primary btn-block mb-4" @click="submitForm">
                Register
              </button>
              <span class="ms-5">
                Already registered? <router-link to="/login"><b>Login</b></router-link>
              </span>
            </form>
          </div>
        </div>
      </div>
    </div>

    <!-- Premium Confirmation Modal -->
    <div
      class="modal fade"
      tabindex="-1"
      role="dialog"
      id="premiumModal"
      aria-labelledby="premiumModalLabel"
      aria-hidden="true"
    >
      <div class="modal-dialog" role="document">
        <div class="modal-content">
          <div class="modal-header">
            <h5 class="modal-title">Opt for Premium Membership</h5>
            <button
              type="button"
              class="btn-close"
              aria-label="Close"
              data-bs-dismiss="modal"
            ></button>
          </div>
          <div class="modal-body">
            Get premium membership, with 1 year subscription!
            <p>Charges : ₹ xxx</p>
            <p>For information, <a href="">click here</a></p>
          </div>
          <div class="modal-footer">
            <button type="button" class="btn btn-secondary" data-bs-dismiss="modal">Cancel</button>
            <button
              type="button"
              @click="togglePremium"
              class="btn btn-primary"
              data-bs-dismiss="modal"
            >
              Confirm
            </button>
          </div>
        </div>
      </div>
    </div>
  </section>
</template>

<script setup>
import { ref } from 'vue'
import { useField, useForm } from 'vee-validate'
import * as yup from 'yup'
import { useAuthStore } from '@/stores/auth.store'

const authStore = useAuthStore()

const schema = yup.object({
  firstName: yup.string().required('First Name is required'),
  lastName: yup.string().required('Last Name is required'),
  email: yup.string().email('Invalid email').required('Email is required'),
  phone: yup.string().matches(/^\d{10}$/, 'Invalid phone number (10 digits only)'),
  password: yup
    .string()
    .required('Password is required')
    .min(6, 'Password must be at least 6 characters')
    .matches(/([!@#$%^&*])/, 'Password must contain at least one symbol')
    .matches(/([A-Z])/, 'Password must contain at least one uppercase letter')
})

const { handleSubmit } = useForm({
  validationSchema: schema
})

const { value: firstName, errorMessage: firstNameError } = useField('firstName')
const { value: lastName, errorMessage: lastNameError } = useField('lastName')
const { value: email, errorMessage: emailError } = useField('email')
const { value: phone, errorMessage: phoneError } = useField('phone')
const { value: password, errorMessage: passwordError } = useField('password')
const premium = ref(false)

const submitForm = handleSubmit(() => {
  registerUser()
})

const registerUser = () => {
  // Perform registration logic here
  // console.log('User registered:', {
  //   firstName: firstName.value,
  //   lastName: lastName.value,
  //   email: email.value,
  //   phone: phone.value,
  //   password: password.value,
  //   premium: premium.value,
  // });
  const registerUserInfo = {
    first_name: firstName.value,
    last_name: lastName.value,
    email: email.value,
    phone_no: phone.value,
    password: password.value,
    premium_user: premium.value
  }
  console.log(registerUserInfo)
  authStore.register(registerUserInfo)
}

const togglePremium = () => {
  premium.value = true
}
</script>

<style scoped>
/* Your styles here */
</style>
