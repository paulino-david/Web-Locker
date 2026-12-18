
import { createRouter, createWebHistory } from 'vue-router'
// console.log(import.meta)

export const router = createRouter({
  history: createWebHistory(import.meta.env.BASE_URL),
  routes: [
    {
      path: "/",
      name: "Home",
      component: ()=> import ('@/views/home.vue')
    },
    {
      path: "/Login",
      name: "Login",
      component: ()=> import('@/views/Sesion/login.vue')
    },
    {
      path: "/Register",
      name: "Register",
      component: ()=> import('@/views/Sesion/registrar.vue')
    },
    {
      path: "/Cambio de contraseñas",
      name: "New-Passwd",
      component: ()=> import('@/views/Sesion/passwd.vue')
    },
    {
      path: "/Verificacion de correo electronico",
      name: "Verificar email",
      component: ()=> import('@/views/Sesion/verfEmail.vue')
    },
    {
      path:"/Dashboard",
      name:"Dashboard",
      component: ()=> import("@/views/Pages/dashboard.vue")
    },
    {
      path:"/Nueva web",
      name: "Nueva web",
      component: ()=> import("@/views/Pages/add_web.vue")
    }
  ],
})

export default router
