import axios from 'axios'
import { useAuthStore } from '../stores/auth'

const api = axios.create({
  baseURL: 'http://localhost:5000/api'
})

// interceptor - har request jaane se PEHLE ye chalega
// auth store se token uthayega aur Authorization header me chipka dega automatically
// isse har component me manually header likhne ki zarurat nahi padegi
api.interceptors.request.use((config) => {
  const authStore = useAuthStore()
  if (authStore.token) {
    config.headers.Authorization = `Bearer ${authStore.token}`
  }
  return config
})

export default api