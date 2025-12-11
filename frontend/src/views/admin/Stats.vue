<template>
  <div>
    <h1 class="page-title">Tableau de bord</h1>

    <div v-if="loading" class="loading">
      <div class="spinner"></div>
      <p>Chargement...</p>
    </div>

    <template v-else>
      <div class="stats-grid">
        <div class="card stat-card">
          <p class="stat-value">{{ stats.total_users }}</p>
          <p class="stat-label">Utilisateurs</p>
        </div>
        <div class="card stat-card">
          <p class="stat-value">{{ stats.total_products }}</p>
          <p class="stat-label">Produits</p>
        </div>
        <div class="card stat-card">
          <p class="stat-value">{{ stats.total_orders }}</p>
          <p class="stat-label">Commandes</p>
        </div>
        <div class="card stat-card">
          <p class="stat-value">{{ formatPrice(stats.total_revenue) }}</p>
          <p class="stat-label">Revenus</p>
        </div>
      </div>

      <div style="display: grid; grid-template-columns: 1fr 1fr; gap: 1.5rem;">
        <div class="card" style="padding: 1.5rem;">
          <h3 style="margin-bottom: 1rem;">Commandes en attente</h3>
          <p style="font-size: 3rem; font-weight: 700; color: var(--warning);">{{ stats.pending_orders }}</p>
          <router-link to="/admin/orders" class="btn btn-outline btn-sm" style="margin-top: 1rem;">
            Voir les commandes
          </router-link>
        </div>
        <div class="card" style="padding: 1.5rem;">
          <h3 style="margin-bottom: 1rem;">Messages non lus</h3>
          <p style="font-size: 3rem; font-weight: 700; color: var(--primary);">{{ stats.unread_messages }}</p>
          <router-link to="/admin/messages" class="btn btn-outline btn-sm" style="margin-top: 1rem;">
            Voir les messages
          </router-link>
        </div>
      </div>

      <div class="card" style="padding: 1.5rem; margin-top: 1.5rem;">
        <h3 style="margin-bottom: 1rem;">Résumé</h3>
        <p style="color: var(--secondary);">
          Bienvenue dans le tableau de bord administrateur. Vous pouvez gérer les produits,
          les catégories, les commandes, les utilisateurs et les messages de contact depuis cette interface.
        </p>
      </div>
    </template>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import api from '../../api'

const stats = ref({
  total_users: 0,
  total_products: 0,
  total_categories: 0,
  total_orders: 0,
  pending_orders: 0,
  total_revenue: 0,
  unread_messages: 0
})
const loading = ref(true)

onMounted(async () => {
  try {
    const response = await api.get('/admin/stats/')
    stats.value = response.data
  } catch (error) {
    console.error('Error loading stats:', error)
  } finally {
    loading.value = false
  }
})

function formatPrice(price) {
  return new Intl.NumberFormat('fr-FR', { style: 'currency', currency: 'EUR' }).format(price)
}
</script>
