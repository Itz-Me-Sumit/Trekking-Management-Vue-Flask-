import { createRouter, createWebHistory } from 'vue-router'

import LoginView from '../views/LoginView.vue'
import RegisterView from '../views/RegisterView.vue'
import HomeView from '../views/HomeView.vue'
import AdminDashboard from '../views/AdminDashboard.vue'
import StaffList from '../views/admin/StaffList.vue'
import StaffProfile from '../views/admin/StaffProfile.vue'
import TreksList from '../views/admin/TreksList.vue'
import UsersList from '../views/admin/UsersList.vue'


const routes = [

  { path:'/' , component:HomeView },
  { path:'/register' , component:RegisterView },
  { path:'/login' , component:LoginView },

  {
    path: '/admin/dashboard',
    component: AdminDashboard,
    children: [
      // jab koi child route specify nahi hota, ye empty path wala default dikhega
      { path: '', component: StaffList },
      { path: 'staff', component: StaffList },
      { path: 'staff/:id', component: StaffProfile },
      { path: 'treks', component: TreksList },
      { path: 'users', component: UsersList },
    ]
  }

]

const router = createRouter({
  history:createWebHistory(),
  routes
})


export default router