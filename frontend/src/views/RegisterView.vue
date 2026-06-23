<template>
  <div class="container mt-5">

    <div class="row justify-content-center">

      <div class="col-md-4">

        <div class="card p-4">

          <h3 class="mb-3 text-center">Register</h3>

          <div v-if="error" class="alert alert-danger">{{ error }}</div>
          <div v-if="success" class="alert alert-success">{{ success }}</div>

          <div class="mb-3">

            <label class="form-label">Name</label>
            <input v-model="name" type="text" class="form-control" />

          </div>


          <div class="mb-3">

            <label class="form-label">Email</label>
            <input v-model="email" type="email" class="form-control" />

          </div>


          <div class="mb-3">

            <label class="form-label">Password</label>
            <input v-model="password" type="password" class="form-control" />

          </div>


          <button @click="handleRegister" class="btn btn-success w-100">Register</button>
          <p class="mt-3 text-center">
            Already have account? <router-link to="/login">Login here</router-link>
          </p>

        </div>

      </div>

    </div>

  </div>
</template>

<script>
import axios from 'axios'

export default {
  name: 'RegisterView',
  data() {

    return {
      name: '',
      email: '',
      password: '',
      error: '',
      success: ''
    }

  },

  methods: {
    async handleRegister() {

      try {

        const res = await axios.post('http://127.0.0.1:5000/api/auth/register', {
          name: this.name,
          email: this.email,
          password: this.password
        })

        this.success = res.data.message
        this.error = ''

      } 

      catch (err) {

        this.error = err.response?.data?.message || 'Registration failed'
        this.success = ''
        
      }

    }
  }
}
</script>