<template>
  <div>
    <h1 class="page-title">Gestion des utilisateurs</h1>

    <div v-if="loading" class="loading">
      <div class="spinner"></div>
      <p>Chargement...</p>
    </div>

    <div v-else class="card table-container">
      <table class="table">
        <thead>
          <tr>
            <th>ID</th>
            <th>Pseudo</th>
            <th>Date d'inscription</th>
            <th>Rôle</th>
            <th>Actions</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="user in users" :key="user.id">
            <td>{{ user.id }}</td>
            <td>{{ user.username }}</td>
            <td>{{ formatDate(user.date_joined) }}</td>
            <td>
              <span class="status" :class="user.is_admin ? 'status-confirmed' : 'status-pending'">
                {{ user.is_admin ? 'Admin' : 'Utilisateur' }}
              </span>
            </td>
            <td>
              <button
                v-if="!user.is_admin"
                @click="deleteUser(user.id)"
                class="btn btn-danger btn-sm"
              >
                Supprimer
              </button>
              <span v-else style="color: var(--secondary);">-</span>
            </td>
          </tr>
        </tbody>
      </table>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import api from '../../api'

const users = ref([])
const loading = ref(true)

onMounted(async () => {
  await loadData()
})

async function loadData() {
  try {
    const response = await api.get('/admin/users/')
    users.value = response.data
  } catch (err) {
    console.error('Error loading users:', err)
  } finally {
    loading.value = false
  }
}

async function deleteUser(id) {
  if (confirm('Êtes-vous sûr de vouloir supprimer cet utilisateur?')) {
    try {
      await api.delete(`/admin/users/${id}/`)
      await loadData()
    } catch (err) {
      console.error('Error deleting user:', err)
    }
  }
}

function formatDate(date) {
  return new Date(date).toLocaleDateString('fr-FR', {
    day: 'numeric',
    month: 'long',
    year: 'numeric'
  })
}
</script>
