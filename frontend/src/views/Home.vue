<template>
  <div>
    <section class="hero">
      <div class="container">
        <h1>Bienvenue sur E-Shop</h1>
        <p>Découvrez notre sélection de produits de qualité aux meilleurs prix</p>
        <router-link to="/products" class="btn btn-primary">Voir les produits</router-link>
      </div>
    </section>

    <section class="page">
      <div class="container">
        <h2 class="section-title">Nos catégories</h2>
        <div v-if="loading" class="loading">
          <div class="spinner"></div>
          <p>Chargement...</p>
        </div>
        <div v-else class="grid grid-4">
          <router-link
            v-for="category in categories"
            :key="category.id"
            :to="`/categories/${category.id}`"
            class="card category-card"
          >
            <img :src="category.image || 'https://via.placeholder.com/300x150'" :alt="category.name" class="category-image">
            <h3 class="category-name">{{ category.name }}</h3>
            <p class="product-category">{{ category.product_count }} produits</p>
          </router-link>
        </div>
      </div>
    </section>

    <section class="page">
      <div class="container">
        <h2 class="section-title">Produits populaires</h2>
        <div v-if="loadingProducts" class="loading">
          <div class="spinner"></div>
          <p>Chargement...</p>
        </div>
        <div v-else class="grid grid-4">
          <div v-for="product in featuredProducts" :key="product.id" class="card product-card">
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
        <div style="text-align: center; margin-top: 2rem;">
          <router-link to="/products" class="btn btn-outline">Voir tous les produits</router-link>
        </div>
      </div>
    </section>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import api from '../api'
import { useAuthStore } from '../stores/auth'
import { useCartStore } from '../stores/cart'
import { useFavoritesStore } from '../stores/favorites'

const authStore = useAuthStore()
const cartStore = useCartStore()
const favoritesStore = useFavoritesStore()

const categories = ref([])
const featuredProducts = ref([])
const loading = ref(true)
const loadingProducts = ref(true)

onMounted(async () => {
  try {
    const [catResponse, prodResponse] = await Promise.all([
      api.get('/categories/'),
      api.get('/products/')
    ])
    categories.value = catResponse.data
    featuredProducts.value = prodResponse.data.slice(0, 8)
  } catch (error) {
    console.error('Error loading data:', error)
  } finally {
    loading.value = false
    loadingProducts.value = false
  }
})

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
