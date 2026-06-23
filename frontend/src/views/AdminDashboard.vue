<template>
  <div class="container mt-5">
    <div class="alert alert-info">
      Welcome, <strong>{{ name }}</strong>! You are logged in as Admin.
    </div>
    <button @click="handleLogout" class="btn btn-danger">Logout</button>
  </div>
</template>

<script>
import { useAuthStore } from '../stores/auth'

export default {

  name: 'AdminDashboard',
  computed: {
    name() { return useAuthStore().name }
  },

  methods: {
    handleLogout() {
      useAuthStore().logout()
      this.$router.push('/login')
    }
  }
  
}
</script>