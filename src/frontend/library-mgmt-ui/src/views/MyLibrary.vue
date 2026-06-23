<script setup>
import { useAuthStore } from '@/stores/auth.store'
import { useUserLibraryStore } from '@/stores/user_library.store'
import { onMounted, ref } from 'vue'
import SimplifiedBookComponent from '@/components/SimplifiedBookComponent.vue'
import jsPDF from 'jspdf'

const userLibraryStore = useUserLibraryStore()
const authStore = useAuthStore()
const nowReading = ref()
const myBooks = ref()
const myPurchases = ref()
onMounted(() => {
  getData()
})

function getData() {
  //This data : Store it in redis cache ispossible

  userLibraryStore.getNowReadingBooks(authStore.user.id).then((data) => {
    nowReading.value = data
  })
  // console.log(authStore.nowReadingBooks)
  // nowReading.value = authStore.nowReadingBooks
  userLibraryStore.getMyBooks(authStore.user.id).then((data) => {
    myBooks.value = data
  })
  userLibraryStore.getMyPurchases(authStore.user.id).then((data) => {
    myPurchases.value = data
  })
}

function isDatetimeBetween(startDatetime, endDatetime) {
  // Convert strings to Date objects
  const datetime = new Date()
  const start = new Date(startDatetime)
  const end = new Date(endDatetime)

  // const datetimeGMT = new Date(datetime.toLocaleString("en-US", {timeZone: "GMT"}));
  const startGMT = new Date(start.toLocaleString('en-US', { timeZone: 'GMT' }))
  const endGMT = new Date(end.toLocaleString('en-US', { timeZone: 'GMT' }))

  // Check if current datetime is between start and end in GMT timezone
  return datetime >= startGMT && datetime <= endGMT
}
const textToDownload = ref('Your text goes here')
const file_name = ref('S-Library')

const downloadPDF = (book_id) => {
  userLibraryStore.getBookToReadNow(authStore.user.id, book_id).then((data) => {
    // console.log(data)
    textToDownload.value = data.file
    file_name.value = data.name
    // Create a new instance of jsPDF
    const doc = new jsPDF()

    // // Add the text to the PDF
    // doc.text(textToDownload.value, 10, 10);

    // Split the text into multiple lines based on the newline character '\n'
    const lines = textToDownload.value.split('\n')

    // Calculate the maximum number of lines per page based on the font size and page height
    const maxLinesPerPage = Math.floor((doc.internal.pageSize.height - 20) / 10)

    // Loop through each line and add it to the PDF
    let currentPage = 1
    lines.forEach((line, index) => {
      if ((index + 1) % maxLinesPerPage === 0) {
        // Add a new page if the current page is full
        doc.addPage()
        currentPage = currentPage + 1
      }
      // Calculate the y-coordinate based on the current page and position within the page
      const y = 10 + (index % maxLinesPerPage) * 10
      // Add the line of text to the current page
      doc.text(line, 10, y)
    })

    // Save the PDF
    doc.save(`${file_name.value}-S-Library.pdf`)
  })
}
</script>
<template>
  <div>
    <h4 class="container-fluid mt-3">Now Reading</h4>
    <hr />
    <div class="row mb-3 text-center container-fluid">
      <div v-for="book in nowReading" :key="book.id" class="col-md-4 col-lg-2 col-sm-6">
        <SimplifiedBookComponent :book="book" />
      </div>
    </div>
  </div>
  <hr />
  <div>
    <div class="container text-center">
      <div class="row">
        <div class="col">
          <button class="btn bg-info-subtle rounded-pill px-3" style="pointer-events: none">
            <h5 class="pt-1">My Books</h5>
          </button>
          <table class="table">
            <thead>
              <tr>
                <th scope="col">Title</th>
                <th scope="col">#</th>
                <th scope="col">Expiry</th>
              </tr>
            </thead>
            <tbody v-if="myBooks">
              <tr v-for="book in myBooks" :key="book.id">
                <td>
                  <strong
                    ><router-link
                      class="link-info"
                      :to="{ name: 'book_view', params: { book_id: book.book_id } }"
                      >{{ book.book_name }}</router-link
                    ></strong
                  >
                </td>
                <td>
                  <button
                    type="button"
                    @click="$router.push(`/book/read/${book.book_id}`)"
                    class="btn btn-primary btn-sm rounded-pill px-3"
                    :disabled="!isDatetimeBetween(book.access_started, book.access_expiration)"
                  >
                    Read Now
                  </button>
                </td>
                <td v-if="isDatetimeBetween(book.access_started, book.access_expiration)">
                  {{ book.access_expiration }}
                </td>
                <td v-else><span style="color: red">access expired</span></td>
              </tr>
            </tbody>
          </table>
        </div>
        <div class="col">
          <button class="btn bg-warning-subtle rounded-pill px-3" style="pointer-events: none">
            <h5 class="pt-1">My Purchases</h5>
          </button>
          <table class="table">
            <thead>
              <tr>
                <th scope="col">Title</th>
                <th scope="col">#</th>
                <th scope="col">Download</th>
                <th scope="col">Buy date</th>
              </tr>
            </thead>
            <tbody>
              <tr v-for="book in myPurchases" :key="book.id">
                <td>
                  <strong
                    ><router-link
                      class="link-info"
                      :to="{ name: 'book_view', params: { book_id: book.book_id } }"
                      >{{ book.book_name }}</router-link
                    ></strong
                  >
                </td>
                <td>
                  <button
                    type="button"
                    @click="$router.push(`/book/read/${book.book_id}`)"
                    class="btn btn-primary btn-sm rounded-pill px-3"
                  >
                    Read Now
                  </button>
                </td>
                <td><button class="btn btn-warning btn-sm" @click="downloadPDF(book.book_id)">⏬</button></td>
                <td>{{ book.buy_date }}</td>
              </tr>
            </tbody>
          </table>
        </div>
      </div>
    </div>
  </div>
</template>

<style scoped>
.about {
  background: aqua;
}
</style>
