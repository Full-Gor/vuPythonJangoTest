<template>
  <div>
    <h1 class="page-title">Gestion des commandes</h1>

    <div v-if="loading" class="loading">
      <div class="spinner"></div>
      <p>Chargement...</p>
    </div>

    <div v-else-if="orders.length === 0" class="empty-state">
      <p>Aucune commande pour le moment</p>
    </div>

    <div v-else class="card table-container">
      <table class="table">
        <thead>
          <tr>
            <th>ID</th>
            <th>Date</th>
            <th>Articles</th>
            <th>Total</th>
            <th>Statut</th>
            <th>Actions</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="order in orders" :key="order.id">
            <td>#{{ order.id }}</td>
            <td>{{ formatDate(order.created_at) }}</td>
            <td>
              <ul style="list-style: none; padding: 0; margin: 0; font-size: 0.875rem;">
                <li v-for="item in order.items" :key="item.id">
                  {{ item.product_name }} x{{ item.quantity }}
                </li>
              </ul>
            </td>
            <td>{{ formatPrice(order.total) }}</td>
            <td>
              <span class="status" :class="`status-${order.status}`">
                {{ order.status_display }}
              </span>
            </td>
            <td>
              <select
                :value="order.status"
                @change="updateStatus(order.id, $event.target.value)"
                class="form-input"
                style="width: auto; padding: 0.5rem;"
              >
                <option value="pending">En attente</option>
                <option value="confirmed">Confirmée</option>
                <option value="shipped">Expédiée</option>
                <option value="delivered">Livrée</option>
                <option value="cancelled">Annulée</option>
              </select>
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

const orders = ref([])
const loading = ref(true)

onMounted(async () => {
  await loadData()
})

async function loadData() {
  try {
    const response = await api.get('/orders/')
    orders.value = response.data
  } catch (err) {
    console.error('Error loading orders:', err)
  } finally {
    loading.value = false
  }
}

async function updateStatus(orderId, newStatus) {
  try {
    await api.patch(`/orders/${orderId}/update_status/`, { status: newStatus })
    await loadData()
  } catch (err) {
    console.error('Error updating order status:', err)
  }
}

function formatPrice(price) {
  return new Intl.NumberFormat('fr-FR', { style: 'currency', currency: 'EUR' }).format(price)
}

function formatDate(date) {
  return new Date(date).toLocaleDateString('fr-FR', {
    day: 'numeric',
    month: 'short',
    year: 'numeric'
  })
}
</script>
