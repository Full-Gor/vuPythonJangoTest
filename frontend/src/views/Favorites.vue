<template>
  <div class="page">
    <div class="container">
      <h1 class="page-title">Mes favoris</h1>

      <div v-if="favoritesStore.loading" class="loading">
        <div class="spinner"></div>
        <p>Chargement...</p>
      </div>

      <div v-else-if="favoritesStore.items.length === 0" class="empty-state">
        <svg xmlns="http://www.w3.org/2000/svg" width="80" height="80" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
          <path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"></path>
        </svg>
        <p>Vous n'avez pas encore de favoris</p>
        <router-link to="/products" class="btn btn-primary">Découvrir nos produits</router-link>
      </div>

      <div v-else class="grid grid-4">
        <div v-for="item in favoritesStore.items" :key="item.id" class="card product-card">
          <router-link :to="`/products/${item.product.id}`">
            <img :src="item.product.image || 'https://via.placeholder.com/400x200'" :alt="item.product.name" class="product-image">
          </router-link>
          <div class="product-info">
            <p class="product-category">{{ item.product.category_name }}</p>
            <router-link :to="`/products/${item.product.id}`">
              <h3 class="product-name">{{ item.product.name }}</h3>
            </router-link>
            <p class="product-price">{{ formatPrice(item.product.price) }}</p>
            <div class="product-actions">
              <button @click="addToCart(item.product.id)" class="btn btn-primary btn-sm">
                Ajouter au panier
              </button>
              <button @click="removeFromFavorites(item.product.id)" class="btn btn-danger btn-sm">
                Retirer
              </button>
            </div>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { onMounted } from 'vue'
import { useCartStore } from '../stores/cart'
import { useFavoritesStore } from '../stores/favorites'

const cartStore = useCartStore()
const favoritesStore = useFavoritesStore()

onMounted(() => {
  favoritesStore.fetchFavorites()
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

async function removeFromFavorites(productId) {
  try {
    await favoritesStore.removeFromFavorites(productId)
  } catch (error) {
    console.error('Error removing from favorites:', error)
  }
}
</script>
