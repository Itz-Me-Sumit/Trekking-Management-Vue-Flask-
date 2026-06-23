import { createRouter, createWebHistory } from 'vue-router'

import LoginView from '../views/LoginView.vue'
import RegisterView from '../views/RegisterView.vue'
import HomeView from '../views/HomeView.vue'

const routes = [

  { path:'/' , component:HomeView },
  { path:'/register' , component:RegisterView },
  { path:'/login' , component:LoginView },
  


]

const router = createRouter({
  history:createWebHistory(),
  routes
})


export default router