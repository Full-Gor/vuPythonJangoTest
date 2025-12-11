<template>
  <div class="page">
    <div class="auth-container">
      <div class="card auth-card">
        <h1 class="auth-title">Connexion</h1>

        <form @submit.prevent="handleLogin">
          <div class="form-group">
            <label class="form-label">Pseudo</label>
            <input
              v-model="username"
              type="text"
              class="form-input"
              placeholder="Entrez votre pseudo"
              required
            >
          </div>

          <div class="form-group">
            <label class="form-label">Mot de passe</label>
            <input
              v-model="password"
              type="password"
              class="form-input"
              placeholder="Entrez votre mot de passe"
              required
            >
          </div>

          <p v-if="error" class="message message-error">{{ error }}</p>

          <button type="submit" class="btn btn-primary btn-block" :disabled="loading">
            {{ loading ? 'Connexion...' : 'Se connecter' }}
          </button>
        </form>

        <p class="auth-switch">
          Pas encore de compte? <router-link to="/register">Inscrivez-vous</router-link>
        </p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter, useRoute } from 'vue-router'
import { useAuthStore } from '../stores/auth'
import { useCartStore } from '../stores/cart'
import { useFavoritesStore } from '../stores/favorites'

const router = useRouter()
const route = useRoute()
const authStore = useAuthStore()
const cartStore = useCartStore()
const favoritesStore = useFavoritesStore()

const username = ref('')
const password = ref('')
const error = ref('')
const loading = ref(false)

async function handleLogin() {
  loading.value = true
  error.value = ''

  try {
    await authStore.login(username.value, password.value)
    await Promise.all([
      cartStore.fetchCart(),
      favoritesStore.fetchFavorites()
    ])
    const redirect = route.query.redirect || '/'
    router.push(redirect)
  } catch (err) {
    error.value = err.response?.data?.error || 'Erreur de connexion'
  } finally {
    loading.value = false
  }
}
</script>
