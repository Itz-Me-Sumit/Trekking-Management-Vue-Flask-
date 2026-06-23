import { defineStore } from 'pinia'

export const useAuthStore = defineStore('auth', {
  state: () => ({
    token: localStorage.getItem('token') || null,
    role: localStorage.getItem('role') || null,
    name: localStorage.getItem('name') || null,
  }),

  getters: {
    isLoggedIn: (state) => !!state.token,
  },

  actions: {
    login(token, role, name) {
      this.token = token
      this.role = role
      this.name = name
      localStorage.setItem('token', token)
      localStorage.setItem('role', role)
      localStorage.setItem('name', name)
    },

    logout() {
      this.token = null
      this.role = null
      this.name = null
      localStorage.removeItem('token')
      localStorage.removeItem('role')
      localStorage.removeItem('name')
    }
  }
})