import Home from '@/views/home.vue'
import Login from '@/views/login.vue'
import Registrar from '@/views/registrar.vue'
import { createRouter, createWebHistory } from 'vue-router'

const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path:"/",
      name:"Home",
      component: Home
    },
    {
      path:"/Login",
      nome:"Login",
      component:Login
    },
    {
      path:"/Register",
      name: "Register",
      component: Registrar
    }
  ],
})

export default router
