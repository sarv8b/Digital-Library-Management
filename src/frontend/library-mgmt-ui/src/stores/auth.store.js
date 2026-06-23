import { defineStore } from 'pinia'

import { fetchWrapper } from '@/helpers/fetch-wrapper'
import { router } from '@/router/index'
import { useAlertStore } from '@/stores/alert.store'
import { useUserLibraryStore } from './user_library.store'

const baseUrl = `${import.meta.env.VITE_API_URL}`

export const useAuthStore = defineStore({
  id: 'auth',
  state: () => ({
    // initialize state from local storage to enable user to stay logged in
    user: JSON.parse(localStorage.getItem('user')),
    returnUrl: null,
    token: JSON.parse(localStorage.getItem('token')),
    userLibraryStore: useUserLibraryStore()
  }),
  actions: {
    async login(emailOrPhone, password) {
      try {
        const res = await fetchWrapper.post(`${baseUrl}/auth/login`, { emailOrPhone, password })
        console.log(res)
        // update pinia state
        this.user = res.user
        this.token = res.token
        // store user details and jwt in local storage to keep user logged in between page refreshes
        localStorage.setItem('user', JSON.stringify(res.user))
        localStorage.setItem('token', JSON.stringify(res.token))

        //NOW READING BOOKS
        // this.userLibraryStore.getNowReadingBooks(this.user.id).then((data) => {
        //   this.nowReadingBooks = data
        // })

        // redirect to previous url or default to home page
        console.log(this.user.role === 'Admin')
        if (this.user.role === 'Admin') {
          router.push('/admin/dashboard')
        } else {
          router.push(this.returnUrl || '/')
        }
      } catch (error) {
        const alertStore = useAlertStore()
        console.log('ERoRo :', error)
        alertStore.error(error)
      }
    },
    async register(userInfo) {
      try {
        const res = await fetchWrapper.post(`${baseUrl}/users/register`, userInfo)
        console.log(res)
        // update pinia state
        this.user = res.user
        this.token = res.token
        // store user details and jwt in local storage to keep user logged in between page refreshes
        localStorage.setItem('user', JSON.stringify(res.user))
        localStorage.setItem('token', JSON.stringify(res.token))

        // redirect to previous url or default to home page

        // if (this.user.role === 'Admin') {
        //   router.push('/admin/dashboard')
        // } else {
        //   router.push(this.returnUrl || '/')
        // }
        const alertStore = useAlertStore()
        alertStore.success(res.message)
        setTimeout(() => {
          router.push('/')
        }, 3000)
      } catch (error) {
        const alertStore = useAlertStore()
        console.log('ERoRo :', userInfo)
        alertStore.error(error)
      }
    },
    logout() {
      this.user = null
      this.token = null
      localStorage.removeItem('user')
      localStorage.removeItem('token')
      router.push('/')
    }
  }
})
