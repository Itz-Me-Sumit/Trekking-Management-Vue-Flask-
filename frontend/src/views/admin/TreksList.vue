<template>
  <div>
    <div class="d-flex justify-content-between align-items-center mb-3">
      <h4>Treks</h4>
      <button class="btn btn-success" @click="openCreateForm">+ Add New Trek</button>
    </div>

    <input
      v-model="searchTerm"
      type="text"
      class="form-control mb-3"
      placeholder="Search by name, location or ID..."
    />

    <!-- Form - sirf showForm true hone par dikhega -->
    <div v-if="showForm" class="border rounded p-3 mb-4">
      <h5>{{ editingTrekId ? 'Edit Trek' : 'Create New Trek' }}</h5>

      <div class="row g-2">
        <div class="col-md-6">
          <input v-model="form.name" class="form-control" placeholder="Trek Name" />
        </div>
        <div class="col-md-6">
          <input v-model="form.location" class="form-control" placeholder="Location" />
        </div>
        <div class="col-md-12">
          <textarea v-model="form.description" class="form-control" placeholder="Description"></textarea>
        </div>
        <div class="col-md-3">
          <select v-model="form.difficulty" class="form-control">
            <option value="Easy">Easy</option>
            <option value="Medium">Medium</option>
            <option value="Hard">Hard</option>
          </select>
        </div>
        <div class="col-md-3">
          <input v-model.number="form.duration_days" type="number" class="form-control" placeholder="Duration (days)" />
        </div>
        <div class="col-md-3">
          <input v-model.number="form.total_slots" type="number" class="form-control" placeholder="Total Slots" />
        </div>
        <div class="col-md-3">
          <input v-model.number="form.price" type="number" class="form-control" placeholder="Price" />
        </div>
      </div>

      <div class="mt-3">
        <button class="btn btn-primary me-2" @click="saveTrek">
          {{ editingTrekId ? 'Update' : 'Create' }}
        </button>
        <button class="btn btn-secondary" @click="showForm = false">Cancel</button>
      </div>
    </div>

    <!-- Assign Staff Panel - sirf showAssignPanel true hone par dikhega -->
    <div v-if="showAssignPanel" class="border rounded p-3 mb-4">
      <h5>Assign Staff — {{ assigningTrekName }}</h5>

      <div class="d-flex mb-3">
        <select v-model="selectedStaffId" class="form-control me-2">
          <option disabled value="">Select Staff</option>
          <option v-for="staff in allStaffList" :key="staff.staff_id" :value="staff.staff_id">
            {{ staff.username }}
          </option>
        </select>
        <button class="btn btn-primary" @click="assignStaff">Assign</button>
      </div>

      <h6>Currently Assigned:</h6>
      <ul class="list-group">
        <li
          v-for="a in assignedStaffList"
          :key="a.trek_staff_id"
          class="list-group-item d-flex justify-content-between align-items-center"
        >
          {{ a.username }}
          <button class="btn btn-sm btn-outline-danger" @click="removeStaff(a.trek_staff_id)">Remove</button>
        </li>
      </ul>

      <button class="btn btn-secondary mt-3" @click="showAssignPanel = false">Close</button>
    </div>

    <!-- Treks Table -->
    <table class="table table-bordered">
      <thead>
        <tr>
          <th>Name</th>
          <th>Location</th>
          <th>Difficulty</th>
          <th>Slots (Available/Total)</th>
          <th>Price</th>
          <th>Status</th>
          <th>Actions</th>
        </tr>
      </thead>
      <tbody>
        <tr v-for="trek in filteredTreks" :key="trek.id">
          <td>{{ trek.name }}</td>
          <td>{{ trek.location }}</td>
          <td>{{ trek.difficulty }}</td>
          <td>{{ trek.available_slots }} / {{ trek.total_slots }}</td>
          <td>₹{{ trek.price }}</td>
          <td>{{ trek.status }}</td>
          <td>
            <button class="btn btn-sm btn-outline-primary me-2" @click="openEditForm(trek)">Edit</button>
            <button class="btn btn-sm btn-outline-secondary me-2" @click="openAssignPanel(trek)">Assign Staff</button>
            <button class="btn btn-sm btn-outline-danger" @click="deleteTrek(trek.id)">Delete</button>
          </td>
        </tr>
      </tbody>
    </table>
  </div>
</template>

<script>
import api from '../../api/axios'

export default {
  name: 'TreksList',

  data() {
    return {
      treksList: [],
      searchTerm: '',
      showForm: false,
      editingTrekId: null,
      // form ka ek default/empty shape - create aur edit dono isi object ko use karte hai
      form: {
        name: '',
        description: '',
        location: '',
        difficulty: 'Easy',
        duration_days: null,
        total_slots: null,
        price: null
      },

      // naye fields - Assign Staff panel ke liye
      showAssignPanel: false,
      assigningTrekId: null,
      assigningTrekName: '',
      assignedStaffList: [],
      allStaffList: [],
      selectedStaffId: ''
    }
  },

  computed: {
    filteredTreks() {
      if (!this.searchTerm) return this.treksList
      const term = this.searchTerm.toLowerCase()
      return this.treksList.filter(trek => {
        return (
          trek.name.toLowerCase().includes(term) ||
          trek.location.toLowerCase().includes(term) ||
          trek.id.toString().includes(term)
        )
      })
    }
  },

  methods: {
    async fetchTreks() {
      const response = await api.get('/admin/treks')
      this.treksList = response.data
    },

    openCreateForm() {
      this.editingTrekId = null
      // form reset kar rahe hai khaali values pe, taaki purana edit ka data na reh jaye
      this.form = { name: '', description: '', location: '', difficulty: 'Easy', duration_days: null, total_slots: null, price: null }
      this.showForm = true
    },

    openEditForm(trek) {
      this.editingTrekId = trek.id
      // form ko existing trek ke data se bhar rahe hai
      this.form = {
        name: trek.name,
        description: trek.description,
        location: trek.location,
        difficulty: trek.difficulty,
        duration_days: trek.duration_days,
        total_slots: trek.total_slots,
        price: trek.price
      }
      this.showForm = true
    },

    async saveTrek() {
      if (this.editingTrekId) {
        // edit mode - PUT call
        await api.put(`/admin/treks/${this.editingTrekId}`, this.form)
      } else {
        // create mode - POST call
        await api.post('/admin/treks', this.form)
      }
      this.showForm = false
      this.fetchTreks()
      // fetchTreks() dobara call kar rahe hai taaki list me naya/updated data turant reflect ho
    },

    async deleteTrek(trekId) {
      try {
        await api.delete(`/admin/treks/${trekId}`)
        this.fetchTreks()
      } catch (error) {
        // backend agar 400 bheje (booking exist karta hai), to wo message yaha dikhao
        alert(error.response.data.message)
      }
    },

    async openAssignPanel(trek) {
      this.assigningTrekId = trek.id
      this.assigningTrekName = trek.name
      this.selectedStaffId = ''
      this.showAssignPanel = true

      // dropdown ke liye saare staff laao, aur is trek pe already kaun assigned hai wo bhi
      const allStaffResponse = await api.get('/admin/staff')
      this.allStaffList = allStaffResponse.data

      await this.fetchAssignedStaff()
    },

    async fetchAssignedStaff() {
      const response = await api.get(`/admin/treks/${this.assigningTrekId}/staff`)
      this.assignedStaffList = response.data
    },

    async assignStaff() {
      if (!this.selectedStaffId) return
      try {
        await api.post(`/admin/treks/${this.assigningTrekId}/assign-staff`, {
          staff_id: this.selectedStaffId
        })
        this.selectedStaffId = ''
        this.fetchAssignedStaff()
        // assigned list refresh ho jayegi, dropdown me staff abhi bhi dikhega
        // (chaho to baad me already-assigned staff ko dropdown se filter kar sakte ho)
      } catch (error) {
        alert(error.response.data.message)
      }
    },

    async removeStaff(trekStaffId) {
      await api.delete(`/admin/trek-staff/${trekStaffId}`)
      this.fetchAssignedStaff()
    }
  },

  mounted() {
    this.fetchTreks()
  }
}
</script>