import { createRouter, createWebHistory, RouteRecordRaw } from 'vue-router'

const routes: RouteRecordRaw[] = [
  {
    path: '/',
    name: 'Home',
    component: () => import('../views/Home.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/login',
    name: 'Login',
    component: () => import('../views/Login.vue'),
    meta: { requiresAuth: false },
  },
  {
    path: '/register',
    name: 'Register',
    component: () => import('../views/Register.vue'),
    meta: { requiresAuth: false },
  },
  {
    path: '/editor/:id?',
    name: 'Editor',
    component: () => import('../views/Editor.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/view/:id',
    name: 'Viewer',
    component: () => import('../views/Viewer.vue'),
    meta: { requiresAuth: true },
  },
  {
    path: '/share/:shareId',
    name: 'Share',
    component: () => import('../views/Share.vue'),
    meta: { requiresAuth: false },
  },
  {
    path: '/settings',
    name: 'Settings',
    component: () => import('../views/Settings.vue'),
    meta: { requiresAuth: true },
  },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
})

// 路由守卫：认证检查
router.beforeEach((to, from, next) => {
  const token = localStorage.getItem('token')
  const requiresAuth = to.meta.requiresAuth

  if (requiresAuth && !token) {
    // 需要认证但未登录，跳转到登录页
    next({ name: 'Login', query: { redirect: to.fullPath } })
  } else if ((to.name === 'Login' || to.name === 'Register') && token) {
    // 已登录用户访问登录页或注册页，跳转到首页
    next({ name: 'Home' })
  } else {
    next()
  }
})

export default router
