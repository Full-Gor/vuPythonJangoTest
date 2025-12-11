import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import api from '../api'

export const useFavoritesStore = defineStore('favorites', () => {
  const items = ref([])
  const loading = ref(false)

  const count = computed(() => items.value.length)

  const productIds = computed(() => {
    return items.value.map(item => item.product.id)
  })

  async function fetchFavorites() {
    loading.value = true
    try {
      const response = await api.get('/favorites/')
      items.value = response.data
    } catch (error) {
      console.error('Error fetching favorites:', error)
    } finally {
      loading.value = false
    }
  }

  async function addToFavorites(productId) {
    try {
      await api.post('/favorites/', { product_id: productId })
      await fetchFavorites()
    } catch (error) {
      throw error
    }
  }

  async function removeFromFavorites(productId) {
    try {
      await api.delete(`/favorites/remove/?product_id=${productId}`)
      await fetchFavorites()
    } catch (error) {
      throw error
    }
  }

  function isFavorite(productId) {
    return productIds.value.includes(productId)
  }

  async function toggleFavorite(productId) {
    if (isFavorite(productId)) {
      await removeFromFavorites(productId)
    } else {
      await addToFavorites(productId)
    }
  }

  function reset() {
    items.value = []
  }

  return {
    items,
    loading,
    count,
    productIds,
    fetchFavorites,
    addToFavorites,
    removeFromFavorites,
    isFavorite,
    toggleFavorite,
    reset
  }
})
