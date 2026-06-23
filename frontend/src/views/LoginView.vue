<template>


  <div class="container mt-5">

    <div class="row justify-content-center">

      <div class="col-12 col-sm-8 col-md-6 col-lg-4">

        <div class="card p-5 shadow">

          <h3 class="mb-3 text-center">Login</h3>
          <div v-if="error" class=" text-center alert alert-danger">{{ error }}</div>

          <div class="mb-3">

            <label for="email" class="form-label mb-2">Email</label>
            <input v-model="email" type="email" name="email" id="email" placeholder="Enter Your Email" class="form-control" required>

          </div>

          <div class="mb-3">

            <label for="password" class="form-label">Password</label>
            <input v-model="password" type="password" name="password" id="password" placeholder="Enter Your Password" class="form-control" required>

          </div>

          <button @click="handleLogin" class="btn btn-primary w-100">Login</button>

          <p class="mt-3 text-center">
            New user? <router-link to="/register">Register here</router-link>
          </p>

        </div>

      </div>

    </div>

  </div>



</template>



<script>

  import axios from 'axios'
  import { useAuthStore } from '../stores/auth'

  export default{
    name:"LoginView",

    data(){
      return{
        email:"",
        password:"",
        error:"",
      }
    },

    methods:{

      async handleLogin(){

        try{
          
          const res = await axios.post('http://127.0.0.1:5000/api/auth/login' , {
            email:this.email,
            password:this.password,
          })

          const auth = useAuthStore()
          auth.login(res.data.token , res.data.role , res.data.name);
          if(res.data.role==="admin") this.$router.push('/admin/dashboard')
          else if(res.data.role==="staff") this.$router.push("/staff/dashboard")
          else this.$router.push("/trekker/dashboard")

        }

        catch(err){
          this.error = err.response?.data?.message || "Login Failed";
        }

      }

    }

  }

</script>