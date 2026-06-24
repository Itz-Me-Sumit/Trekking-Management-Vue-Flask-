<template>
  <div v-if="staff">

    <!-- Top section - profile pic, naam, joining date, experience, rating -->
    <div class="d-flex justify-content-between align-items-start mb-4 p-3 border rounded">
      <div class="d-flex">
        <img
          :src="staff.profile_pic || 'https://via.placeholder.com/100'"
          class="rounded-circle me-3"
          width="100"
          height="100"
        />
        <div>
          <h4>{{ staff.username }}</h4>

          <button
            class="btn btn-sm mt-2"
            :class="staff.is_active ? 'btn-outline-danger' : 'btn-outline-success'"
            @click="toggleStaffStatus"
          >
            {{ staff.is_active ? 'Deactivate Staff' : 'Activate Staff' }}
          </button>
        </div>
      </div>

      <div class="text-end">
        <p class="mb-1"><strong>Joining Date:</strong> {{ formattedDate }}</p>
        <p class="mb-1"><strong>Treks Completed:</strong> {{ staff.experience }}</p>
        <p class="mb-0"><strong>Rating:</strong> ⭐ Coming Soon</p>
        <!-- rating abhi backend me bhi add nahi kiya, placeholder rakha hai -->
      </div>
    </div>

    <!-- Treks history -->
    <h5 class="mb-3">Previous Treks</h5>
    <table class="table table-bordered">
      <thead>
        <tr>
          <th>Trek Name</th>
          <th>Trekkers Count</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="(trek, index) in staff.treks_history" :key="index">
          <td>{{ trek.trek_name }}</td>
          <td>{{ trek.trekker_count }}</td>
        </tr>
      </tbody>
    </table>

  </div>
</template>

<script>
import api from '../../api/axios'

export default {
  name: 'StaffProfile',

  data() {
    return {
      staff: null
    }
  },

  computed: {
    formattedDate() {
      if (!this.staff || !this.staff.joining_date) return ''
      // backend se ISO string aata hai, isko readable date me convert kar rahe hai
      return new Date(this.staff.joining_date).toLocaleDateString()
    }
  },

  methods: {
    async fetchProfile() {
      // this.$route.params.id - URL me jo :id likha tha, wahi yaha milega
      const response = await api.get(`/admin/staff/${this.$route.params.id}`)
      this.staff = response.data
    },

    async toggleStaffStatus() {
      await api.patch(`/admin/staff/${this.staff.staff_id}/toggle-status`)
      this.fetchProfile()
      // profile refresh kar rahe hai taaki naya status (Active/Deactivated) turant dikhe
    }
  },

  mounted() {
    this.fetchProfile()
  }
}
</script>