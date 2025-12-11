<template>
  <div class="page">
    <div class="container" style="max-width: 600px;">
      <h1 class="page-title">Contactez-nous</h1>

      <div v-if="success" class="message message-success">
        <p>Votre message a été envoyé avec succès!</p>
        <p>Nous vous répondrons dans les plus brefs délais.</p>
      </div>

      <div v-else class="card" style="padding: 2rem;">
        <form @submit.prevent="handleSubmit">
          <div class="form-group">
            <label class="form-label">Votre nom</label>
            <input
              v-model="form.name"
              type="text"
              class="form-input"
              placeholder="Entrez votre nom"
              required
            >
          </div>

          <div class="form-group">
            <label class="form-label">Sujet</label>
            <input
              v-model="form.subject"
              type="text"
              class="form-input"
              placeholder="Sujet de votre message"
              required
            >
          </div>

          <div class="form-group">
            <label class="form-label">Message</label>
            <textarea
              v-model="form.message"
              class="form-input form-textarea"
              placeholder="Écrivez votre message ici..."
              required
              rows="6"
            ></textarea>
          </div>

          <p v-if="error" class="message message-error">{{ error }}</p>

          <button type="submit" class="btn btn-primary btn-block" :disabled="loading">
            {{ loading ? 'Envoi...' : 'Envoyer le message' }}
          </button>
        </form>
      </div>

      <div style="margin-top: 2rem;">
        <h2 class="section-title">Informations de contact</h2>
        <div class="card" style="padding: 1.5rem;">
          <p style="margin-bottom: 1rem;">
            <strong>Adresse:</strong><br>
            123 Rue du Commerce<br>
            75001 Paris, France
          </p>
          <p style="margin-bottom: 1rem;">
            <strong>Téléphone:</strong><br>
            +33 1 23 45 67 89
          </p>
          <p>
            <strong>Horaires:</strong><br>
            Lundi - Vendredi: 9h - 18h<br>
            Samedi: 10h - 16h
          </p>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive } from 'vue'
import api from '../api'

const form = reactive({
  name: '',
  subject: '',
  message: ''
})

const loading = ref(false)
const error = ref('')
const success = ref(false)

async function handleSubmit() {
  loading.value = true
  error.value = ''

  try {
    await api.post('/contact/', form)
    success.value = true
  } catch (err) {
    error.value = 'Erreur lors de l\'envoi du message. Veuillez réessayer.'
  } finally {
    loading.value = false
  }
}
</script>
