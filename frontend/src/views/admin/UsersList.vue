<template>
  <div>
    <h4 class="mb-3">Trekkers</h4>

    <input
      v-model="searchTerm"
      type="text"
      class="form-control mb-3"
      placeholder="Search by name, email or ID..."
    />

    <table class="table table-bordered">
      <thead>
        <tr>
          <th>Name</th>
          <th>Email</th>
          <th>Total Bookings</th>
          <th>Status</th>
          <th>Action</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="user in filteredUsers" :key="user.id">
          <td>{{ user.name }}</td>
          <td>{{ user.email }}</td>
          <td>{{ user.booking_count }}</td>
          <td>
            <span :class="user.is_active ? 'badge bg-success' : 'badge bg-danger'">
              {{ user.is_active ? 'Active' : 'Deactivated' }}
            </span>
          </td>
          <td>
            <button
              class="btn btn-sm"
              :class="user.is_active ? 'btn-outline-danger' : 'btn-outline-success'"
              @click="toggleStatus(user.id)"
            >
              {{ user.is_active ? 'Deactivate' : 'Activate' }}
            </button>
          </td>
        </tr>
      </tbody>
    </table>
  </div>
</template>
<script>
import api from '../../api/axios'
export default {
  name: 'UsersList',
  data() {
    return {
      usersList: [],
      searchTerm: ''
    }
  },
  computed: {
    filteredUsers() {
      if (!this.searchTerm) return this.usersList
      const term = this.searchTerm.toLowerCase()
      return this.usersList.filter(user => {
        return (
          user.name.toLowerCase().includes(term) ||
          user.email.toLowerCase().includes(term) ||
          user.id.toString().includes(term)
        )
      })
    }
  },
  methods: {
    async fetchUsers() {
      const response = await api.get('/admin/users')
      this.usersList = response.data
    },
    async toggleStatus(userId) {
      await api.patch(`/admin/users/${userId}/toggle-status`)
      this.fetchUsers()
      // list refresh kar rahe hai taaki naya status (Active/Deactivated) turant dikhe
    }
  },
  mounted() {
    this.fetchUsers()
  }
}
</script>