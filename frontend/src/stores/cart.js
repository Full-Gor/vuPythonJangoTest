import { defineStore } from 'pinia'
import { ref, computed } from 'vue'
import api from '../api'

export const useCartStore = defineStore('cart', () => {
  const items = ref([])
  const loading = ref(false)

  const itemCount = computed(() => {
    return items.value.reduce((total, item) => total + item.quantity, 0)
  })

  const total = computed(() => {
    return items.value.reduce((sum, item) => {
      return sum + (parseFloat(item.product.price) * item.quantity)
    }, 0)
  })

  async function fetchCart() {
    loading.value = true
    try {
      const response = await api.get('/cart/')
      items.value = response.data
    } catch (error) {
      console.error('Error fetching cart:', error)
    } finally {
      loading.value = false
    }
  }

  async function addToCart(productId, quantity = 1) {
    try {
      await api.post('/cart/', { product_id: productId, quantity })
      await fetchCart()
    } catch (error) {
      throw error
    }
  }

  async function updateQuantity(itemId, quantity) {
    try {
      if (quantity <= 0) {
        await removeItem(itemId)
      } else {
        await api.patch(`/cart/${itemId}/`, { quantity })
        await fetchCart()
      }
    } catch (error) {
      throw error
    }
  }

  async function removeItem(itemId) {
    try {
      await api.delete(`/cart/${itemId}/`)
      await fetchCart()
    } catch (error) {
      throw error
    }
  }

  async function clearCart() {
    try {
      await api.delete('/cart/clear/')
      items.value = []
    } catch (error) {
      throw error
    }
  }

  function reset() {
    items.value = []
  }

  return {
    items,
    loading,
    itemCount,
    total,
    fetchCart,
    addToCart,
    updateQuantity,
    removeItem,
    clearCart,
    reset
  }
})
