import { defineStore } from 'pinia'
import { useAlertStore } from './alert.store'
import { fetchWrapper } from '@/helpers/fetch-wrapper'

export const useUserLibraryStore = defineStore('user_library', () => {
  const baseUrl = `${import.meta.env.VITE_API_URL}`
  const alertStore = useAlertStore()

  async function getNowReadingBooks(user_id) {
    try {
      const res = await fetchWrapper.get(`${baseUrl}/user_library/now_reading/${user_id}`)
      //   console.log(res)
      return res
    } catch (error) {
      alertStore.error(error)
    }
  }

  async function getBookToReadNow(user_id, book_id) {
    try {
      const res = await fetchWrapper.get(
        `${baseUrl}/user_library/book/read?user_id=${user_id}&book_id=${book_id}`
      )

      return res
    } catch (error) {
      alertStore.error(error)
    }
  }

  async function getMyBooks(user_id) {
    try {
      const res = await fetchWrapper.get(`${baseUrl}/user_library/my_books?user_id=${user_id}`)

      return res
    } catch (error) {
      alertStore.error(error)
    }
  }

  async function getMyPurchases(user_id) {
    try {
      const res = await fetchWrapper.get(`${baseUrl}/user_library/my_purchases?user_id=${user_id}`)
      return res
    } catch (error) {
      alertStore.error(error)
    }
  }

  async function upgradeToPremium(user_id) {
    try {
      const res = await fetchWrapper.put(`${baseUrl}/user_library/user/get_premium/${user_id}`)
      return res
    } catch (error) {
      alertStore.error(error)
    }
  }
  async function getUserInfo(user_id) {
    try {
      const res = await fetchWrapper.get(`${baseUrl}/user_library/user/${user_id}`)

      return res
    } catch (error) {
      alertStore.error(error)
    }
  }
  return {
    getNowReadingBooks,
    getBookToReadNow,
    getMyBooks,
    getMyPurchases,
    upgradeToPremium,
    getUserInfo
  }
})
