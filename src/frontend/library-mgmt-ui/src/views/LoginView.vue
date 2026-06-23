<!-- <script setup></script>
<template>

<section class="text-center text-lg-start">
  <div class="card m-4">
    <div class="row g-0 d-flex align-items-center bg-warning-subtle">
      <div class="col-lg-4 d-none d-lg-flex">
        <img src="https://images.unsplash.com/photo-1604866830893-c13cafa515d5?w=500&auto=format&fit=crop&q=60&ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxzZWFyY2h8MXx8dXJsJTIwYm9va3N8ZW58MHx8MHx8fDA%3D" alt="Trendy Pants and Shoes"
          class="w-100" />
      </div>
      <div class="col-lg-8">
        <div class="card-body py-5 px-md-5">

          <form>
            
            <div data-mdb-input-init class="form-outline mb-4">
              <label class="form-label" for="form2Example1">Email address</label>
              <input type="email" id="form2Example1" class="form-control" />
             </div>

            
            <div data-mdb-input-init class="form-outline mb-4">
              <label class="form-label" for="form2Example2">Password</label>
              <input type="password" id="form2Example2" class="form-control" />
             </div>

            
            <div class="row mb-4">
              <div class="col d-flex justify-content-center">
                
                <div class="form-check">
                  <input class="form-check-input" type="checkbox" value="" id="form2Example31" checked />
                  <label class="form-check-label" for="form2Example31"> Remember me </label>
                </div>
              </div>

              <div class="col">
                
                <a href="#">Forgot password?</a>
              </div>
            </div>

            
            <button type="button" data-mdb-button-init data-mdb-ripple-init class="btn btn-primary btn-block mb-4">Sign in</button>

          </form>

        </div>
      </div>
    </div>
  </div>
</section>
</template>
<style scoped>
  
</style> -->

<script setup>
import { useField, useForm } from 'vee-validate'
import * as yup from 'yup'
import { useAuthStore } from '@/stores/auth.store'

const authStore = useAuthStore()

const schema = yup.object({
  emailOrPhone: yup
    .string()
    .required('Email or phone is required')
    .test('emailOrPhoneTest', 'Invalid email or phone number', function (value) {
      if (!value) return true // Allow empty field

      // Check for email format
      if (yup.string().email().isValidSync(value)) {
        return yup.string().email().isValid(value) // Validate email
      }

      // Check for phone number format
      return yup
        .string()
        .matches(/^\d{10}$/, 'Invalid phone number (10 digits only)')
        .isValid(value)
    }),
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

const { value: emailOrPhone, errorMessage: emailOrPhoneError } = useField('emailOrPhone')

const { value: password, errorMessage: passwordError } = useField('password')

const onSubmit = handleSubmit((values) => {
  // alert(JSON.stringify(values, null, 2));
  // console.log(values)
  authStore.login(values.emailOrPhone, values.password)
})
</script>

<template>
  <section class="text-center text-lg-start">
    <div class="card m-4">
      <div class="row g-0 d-flex align-items-center bg-warning-subtle">
        <div class="col-lg-4 d-none d-lg-flex">
          <img
            src="https://images.unsplash.com/photo-1604866830893-c13cafa515d5?w=500&auto=format&fit=crop&q=60&ixlib=rb-4.0.3&ixid=M3wxMjA3fDB8MHxzZWFyY2h8MXx8dXJsJTIwYm9va3N8ZW58MHx8MHx8fDA%3D"
            alt="Trendy Pants and Shoes"
            class="w-100"
          />
        </div>
        <div class="col-md">
          <div class="card-body py-5 px-md-5">
            <img src="../assets/logo.png" alt="logo" />
            <form @submit="onSubmit">
              <div data-mdb-input-init class="form-outline mb-4">
                <label class="form-label" for="form2Example1">Email or phone</label>
                <input type="text" id="form2Example1" v-model="emailOrPhone" class="form-control" />
                <span class="text-danger">{{ emailOrPhoneError }}</span>
              </div>

              <div data-mdb-input-init class="form-outline mb-4">
                <label class="form-label" for="form2Example2">Password</label>
                <input type="password" id="form2Example2" v-model="password" class="form-control" />
                <span class="text-danger">{{ passwordError }}</span>
              </div>

              <button
                data-mdb-button-init
                data-mdb-ripple-init
                class="btn btn-primary btn-block mb-4"
              >
                Sign in
              </button>
              <span class="ms-5"
                ><router-link to="/register">New to S-Library? <b>Register</b></router-link></span
              >
            </form>
          </div>
        </div>
      </div>
    </div>
  </section>
</template>

<style scoped>
/* Your styles here */
.card-body {
  display: flex;
  justify-content: center;
  /* align-items: center; */
  flex-direction: column;
}
.card-body img {
  width: 200px;
  height: 200px;
}
</style>
