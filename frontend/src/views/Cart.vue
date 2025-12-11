<template>
  <div class="page">
    <div class="container">
      <h1 class="page-title">Mon panier</h1>

      <div v-if="cartStore.loading" class="loading">
        <div class="spinner"></div>
        <p>Chargement...</p>
      </div>

      <div v-else-if="cartStore.items.length === 0" class="empty-state">
        <svg xmlns="http://www.w3.org/2000/svg" width="80" height="80" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
          <circle cx="9" cy="21" r="1"></circle>
          <circle cx="20" cy="21" r="1"></circle>
          <path d="M1 1h4l2.68 13.39a2 2 0 0 0 2 1.61h9.72a2 2 0 0 0 2-1.61L23 6H6"></path>
        </svg>
        <p>Votre panier est vide</p>
        <router-link to="/products" class="btn btn-primary">Découvrir nos produits</router-link>
      </div>

      <div v-else style="display: grid; grid-template-columns: 1fr 350px; gap: 2rem;">
        <div class="card">
          <div v-for="item in cartStore.items" :key="item.id" class="cart-item">
            <img :src="item.product.image || 'https://via.placeholder.com/100'" :alt="item.product.name" class="cart-item-image">
            <div class="cart-item-info">
              <router-link :to="`/products/${item.product.id}`">
                <h3 class="cart-item-name">{{ item.product.name }}</h3>
              </router-link>
              <p class="cart-item-price">{{ formatPrice(item.product.price) }}</p>
              <div class="quantity-control">
                <button class="quantity-btn" @click="updateQuantity(item.id, item.quantity - 1)">-</button>
                <span>{{ item.quantity }}</span>
                <button class="quantity-btn" @click="updateQuantity(item.id, item.quantity + 1)">+</button>
              </div>
            </div>
            <div>
              <p style="font-weight: 600; margin-bottom: 0.5rem;">{{ formatPrice(item.total_price) }}</p>
              <button @click="removeItem(item.id)" class="btn btn-danger btn-sm">Supprimer</button>
            </div>
          </div>
        </div>

        <div>
          <div class="card cart-summary">
            <h3 style="margin-bottom: 1rem;">Récapitulatif</h3>
            <div style="display: flex; justify-content: space-between; margin-bottom: 0.5rem;">
              <span>Articles ({{ cartStore.itemCount }})</span>
              <span>{{ formatPrice(cartStore.total) }}</span>
            </div>
            <div style="display: flex; justify-content: space-between; margin-bottom: 1rem; color: var(--secondary);">
              <span>Livraison</span>
              <span>Gratuite</span>
            </div>
            <hr style="border: none; border-top: 1px solid var(--border); margin-bottom: 1rem;">
            <div class="cart-total">
              <span>Total</span>
              <span>{{ formatPrice(cartStore.total) }}</span>
            </div>
            <button @click="showCheckout = true" class="btn btn-primary btn-block">
              Passer commande
            </button>
            <button @click="clearCart" class="btn btn-secondary btn-block" style="margin-top: 0.5rem;">
              Vider le panier
            </button>
          </div>
        </div>
      </div>

      <!-- Checkout Modal -->
      <div v-if="showCheckout" class="modal-overlay" @click.self="showCheckout = false">
        <div class="modal">
          <div class="modal-header">
            <h3>Finaliser la commande</h3>
            <button @click="showCheckout = false" style="background: none; font-size: 1.5rem;">&times;</button>
          </div>
          <div class="modal-body">
            <div class="form-group">
              <label class="form-label">Adresse de livraison</label>
              <textarea v-model="address" class="form-input form-textarea" placeholder="Entrez votre adresse complète"></textarea>
            </div>
            <p v-if="error" class="message message-error">{{ error }}</p>
          </div>
          <div class="modal-footer">
            <button @click="showCheckout = false" class="btn btn-secondary">Annuler</button>
            <button @click="placeOrder" class="btn btn-primary" :disabled="submitting">
              {{ submitting ? 'Traitement...' : 'Confirmer la commande' }}
            </button>
          </div>
        </div>
      </div>

      <!-- Success Modal -->
      <div v-if="orderSuccess" class="modal-overlay">
        <div class="modal">
          <div class="modal-body" style="text-align: center; padding: 2rem;">
            <svg xmlns="http://www.w3.org/2000/svg" width="64" height="64" viewBox="0 0 24 24" fill="none" stroke="var(--success)" stroke-width="2">
              <path d="M22 11.08V12a10 10 0 1 1-5.93-9.14"></path>
              <polyline points="22 4 12 14.01 9 11.01"></polyline>
            </svg>
            <h3 style="margin: 1rem 0;">Commande confirmée!</h3>
            <p style="color: var(--secondary); margin-bottom: 1.5rem;">Votre commande a été enregistrée avec succès.</p>
            <router-link to="/orders" class="btn btn-primary">Voir mes commandes</router-link>
          </div>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, onMounted } from 'vue'
import api from '../api'
import { useCartStore } from '../stores/cart'

const cartStore = useCartStore()

const showCheckout = ref(false)
const address = ref('')
const error = ref('')
const submitting = ref(false)
const orderSuccess = ref(false)

onMounted(() => {
  cartStore.fetchCart()
})

function formatPrice(price) {
  return new Intl.NumberFormat('fr-FR', { style: 'currency', currency: 'EUR' }).format(price)
}

async function updateQuantity(itemId, quantity) {
  try {
    await cartStore.updateQuantity(itemId, quantity)
  } catch (err) {
    console.error('Error updating quantity:', err)
  }
}

async function removeItem(itemId) {
  try {
    await cartStore.removeItem(itemId)
  } catch (err) {
    console.error('Error removing item:', err)
  }
}

async function clearCart() {
  if (confirm('Êtes-vous sûr de vouloir vider le panier?')) {
    await cartStore.clearCart()
  }
}

async function placeOrder() {
  if (!address.value.trim()) {
    error.value = 'Veuillez entrer une adresse de livraison'
    return
  }

  submitting.value = true
  error.value = ''

  try {
    await api.post('/orders/', { address: address.value })
    await cartStore.fetchCart()
    showCheckout.value = false
    orderSuccess.value = true
  } catch (err) {
    error.value = err.response?.data?.error || 'Erreur lors de la commande'
  } finally {
    submitting.value = false
  }
}
</script>
