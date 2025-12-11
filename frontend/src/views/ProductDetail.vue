<template>
  <div class="page">
    <div class="container">
      <div v-if="loading" class="loading">
        <div class="spinner"></div>
        <p>Chargement...</p>
      </div>

      <div v-else-if="!product" class="empty-state">
        <p>Produit non trouvé</p>
        <router-link to="/products" class="btn btn-primary">Retour aux produits</router-link>
      </div>

      <div v-else class="card product-detail">
        <img :src="product.image || 'https://via.placeholder.com/600x400'" :alt="product.name" class="product-detail-image">
        <div>
          <p class="product-category">{{ product.category_name }}</p>
          <h1 class="product-detail-name">{{ product.name }}</h1>
          <p class="product-detail-price">{{ formatPrice(product.price) }}</p>
          <p class="product-detail-description">{{ product.description }}</p>
          <p v-if="product.stock > 0" style="color: var(--success); margin-bottom: 1rem;">
            En stock ({{ product.stock }} disponibles)
          </p>
          <p v-else style="color: var(--danger); margin-bottom: 1rem;">
            Rupture de stock
          </p>

          <div class="quantity-control" style="margin-bottom: 1.5rem;">
            <button class="quantity-btn" @click="quantity > 1 && quantity--">-</button>
            <span style="min-width: 40px; text-align: center;">{{ quantity }}</span>
            <button class="quantity-btn" @click="quantity++">+</button>
          </div>

          <div style="display: flex; gap: 1rem;">
            <button
              @click="addToCart"
              class="btn btn-primary"
              :disabled="!authStore.isAuthenticated || product.stock === 0"
            >
              Ajouter au panier
            </button>
            <button
              @click="toggleFavorite"
              class="btn btn-outline"
              :disabled="!authStore.isAuthenticated"
            >
              <svg xmlns="http://www.w3.org/2000/svg" width="20" height="20" viewBox="0 0 24 24" :fill="isFavorite ? 'currentColor' : 'none'" stroke="currentColor" stroke-width="2" style="vertical-align: middle; margin-right: 0.5rem;">
                <path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"></path>
              </svg>
              {{ isFavorite ? 'Retirer des favoris' : 'Ajouter aux favoris' }}
            </button>
          </div>

          <p v-if="!authStore.isAuthenticated" style="margin-top: 1rem; color: var(--secondary);">
            <router-link to="/login" style="color: var(--primary);">Connectez-vous</router-link> pour ajouter au panier ou aux favoris.
          </p>

          <p v-if="message" class="message" :class="messageType === 'success' ? 'message-success' : 'message-error'" style="margin-top: 1rem;">
            {{ message }}
          </p>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import { useRoute } from 'vue-router'
import api from '../api'
import { useAuthStore } from '../stores/auth'
import { useCartStore } from '../stores/cart'
import { useFavoritesStore } from '../stores/favorites'

const route = useRoute()
const authStore = useAuthStore()
const cartStore = useCartStore()
const favoritesStore = useFavoritesStore()

const product = ref(null)
const loading = ref(true)
const quantity = ref(1)
const message = ref('')
const messageType = ref('success')

const isFavorite = computed(() => {
  return product.value ? favoritesStore.isFavorite(product.value.id) : false
})

onMounted(async () => {
  try {
    const response = await api.get(`/products/${route.params.id}/`)
    product.value = response.data
  } catch (error) {
    console.error('Error loading product:', error)
  } finally {
    loading.value = false
  }
})

function formatPrice(price) {
  return new Intl.NumberFormat('fr-FR', { style: 'currency', currency: 'EUR' }).format(price)
}

async function addToCart() {
  try {
    await cartStore.addToCart(product.value.id, quantity.value)
    message.value = 'Produit ajouté au panier!'
    messageType.value = 'success'
    setTimeout(() => message.value = '', 3000)
  } catch (error) {
    message.value = 'Erreur lors de l\'ajout au panier'
    messageType.value = 'error'
  }
}

async function toggleFavorite() {
  try {
    await favoritesStore.toggleFavorite(product.value.id)
    message.value = isFavorite.value ? 'Retiré des favoris' : 'Ajouté aux favoris!'
    messageType.value = 'success'
    setTimeout(() => message.value = '', 3000)
  } catch (error) {
    message.value = 'Erreur lors de la modification des favoris'
    messageType.value = 'error'
  }
}
</script>
