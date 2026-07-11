import { defineStore } from "pinia";

export const useAuthStore = defineStore("auth", {
  state() {
    return {
      isAuthenticated: !!localStorage.getItem("token"),
      role: null,
      username: null
    }
  },
  actions: {
    login(token, username, role) {
      localStorage.setItem("token", token);
      localStorage.setItem("role", role);
      localStorage.setItem("username", username);

      this.isAuthenticated = true;
      this.username = username;
      this.role = role;
    },
    logout() {
      localStorage.removeItem("token");
      localStorage.removeItem("role");
      localStorage.removeItem("username");

      this.isAuthenticated = false;
      this.username = null;
      this.role = null;
    },
    checkLoggedIn() {
      this.isAuthenticated = !!localStorage.getItem("token");
    }
  },
  persist: true
});