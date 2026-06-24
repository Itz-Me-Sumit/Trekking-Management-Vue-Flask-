<template>
  <div>
    <div class="d-flex justify-content-between align-items-center mb-3">
      <h4>Trek Staff</h4>
      <button class="btn btn-success">+ Assign New Trek Staff</button>
    </div>

    <input
      v-model="searchTerm"
      type="text"
      class="form-control mb-3"
      placeholder="Search by username or ID..."
    />

    <table class="table table-bordered">
      <thead>
        <tr>
          <th>Username</th>
          <th>Treks Completed</th>
        </tr>
      </thead>
      <tbody>
        <tr
          v-for="staff in filteredStaff"
          :key="staff.staff_id"
          @click="goToProfile(staff.staff_id)"
          style="cursor: pointer;"
        >
          <td>{{ staff.username }}</td>
          <td>{{ staff.trek_count }}</td>
        </tr>
      </tbody>
    </table>
  </div>
</template>

<script>
import api from '../../api/axios'

export default {
  name: 'StaffList',

  data() {
    return {
      staffList: [],
      searchTerm: ''
    }
  },

  computed: {
    filteredStaff() {
      if (!this.searchTerm) return this.staffList
      const term = this.searchTerm.toLowerCase()
      return this.staffList.filter(staff => {
        return (
          staff.username.toLowerCase().includes(term) ||
          staff.staff_id.toString().includes(term)
        )
      })
    }
  },

  methods: {
    async fetchStaff() {
      const response = await api.get('/admin/staff')
      this.staffList = response.data
    },

    goToProfile(staffId) {
      // ye route abhi banaya nahi hai, agle step me StaffProfile.vue ke saath banayenge
      this.$router.push(`/admin/dashboard/staff/${staffId}`)
    }
  },

  // mounted lifecycle hook - component screen pe aate hi ek baar chalta hai
  // yahi sahi jagah hai API call karne ki, jab page load ho
  mounted() {
    this.fetchStaff()
  }
}
</script>