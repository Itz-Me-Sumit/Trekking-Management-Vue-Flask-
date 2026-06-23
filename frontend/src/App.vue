<template>


  <nav class="navbar navbar-expand-lg navbar-dark bg-dark px-4">

    <a class="navbar-brand" href="/">🏔️ TrekManager</a>
    
    <div class="ms-auto">

      <template v-if="auth.isLoggedIn">

        <span class="text-light me-3">Welcome, {{ auth.name }}</span>
        <button @click="auth.logout(); $router.push('/login')" class="btn btn-outline-light">Logout</button>

      </template>

      <template v-else>

        <router-link to="/login" class="btn btn-outline-light me-2">Login</router-link>
        <router-link to="/register" class="btn btn-light">Register</router-link>

      </template>
      
  </div>

  </nav>
  <router-view />

  

</template>

<script>

  import { useAuthStore } from './stores/auth'

  export default {
    name:"app",
    computed:{
      auth(){
        return useAuthStore()
      }
    }
  }

</script>