<template>
  <div class="page">
    <div class="container">
      <div v-if="loading" class="loading">
        <div class="spinner"></div>
        <p>Chargement...</p>
      </div>

      <template v-else>
        <h1 class="page-title">{{ category?.name || 'Catégorie' }}</h1>
        <p v-if="category?.description" style="color: var(--secondary); margin-bottom: 2rem;">{{ category.description }}</p>

        <div v-if="products.length === 0" class="empty-state">
          <p>Aucun produit dans cette catégorie</p>
          <router-link to="/products" class="btn btn-primary">Voir tous les produits</router-link>
        </div>

        <div v-else class="grid grid-4">
          <div v-for="product in products" :key="product.id" class="card product-card">
            <router-link :to="`/products/${product.id}`">
              <img :src="product.image || 'https://via.placeholder.com/400x200'" :alt="product.name" class="product-image">
            </router-link>
            <div class="product-info">
              <router-link :to="`/products/${product.id}`">
                <h3 class="product-name">{{ product.name }}</h3>
              </router-link>
              <p class="product-price">{{ formatPrice(product.price) }}</p>
              <div class="product-actions">
                <button @click="addToCart(product.id)" class="btn btn-primary btn-sm" :disabled="!authStore.isAuthenticated">
                  Ajouter au panier
                </button>
                <button @click="toggleFavorite(product.id)" class="btn btn-outline btn-sm" :disabled="!authStore.isAuthenticated">
                  <svg xmlns="http://www.w3.org/2000/svg" width="16" height="16" viewBox="0 0 24 24" :fill="isFavorite(product.id) ? 'currentColor' : 'none'" stroke="currentColor" stroke-width="2">
                    <path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"></path>
                  </svg>
                </button>
              </div>
            </div>
          </div>
        </div>
      </template>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted, watch } from 'vue'
import { useRoute } from 'vue-router'
import api from '../api'
import { useAuthStore } from '../stores/auth'
import { useCartStore } from '../stores/cart'
import { useFavoritesStore } from '../stores/favorites'

const route = useRoute()
const authStore = useAuthStore()
const cartStore = useCartStore()
const favoritesStore = useFavoritesStore()

const category = ref(null)
const products = ref([])
const loading = ref(true)

async function loadCategory() {
  loading.value = true
  try {
    const [catResponse, prodResponse] = await Promise.all([
      api.get(`/categories/${route.params.id}/`),
      api.get(`/products/?category=${route.params.id}`)
    ])
    category.value = catResponse.data
    products.value = prodResponse.data
  } catch (error) {
    console.error('Error loading category:', error)
  } finally {
    loading.value = false
  }
}

onMounted(loadCategory)

watch(() => route.params.id, loadCategory)

function formatPrice(price) {
  return new Intl.NumberFormat('fr-FR', { style: 'currency', currency: 'EUR' }).format(price)
}

async function addToCart(productId) {
  try {
    await cartStore.addToCart(productId)
  } catch (error) {
    console.error('Error adding to cart:', error)
  }
}

function isFavorite(productId) {
  return favoritesStore.isFavorite(productId)
}

async function toggleFavorite(productId) {
  try {
    await favoritesStore.toggleFavorite(productId)
  } catch (error) {
    console.error('Error toggling favorite:', error)
  }
}
</script>
