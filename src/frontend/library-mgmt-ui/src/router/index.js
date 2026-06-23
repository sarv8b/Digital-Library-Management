import { createRouter, createWebHistory } from 'vue-router'
import MainView from '@/views/MainView.vue'
import LoginView from '@/views/LoginView.vue'
import RegisterView from '@/views/RegisterView.vue'
import CategoryPage from '@/views/CategoryPage.vue'
import BookApp from '@/views/BookApp.vue'
import BookView from '@/views/BookView.vue'
import MyLibrary from '@/views/MyLibrary.vue'
import AdminDashboard from '@/views/AdminDashboard.vue'
import AdvancedSearch from '@/views/AdvancedSearch.vue'
import { useAlertStore } from '@/stores/alert.store'
import { useAuthStore } from '@/stores/auth.store'
import AdminUsersView from '@/views/AdminUsersView.vue'
import AdminUserDetails from '@/views/AdminUserDetails.vue'
import AdminGenreManage from '@/views/AdminGenreManage.vue'
import PremiumPage from '@/views/PremiumPage.vue'
import UserDetails from '@/views/UserDetails.vue'

export const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/',
      name: 'home',
      component: MainView
    },
    {
      path: '/my_library',
      name: 'my_library',
      // route level code-splitting
      // this generates a separate chunk (About.[hash].js) for this route
      // which is lazy-loaded when the route is visited.
      // component: () => import('../views/AboutView.vue')
      component: MyLibrary
    },
    {
      path: '/login',
      name: 'login',
      component: LoginView,
      beforeEnter: (to, from, next) => {
        if (useAuthStore().user) {
          next('/')
        } else {
          next()
        }
      }
    },
    {
      path: '/register',
      name: 'register',
      component: RegisterView,
      beforeEnter: (to, from, next) => {
        if (useAuthStore().user) {
          next('/')
        } else {
          next()
        }
      }
    },
    {
      path: '/categories/:category_name_id',
      name: 'category_page',
      component: CategoryPage
    },
    {
      path: '/book/read/:book_id',
      name: 'book_app',
      component: BookApp
    },
    {
      path: '/book/:book_id',
      name: 'book_view',
      component: BookView
    },
    {
      path: '/admin/dashboard',
      name: 'admin_dashboard',
      component: AdminDashboard
    },
    {
      path: '/admin/users',
      name: 'admin_users',
      component: AdminUsersView
    },
    {
      path: '/admin/genre/manage',
      name: 'admin_genre_manage',
      component: AdminGenreManage
    },
    {
      path: '/admin/user/:user_id',
      name: 'admin_user_view',
      component: AdminUserDetails
    },
    {
      path: '/books/advanced_search',
      name: 'advanced_search',
      component: AdvancedSearch
    },
    {
      path: '/get_premium',
      name: 'get_premium',
      component: PremiumPage
    },
    {
      path: '/user_details',
      name: 'user_details',
      component: UserDetails
    }
  ]
})

router.beforeEach(async (to) => {
  // clear alert on route change
  const alertStore = useAlertStore()
  alertStore.clear()
  // console.log(to)
  // redirect to login page if not logged in and trying to access a restricted page
  const publicPages = ['/login', '/', '/books/advanced_search', '/register', '/get_premium']
  let authRequired = !publicPages.includes(to.path)
  const publicViews = ['/categories/', '/book/'].some((k) => to.path.startsWith(k))
  if (publicViews) {
    authRequired = false
  }
  const authStore = useAuthStore()
  if (authRequired && !authStore.user) {
    authStore.returnUrl = to.fullPath
    return '/login'
  }
})

export default router
