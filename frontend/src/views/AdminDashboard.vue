<template>
  <div class="d-flex" style="min-height: 100vh;">

    <!-- Sidebar -->
    <div class="bg-dark text-white p-3" style="width: 220px;">
      <h5 class="mb-4">Admin Panel</h5>

      <div class="mb-3 small text-secondary">
        Welcome, <strong class="text-white">{{ name }}</strong>
      </div>

      <ul class="nav flex-column">
        <li class="nav-item mb-2">
          <router-link to="/admin/dashboard/staff" class="nav-link text-white">
            Trek Staff
          </router-link>
        </li>
        <!-- aage Trekkers, Treks ke buttons yahi pattern follow karke add honge -->

        <li class="nav-item mb-2">
          <router-link to="/admin/dashboard/treks" class="nav-link text-white">
            Treks
          </router-link>
        </li>

        <li class="nav-item mb-2">
          <router-link to="/admin/dashboard/users" class="nav-link text-white">
            Users
          </router-link>
        </li>

      </ul>

      <button @click="handleLogout" class="btn btn-danger btn-sm mt-4 w-100">Logout</button>
    </div>

    <!-- Content area - yahi pe StaffList ya StaffProfile load hoga route ke hisab se -->
    <div class="flex-grow-1 p-4">
      <router-view></router-view>
    </div>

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