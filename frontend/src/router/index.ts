import { createRouter, createWebHistory } from 'vue-router'
import { useAuthStore } from '../stores/auth'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: '/',
      name: 'home',
      component: () => import('../views/Home.vue'),
      meta: { requiresAuth: true }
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
      component: () => import('../views/Generator.vue'),
      meta: { requiresAuth: true }
    },
    {
      path: '/practice',
      name: 'practice',
      component: () => import('../views/Practice.vue'),
      meta: { requiresAuth: true }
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
      component: () => import('../views/ExamGenerator.vue'),
      meta: { requiresAuth: true }
    },
    {
      path: '/user',
      name: 'user',
      component: () => import('../views/User.vue'),
      meta: { requiresAuth: true }
    },
    {
      path: '/homework-check',
      name: 'homework-check',
      component: () => import('../views/HomeworkCheck.vue'),
      meta: { requiresAuth: true }
    },
    {
      path: '/teacher',
      name: 'teacher-workspace',
      component: () => import('../views/TeacherWorkspace.vue'),
      meta: { requiresAuth: true, requiresTeacher: true }
    },
    {
      path: '/teacher/generate',
      name: 'teacher-generate',
      component: () => import('../views/TeacherGenerate.vue'),
      meta: { requiresAuth: true, requiresTeacher: true }
    },
    {
      path: '/teacher/papers/:id',
      name: 'teacher-paper-detail',
      component: () => import('../views/TeacherPaperDetail.vue'),
      meta: { requiresAuth: true, requiresTeacher: true }
    }
  ]
})

// 路由守卫
router.beforeEach(async (to, _from, next) => {
  const authStore = useAuthStore()

  // 如果有token但没有用户信息,等待获取用户信息
  if (authStore.token && !authStore.user) {
    await authStore.fetchCurrentUser()
  }

  // 需要认证的页面
  if (to.meta.requiresAuth && !authStore.isAuthenticated) {
    next({ name: 'login', query: { redirect: to.fullPath } })
    return
  }

  // 需要教师权限的页面
  if (to.meta.requiresTeacher && authStore.user?.role !== 'teacher') {
    alert('只有教师用户才能访问此功能')
    next({ name: 'home' })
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