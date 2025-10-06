import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '../stores/auth'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/',
      name: 'home',
      component: () => import('../views/Home.vue')
    },
    {
      path: '/login',
      name: 'login',
      component: () => import('../views/Login.vue'),
      meta: { guest: true }
    },
    {
      path: '/register',
      name: 'register',
      component: () => import('../views/Register.vue'),
      meta: { guest: true }
    },
    {
      path: '/generator',
      name: 'generator',
      component: () => import('../views/Generator.vue')
    },
    {
      path: '/practice',
      name: 'practice',
      component: () => import('../views/Practice.vue')
    },
    {
      path: '/wrong-book',
      name: 'wrong-book',
      component: () => import('../views/WrongBook.vue'),
      meta: { requiresAuth: true }
    },
    {
      path: '/progress',
      name: 'progress',
      component: () => import('../views/Progress.vue'),
      meta: { requiresAuth: true }
    },
    {
      path: '/exam-generator',
      name: 'exam-generator',
      component: () => import('../views/ExamGenerator.vue')
    },
    {
      path: '/user',
      name: 'user',
      component: () => import('../views/User.vue'),
      meta: { requiresAuth: true }
    }
  ]
})

// 路由守卫
router.beforeEach((to, from, next) => {
  const authStore = useAuthStore()

  // 需要认证的页面
  if (to.meta.requiresAuth && !authStore.isAuthenticated) {
    next({ name: 'login', query: { redirect: to.fullPath } })
    return
  }

  // 已登录用户访问登录/注册页
  if (to.meta.guest && authStore.isAuthenticated) {
    next({ name: 'home' })
    return
  }

  next()
})

export default router