<!-- <template>
  <div><h1>Advanced search baby</h1></div>
  <div class="container-fluid text-center">
    <div class="row">
      <div class="col-lg-4 col-md-4">Column</div>
      <div class="col-lg-8 col-md-8">Column</div>
    </div>
  </div>
</template>

<script setup></script>

<style scoped></style> -->
<script setup>
import { useBookStore } from '@/stores/books.store'
import { ref, reactive, onMounted } from 'vue'

const keywords = ref('')
const authorName = ref('')
const languages = ['English', 'French', 'Spanish', 'German']
const selectedLanguage = ref(languages[0])
const bookStore = useBookStore()
const genres = ref([])
const selectedGenre = ref(null)
const results = ref()

onMounted(() => {
  bookStore.getAllGenresByPopularity().then((data) => {
    genres.value = data.map((d) => d.name)
  })
})

const publicationDate = reactive({
  startDate: null,
  endDate: null
})

// const ratingOptions = [1, 2, 3, 4, 5].map(rating => `>${rating}`);
// const selectedRating = ref(null);

const sortOptions = [
  'Default',
  'High Ratings',
  'Price: Low to High',
  'Price: High to Low',
  'Publication Date Oldest',
  'Publication Date Latest'
]
const selectedSort = ref(sortOptions[0])

function submitSearch() {
  // Implement logic to send search criteria to parent component or API
  const startDate = convertDate(publicationDate.startDate)
  const endDate = convertDate(publicationDate.endDate)
  console.log('Search submitted:', {
    keywords: keywords.value,
    authorName: authorName.value,
    language: selectedLanguage.value,
    startDate,
    endDate,
    // rating: selectedRating.value,
    genre: selectedGenre.value,
    sort: selectedSort.value
  })
  const queries = {
    keywords: keywords.value,
    authorName: authorName.value,
    language: selectedLanguage.value,
    startDate: startDate,
    endDate: endDate,
    // rating: selectedRating.value,
    genre: selectedGenre.value,
    sort: selectedSort.value
  }

  bookStore.advancedSearchBooks(queries).then((data) => {
    results.value = data
  })
}

function convertDate(dateStr) {
  if (dateStr === null) {
    return null
  }
  // Split the input date string into year, month, and day
  var parts = dateStr?.split('-')

  // Create a new Date object using the parts
  var date = new Date(parts[0], parts[1] - 1, parts[2])

  // Define month names
  var monthNames = [
    'Jan',
    'Feb',
    'Mar',
    'Apr',
    'May',
    'Jun',
    'Jul',
    'Aug',
    'Sep',
    'Oct',
    'Nov',
    'Dec'
  ]

  // Extract year, month, and day
  var year = date.getFullYear()
  var month = monthNames[date.getMonth()]
  var day = date.getDate()

  // Create the formatted date string
  var formattedDate = day + ' ' + month + ' ' + year + ' 00:00:00 GMT'

  return formattedDate
}
</script>

<template>
  <div class="text-center pt-2">
    <h2 class="display-6">Advanced Book Search</h2>
    <hr />
  </div>
  <div class="container-fluid">
    <div class="row">
      <div class="col-lg-4 col-md-4 border border-4 p-4">
        <form @submit.prevent="submitSearch">
          <div class="search-field">
            <label for="keywords"><b>Keywords:</b>&nbsp;&nbsp;&nbsp;&nbsp;</label>
            <input type="text" id="keywords" v-model="keywords" />
          </div>
          <hr />
          <div class="search-field">
            <label for="author"><b>Author:</b>&nbsp;&nbsp;&nbsp;&nbsp;</label>
            <input type="text" id="author" v-model="authorName" />
          </div>
          <hr />
          <div class="search-field">
            <label for="language"><b>Language:</b>&nbsp;&nbsp;&nbsp;&nbsp;</label>
            <select id="language" v-model="selectedLanguage">
              <option v-for="lang in languages" :key="lang">{{ lang }}</option>
            </select>
          </div>
          <hr />
          <div class="search-field">
            <label for="publication-date"><b>Publication Date:</b></label>
            <div class="date-pickers">
              <br />
              <label for="start-date">From:&nbsp;&nbsp;&nbsp;&nbsp;</label>
              <input type="date" id="start-date" v-model="publicationDate.startDate" />
              &nbsp;&nbsp;&nbsp;&nbsp;
              <label for="end-date">To:&nbsp;&nbsp;&nbsp;&nbsp;</label>
              <input type="date" id="end-date" v-model="publicationDate.endDate" />
            </div>
          </div>
          <hr />
          <!-- <div class="search-field">
        <label for="rating">Rating:</label>
        <select id="rating" v-model="selectedRating">
          <option value="">Any</option>
          <option v-for="rating in ratingOptions" :key="rating">{{ rating }}</option>
        </select>
      </div> -->
          <div class="search-field">
            <label for="genre"><b>Genre:</b>&nbsp;&nbsp;&nbsp;&nbsp;</label>
            <select id="genre" v-model="selectedGenre">
              <option value="">All</option>
              <option v-for="genre in genres" :key="genre">{{ genre }}</option>
            </select>
          </div>
          <hr />
          <div class="search-field">
            <label for="sort"><b>Sort By:</b>&nbsp;&nbsp;&nbsp;&nbsp;</label>
            <select id="sort" v-model="selectedSort">
              <option v-for="sort in sortOptions" :key="sort">{{ sort }}</option>
            </select>
          </div>
          <hr />
          <div class="text-center">
            <button class="btn btn-primary" type="submit">Search</button>
          </div>
        </form>
      </div>
      <div class="col-lg-8 col-md-8">
        <div class="text-center"><h4>Results</h4></div>

        <ul v-if="results?.books?.length > 0">
          <span
            ><b>{{ results?.books?.length }} results</b></span
          >
          <li v-for="book in results.books" :key="book.id">
            <h5>
              <router-link
                class="link-info"
                :to="{ name: 'book_view', params: { book_id: book.id } }"
                >{{ book.name.replace(/\.$/, '') }}</router-link
              >
            </h5>
            <p>{{ book.description }}</p>
          </li>
        </ul>
        <p v-else>No results found.</p>
      </div>
    </div>
  </div>
</template>

<style scoped>
/* Add styling for the component */
</style>
