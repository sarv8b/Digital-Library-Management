import { defineStore } from 'pinia'
import { fetchWrapper } from '@/helpers/fetch-wrapper'
import { useAlertStore } from './alert.store'

export const useAdminStore = defineStore('admin', () => {
  const baseUrl = `${import.meta.env.VITE_API_URL}`
  const alertStore = useAlertStore()

  async function getSalesDataForLast12Months() {
    try {
      const res = await fetchWrapper.get(`${baseUrl}/admin/sales_data_last_12_months`)
      return res
    } catch (error) {
      alertStore.error(error)
    }
  }

  async function getBookAccessDataForLast12Months() {
    try {
      const res = await fetchWrapper.get(`${baseUrl}/admin/user_book_access_data_last_12_months`)
      return res
    } catch (error) {
      alertStore.error(error)
    }
  }

  async function getNumberOfActiveUsers() {
    try {
      const res = await fetchWrapper.get(`${baseUrl}/admin/active_users_count`)
      return res
    } catch (error) {
      alertStore.error(error)
    }
  }

  async function getNumberOfPremiumUsers() {
    try {
      const res = await fetchWrapper.get(`${baseUrl}/admin/active_premium_users_count`)
      return res
    } catch (error) {
      alertStore.error(error)
    }
  }

  async function getActiveUsers() {
    try {
      const res = await fetchWrapper.get(`${baseUrl}/admin/active_users`)
      return res
    } catch (error) {
      alertStore.error(error)
    }
  }

  async function toggleActivationUser(user_id) {
    try {
      const res = await fetchWrapper.put(`${baseUrl}/admin/toggle_activation_status`, {
        user_id: user_id
      })
      return res
    } catch (error) {
      alertStore.error(error)
    }
  }

  async function getUserBooks(user_id) {
    try {
      const res = await fetchWrapper.get(`${baseUrl}/admin/user/accessed_books/${user_id}`)

      return res
    } catch (error) {
      alertStore.error(error)
    }
  }

  async function getUserPurchases(user_id) {
    try {
      const res = await fetchWrapper.get(`${baseUrl}/admin/user/owned_books/${user_id}`)
      return res
    } catch (error) {
      alertStore.error(error)
    }
  }

  async function revokeBookAccess(user_id, book_id) {
    try {
      const res = await fetchWrapper.put(`${baseUrl}/admin/revoke_access`, {
        user_id: user_id,
        book_id: book_id
      })
      return res
    } catch (error) {
      alertStore.error(error)
    }
  }

  async function getUserInfo(user_id) {
    try {
      const res = await fetchWrapper.get(`${baseUrl}/admin/user/${user_id}`)

      return res
    } catch (error) {
      alertStore.error(error)
    }
  }

  async function editGenre(name, description, genre_id) {
    try {
      const res = await fetchWrapper.put(`${baseUrl}/admin/genres/${genre_id}`, {
        name: name,
        description: description
      })
      return res
    } catch (error) {
      alertStore.error(error)
    }
  }

  async function addGenre(name, description) {
    try {
      const res = await fetchWrapper.post(`${baseUrl}/admin/genres`, {
        name: name,
        description: description
      })
      return res
    } catch (error) {
      alertStore.error(error)
    }
  }

  async function deleteGenre(genre_id) {
    try {
      const res = await fetchWrapper.delete(`${baseUrl}/admin/genres/${genre_id}`)
      return res
    } catch (error) {
      alertStore.error(error)
    }
  }

  return {
    getSalesDataForLast12Months,
    getBookAccessDataForLast12Months,
    getNumberOfActiveUsers,
    getNumberOfPremiumUsers,
    getActiveUsers,
    toggleActivationUser,
    getUserBooks,
    getUserPurchases,
    revokeBookAccess,
    getUserInfo,
    editGenre,
    deleteGenre,
    addGenre
  }
})
