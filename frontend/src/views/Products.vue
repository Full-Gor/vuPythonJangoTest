<template>
  <div class="page">
    <div class="container">
      <h1 class="page-title">Tous les produits</h1>

      <div class="search-bar">
        <input
          v-model="searchQuery"
          type="text"
          placeholder="Rechercher un produit..."
          class="search-input"
          @input="debouncedSearch"
        >
      </div>

      <div class="filters">
        <button
          class="filter-btn"
          :class="{ active: !selectedCategory }"
          @click="selectedCategory = null"
        >
          Tous
        </button>
        <button
          v-for="category in categories"
          :key="category.id"
          class="filter-btn"
          :class="{ active: selectedCategory === category.id }"
          @click="selectedCategory = category.id"
        >
          {{ category.name }}
        </button>
      </div>

      <div v-if="loading" class="loading">
        <div class="spinner"></div>
        <p>Chargement...</p>
      </div>

      <div v-else-if="filteredProducts.length === 0" class="empty-state">
        <p>Aucun produit trouvé</p>
      </div>

      <div v-else class="grid grid-4">
        <div v-for="product in filteredProducts" :key="product.id" class="card product-card">
          <router-link :to="`/products/${product.id}`">
            <img :src="product.image || 'https://via.placeholder.com/400x200'" :alt="product.name" class="product-image">
          </router-link>
          <div class="product-info">
            <p class="product-category">{{ product.category_name }}</p>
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
    </div>
  </div>
</template>

<script setup>
import { ref, computed, onMounted } from 'vue'
import api from '../api'
import { useAuthStore } from '../stores/auth'
import { useCartStore } from '../stores/cart'
import { useFavoritesStore } from '../stores/favorites'

const authStore = useAuthStore()
const cartStore = useCartStore()
const favoritesStore = useFavoritesStore()

const products = ref([])
const categories = ref([])
const loading = ref(true)
const searchQuery = ref('')
const selectedCategory = ref(null)
let searchTimeout = null

onMounted(async () => {
  try {
    const [prodResponse, catResponse] = await Promise.all([
      api.get('/products/'),
      api.get('/categories/')
    ])
    products.value = prodResponse.data
    categories.value = catResponse.data
  } catch (error) {
    console.error('Error loading products:', error)
  } finally {
    loading.value = false
  }
})

const filteredProducts = computed(() => {
  let result = products.value

  if (selectedCategory.value) {
    result = result.filter(p => p.category === selectedCategory.value)
  }

  if (searchQuery.value) {
    const query = searchQuery.value.toLowerCase()
    result = result.filter(p => p.name.toLowerCase().includes(query))
  }

  return result
})

function debouncedSearch() {
  clearTimeout(searchTimeout)
  searchTimeout = setTimeout(() => {
    // Search is reactive via computed
  }, 300)
}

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
