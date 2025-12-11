<template>
  <div>
    <h1 class="page-title">Messages de contact</h1>

    <div v-if="loading" class="loading">
      <div class="spinner"></div>
      <p>Chargement...</p>
    </div>

    <div v-else-if="messages.length === 0" class="empty-state">
      <p>Aucun message pour le moment</p>
    </div>

    <div v-else>
      <div v-for="message in messages" :key="message.id" class="card" style="margin-bottom: 1rem; padding: 1.5rem;">
        <div style="display: flex; justify-content: space-between; align-items: flex-start;">
          <div>
            <div style="display: flex; align-items: center; gap: 1rem; margin-bottom: 0.5rem;">
              <h3>{{ message.subject }}</h3>
              <span v-if="!message.is_read" class="status status-pending">Non lu</span>
              <span v-else class="status status-delivered">Lu</span>
            </div>
            <p style="color: var(--secondary); font-size: 0.875rem; margin-bottom: 1rem;">
              De: <strong>{{ message.name }}</strong> - {{ formatDate(message.created_at) }}
            </p>
            <p style="white-space: pre-wrap;">{{ message.message }}</p>
          </div>
          <div style="display: flex; gap: 0.5rem;">
            <button
              v-if="!message.is_read"
              @click="markAsRead(message.id)"
              class="btn btn-outline btn-sm"
            >
              Marquer comme lu
            </button>
            <button @click="deleteMessage(message.id)" class="btn btn-danger btn-sm">
              Supprimer
            </button>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import api from '../../api'

const messages = ref([])
const loading = ref(true)

onMounted(async () => {
  await loadData()
})

async function loadData() {
  try {
    const response = await api.get('/contact/')
    messages.value = response.data
  } catch (err) {
    console.error('Error loading messages:', err)
  } finally {
    loading.value = false
  }
}

async function markAsRead(id) {
  try {
    await api.patch(`/contact/${id}/mark_read/`)
    await loadData()
  } catch (err) {
    console.error('Error marking message as read:', err)
  }
}

async function deleteMessage(id) {
  if (confirm('Êtes-vous sûr de vouloir supprimer ce message?')) {
    try {
      await api.delete(`/contact/${id}/`)
      await loadData()
    } catch (err) {
      console.error('Error deleting message:', err)
    }
  }
}

function formatDate(date) {
  return new Date(date).toLocaleDateString('fr-FR', {
    day: 'numeric',
    month: 'long',
    year: 'numeric',
    hour: '2-digit',
    minute: '2-digit'
  })
}
</script>
