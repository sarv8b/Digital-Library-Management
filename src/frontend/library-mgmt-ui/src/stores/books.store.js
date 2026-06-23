import { defineStore } from 'pinia'
import { useAlertStore } from './alert.store'
import { fetchWrapper } from '@/helpers/fetch-wrapper'

export const useBookStore = defineStore('books', () => {
  const alertStore = useAlertStore()

  const baseUrl = `${import.meta.env.VITE_API_URL}`

  async function getAllGenresByPopularity() {
    try {
      const res = await fetchWrapper.get(`${baseUrl}/genres/`)
      return res
    } catch (error) {
      alertStore.error(error)
    }
  }

  async function getBooksbyGenreId(id, page, per_page) {
    try {
      const res = await fetchWrapper.get(
        `${baseUrl}/books/genres/${id}?page=${page}&per_page=${per_page}`
      )
      return res
    } catch (error) {
      alertStore.error(error)
    }
  }

  async function getBooksbyCategoryName(categoryName, page, per_page) {
    try {
      let res = null
      if (page && per_page) {
        res = await fetchWrapper.get(
          `${baseUrl}/books/${categoryName}?page=${page}&per_page=${per_page}`
        )
      } else {
        res = await fetchWrapper.get(`${baseUrl}/books/${categoryName}?top=true`)
      }
      return res
    } catch (error) {
      alertStore.error(error)
    }
  }

  async function getGenrebyId(id) {
    try {
      const res = await fetchWrapper.get(`${baseUrl}/genres/${id}`)
      return res
    } catch (error) {
      alertStore.error(error)
    }
  }

  async function getBookById(id) {
    try {
      const res = await fetchWrapper.get(`${baseUrl}/books/${id}`)
      return res
    } catch (error) {
      alertStore.error(error)
    }
  }

  async function getAccessToBook(book_id, user_id) {
    try {
      const res = await fetchWrapper.post(`${baseUrl}/book_access/add`, {
        user_id: user_id,
        book_id: book_id
      })
      return res
    } catch (error) {
      alertStore.error(error)
    }
  }

  async function buyBook(book_id, user_id) {
    try {
      const res = await fetchWrapper.post(`${baseUrl}/book_access/buy`, {
        user_id: user_id,
        book_id: book_id
      })
      return res
    } catch (error) {
      alertStore.error(error)
    }
  }

  async function searchBooks(query) {
    try {
      const res = await fetchWrapper.get(`${baseUrl}/books/search?query=${query}`)
      return res
    } catch (error) {
      alertStore.error(error)
    }
  }

  async function advancedSearchBooks(queries) {
    try {
      const res = await fetchWrapper.post(`${baseUrl}/books/advanced_search`, queries)
      return res
    } catch (error) {
      alertStore.error(error)
    }
  }

  return {
    getAllGenresByPopularity,
    getBooksbyGenreId,
    getGenrebyId,
    getBooksbyCategoryName,
    getBookById,
    getAccessToBook,
    searchBooks,
    advancedSearchBooks,
    buyBook
  }
})
