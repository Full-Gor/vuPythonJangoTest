<template>
  <div class="page">
    <div class="auth-container">
      <div class="card auth-card">
        <h1 class="auth-title">Inscription</h1>

        <form @submit.prevent="handleRegister">
          <div class="form-group">
            <label class="form-label">Pseudo</label>
            <input
              v-model="username"
              type="text"
              class="form-input"
              placeholder="Choisissez un pseudo"
              required
              minlength="3"
            >
          </div>

          <div class="form-group">
            <label class="form-label">Mot de passe</label>
            <input
              v-model="password"
              type="password"
              class="form-input"
              placeholder="Choisissez un mot de passe"
              required
              minlength="4"
            >
          </div>

          <div class="form-group">
            <label class="form-label">Confirmer le mot de passe</label>
            <input
              v-model="confirmPassword"
              type="password"
              class="form-input"
              placeholder="Confirmez votre mot de passe"
              required
            >
          </div>

          <p v-if="error" class="message message-error">{{ error }}</p>

          <button type="submit" class="btn btn-primary btn-block" :disabled="loading">
            {{ loading ? 'Inscription...' : 'S\'inscrire' }}
          </button>
        </form>

        <p class="auth-switch">
          Déjà un compte? <router-link to="/login">Connectez-vous</router-link>
        </p>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from '../stores/auth'

const router = useRouter()
const authStore = useAuthStore()

const username = ref('')
const password = ref('')
const confirmPassword = ref('')
const error = ref('')
const loading = ref(false)

async function handleRegister() {
  if (password.value !== confirmPassword.value) {
    error.value = 'Les mots de passe ne correspondent pas'
    return
  }

  loading.value = true
  error.value = ''

  try {
    await authStore.register(username.value, password.value)
    router.push('/')
  } catch (err) {
    error.value = err.response?.data?.username?.[0] || err.response?.data?.error || 'Erreur lors de l\'inscription'
  } finally {
    loading.value = false
  }
}
</script>
