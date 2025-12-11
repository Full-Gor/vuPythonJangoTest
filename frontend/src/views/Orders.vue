<template>
  <div class="page">
    <div class="container">
      <h1 class="page-title">Mes commandes</h1>

      <div v-if="loading" class="loading">
        <div class="spinner"></div>
        <p>Chargement...</p>
      </div>

      <div v-else-if="orders.length === 0" class="empty-state">
        <svg xmlns="http://www.w3.org/2000/svg" width="80" height="80" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
          <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path>
          <polyline points="14 2 14 8 20 8"></polyline>
        </svg>
        <p>Vous n'avez pas encore de commandes</p>
        <router-link to="/products" class="btn btn-primary">Commencer vos achats</router-link>
      </div>

      <div v-else class="orders-list">
        <div v-for="order in orders" :key="order.id" class="card" style="margin-bottom: 1rem;">
          <div style="padding: 1.5rem;">
            <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 1rem;">
              <div>
                <h3>Commande #{{ order.id }}</h3>
                <p style="color: var(--secondary); font-size: 0.875rem;">
                  {{ formatDate(order.created_at) }}
                </p>
              </div>
              <span class="status" :class="`status-${order.status}`">
                {{ order.status_display }}
              </span>
            </div>

            <div style="margin-bottom: 1rem;">
              <p style="font-weight: 500; margin-bottom: 0.5rem;">Articles:</p>
              <ul style="list-style: none; padding: 0;">
                <li v-for="item in order.items" :key="item.id" style="display: flex; justify-content: space-between; padding: 0.5rem 0; border-bottom: 1px solid var(--border);">
                  <span>{{ item.product_name }} x {{ item.quantity }}</span>
                  <span>{{ formatPrice(item.price * item.quantity) }}</span>
                </li>
              </ul>
            </div>

            <div style="display: flex; justify-content: space-between; align-items: center;">
              <div>
                <p style="font-size: 0.875rem; color: var(--secondary);">Adresse de livraison:</p>
                <p style="font-size: 0.875rem;">{{ order.address }}</p>
              </div>
              <div style="text-align: right;">
                <p style="font-size: 0.875rem; color: var(--secondary);">Total</p>
                <p style="font-size: 1.25rem; font-weight: 700; color: var(--primary);">{{ formatPrice(order.total) }}</p>
              </div>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import api from '../api'

const orders = ref([])
const loading = ref(true)

onMounted(async () => {
  try {
    const response = await api.get('/orders/')
    orders.value = response.data
  } catch (error) {
    console.error('Error loading orders:', error)
  } finally {
    loading.value = false
  }
})

function formatPrice(price) {
  return new Intl.NumberFormat('fr-FR', { style: 'currency', currency: 'EUR' }).format(price)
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
