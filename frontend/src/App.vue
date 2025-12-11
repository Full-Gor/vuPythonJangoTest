<template>
  <div id="app">
    <header class="header">
      <div class="container header-content">
        <router-link to="/" class="logo">E-Shop</router-link>

        <nav class="nav">
          <router-link to="/">Accueil</router-link>
          <router-link to="/products">Produits</router-link>
          <router-link to="/about">À propos</router-link>
          <router-link to="/contact">Contact</router-link>
        </nav>

        <div class="nav-icons">
          <router-link to="/favorites" class="icon-btn" v-if="authStore.isAuthenticated">
            <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <path d="M20.84 4.61a5.5 5.5 0 0 0-7.78 0L12 5.67l-1.06-1.06a5.5 5.5 0 0 0-7.78 7.78l1.06 1.06L12 21.23l7.78-7.78 1.06-1.06a5.5 5.5 0 0 0 0-7.78z"></path>
            </svg>
            <span class="badge" v-if="favoritesStore.count > 0">{{ favoritesStore.count }}</span>
          </router-link>

          <router-link to="/cart" class="icon-btn" v-if="authStore.isAuthenticated">
            <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
              <circle cx="9" cy="21" r="1"></circle>
              <circle cx="20" cy="21" r="1"></circle>
              <path d="M1 1h4l2.68 13.39a2 2 0 0 0 2 1.61h9.72a2 2 0 0 0 2-1.61L23 6H6"></path>
            </svg>
            <span class="badge" v-if="cartStore.itemCount > 0">{{ cartStore.itemCount }}</span>
          </router-link>

          <template v-if="authStore.isAuthenticated">
            <router-link to="/orders" class="icon-btn" title="Mes commandes">
              <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <path d="M14 2H6a2 2 0 0 0-2 2v16a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2V8z"></path>
                <polyline points="14 2 14 8 20 8"></polyline>
                <line x1="16" y1="13" x2="8" y2="13"></line>
                <line x1="16" y1="17" x2="8" y2="17"></line>
                <polyline points="10 9 9 9 8 9"></polyline>
              </svg>
            </router-link>
            <router-link to="/admin" class="icon-btn" v-if="authStore.isAdmin" title="Administration">
              <svg xmlns="http://www.w3.org/2000/svg" width="24" height="24" viewBox="0 0 24 24" fill="none" stroke="currentColor" stroke-width="2">
                <circle cx="12" cy="12" r="3"></circle>
                <path d="M19.4 15a1.65 1.65 0 0 0 .33 1.82l.06.06a2 2 0 0 1 0 2.83 2 2 0 0 1-2.83 0l-.06-.06a1.65 1.65 0 0 0-1.82-.33 1.65 1.65 0 0 0-1 1.51V21a2 2 0 0 1-2 2 2 2 0 0 1-2-2v-.09A1.65 1.65 0 0 0 9 19.4a1.65 1.65 0 0 0-1.82.33l-.06.06a2 2 0 0 1-2.83 0 2 2 0 0 1 0-2.83l.06-.06a1.65 1.65 0 0 0 .33-1.82 1.65 1.65 0 0 0-1.51-1H3a2 2 0 0 1-2-2 2 2 0 0 1 2-2h.09A1.65 1.65 0 0 0 4.6 9a1.65 1.65 0 0 0-.33-1.82l-.06-.06a2 2 0 0 1 0-2.83 2 2 0 0 1 2.83 0l.06.06a1.65 1.65 0 0 0 1.82.33H9a1.65 1.65 0 0 0 1-1.51V3a2 2 0 0 1 2-2 2 2 0 0 1 2 2v.09a1.65 1.65 0 0 0 1 1.51 1.65 1.65 0 0 0 1.82-.33l.06-.06a2 2 0 0 1 2.83 0 2 2 0 0 1 0 2.83l-.06.06a1.65 1.65 0 0 0-.33 1.82V9a1.65 1.65 0 0 0 1.51 1H21a2 2 0 0 1 2 2 2 2 0 0 1-2 2h-.09a1.65 1.65 0 0 0-1.51 1z"></path>
              </svg>
            </router-link>
            <button @click="handleLogout" class="btn btn-outline btn-sm">
              Déconnexion
            </button>
            <span class="user-name">{{ authStore.user?.username }}</span>
          </template>
          <template v-else>
            <router-link to="/login" class="btn btn-outline btn-sm">Connexion</router-link>
            <router-link to="/register" class="btn btn-primary btn-sm">Inscription</router-link>
          </template>
        </div>
      </div>
    </header>

    <main>
      <router-view />
    </main>

    <footer class="footer">
      <div class="container">
        <div class="footer-content">
          <div class="footer-section">
            <h3>E-Shop</h3>
            <p>Votre boutique en ligne de confiance depuis 2024.</p>
          </div>
          <div class="footer-section">
            <h3>Liens utiles</h3>
            <router-link to="/products">Tous les produits</router-link>
            <router-link to="/about">À propos</router-link>
            <router-link to="/contact">Contact</router-link>
          </div>
          <div class="footer-section">
            <h3>Mon compte</h3>
            <router-link to="/cart">Mon panier</router-link>
            <router-link to="/favorites">Mes favoris</router-link>
            <router-link to="/orders">Mes commandes</router-link>
          </div>
        </div>
        <div class="footer-bottom">
          <p>&copy; 2024 E-Shop. Tous droits réservés.</p>
        </div>
      </div>
    </footer>
  </div>
</template>

<script setup>
import { onMounted } from 'vue'
import { useRouter } from 'vue-router'
import { useAuthStore } from './stores/auth'
import { useCartStore } from './stores/cart'
import { useFavoritesStore } from './stores/favorites'

const router = useRouter()
const authStore = useAuthStore()
const cartStore = useCartStore()
const favoritesStore = useFavoritesStore()

onMounted(async () => {
  await authStore.checkAuth()
  if (authStore.isAuthenticated) {
    cartStore.fetchCart()
    favoritesStore.fetchFavorites()
  }
})

async function handleLogout() {
  await authStore.logout()
  cartStore.reset()
  favoritesStore.reset()
  router.push('/')
}
</script>

<style scoped>
.user-name {
  font-weight: 500;
  color: var(--secondary);
}
</style>
