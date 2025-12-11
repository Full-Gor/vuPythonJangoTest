<template>
  <div>
    <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 1.5rem;">
      <h1 class="page-title" style="margin-bottom: 0;">Gestion des produits</h1>
      <button @click="openModal()" class="btn btn-primary">Ajouter un produit</button>
    </div>

    <div v-if="loading" class="loading">
      <div class="spinner"></div>
      <p>Chargement...</p>
    </div>

    <div v-else class="card table-container">
      <table class="table">
        <thead>
          <tr>
            <th>Image</th>
            <th>Nom</th>
            <th>Catégorie</th>
            <th>Prix</th>
            <th>Stock</th>
            <th>Actions</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="product in products" :key="product.id">
            <td>
              <img :src="product.image || 'https://via.placeholder.com/50'" :alt="product.name" style="width: 50px; height: 50px; object-fit: cover; border-radius: 4px;">
            </td>
            <td>{{ product.name }}</td>
            <td>{{ product.category_name }}</td>
            <td>{{ formatPrice(product.price) }}</td>
            <td>{{ product.stock }}</td>
            <td>
              <button @click="openModal(product)" class="btn btn-outline btn-sm" style="margin-right: 0.5rem;">Modifier</button>
              <button @click="deleteProduct(product.id)" class="btn btn-danger btn-sm">Supprimer</button>
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <!-- Modal -->
    <div v-if="showModal" class="modal-overlay" @click.self="showModal = false">
      <div class="modal">
        <div class="modal-header">
          <h3>{{ editingProduct ? 'Modifier le produit' : 'Nouveau produit' }}</h3>
          <button @click="showModal = false" style="background: none; font-size: 1.5rem;">&times;</button>
        </div>
        <div class="modal-body">
          <div class="form-group">
            <label class="form-label">Nom</label>
            <input v-model="form.name" type="text" class="form-input" required>
          </div>
          <div class="form-group">
            <label class="form-label">Description</label>
            <textarea v-model="form.description" class="form-input form-textarea"></textarea>
          </div>
          <div class="form-group">
            <label class="form-label">Catégorie</label>
            <select v-model="form.category" class="form-input">
              <option v-for="cat in categories" :key="cat.id" :value="cat.id">{{ cat.name }}</option>
            </select>
          </div>
          <div class="form-group">
            <label class="form-label">Prix</label>
            <input v-model="form.price" type="number" step="0.01" class="form-input" required>
          </div>
          <div class="form-group">
            <label class="form-label">Stock</label>
            <input v-model="form.stock" type="number" class="form-input" required>
          </div>
          <div class="form-group">
            <label class="form-label">URL de l'image</label>
            <input v-model="form.image" type="url" class="form-input">
          </div>
          <p v-if="error" class="message message-error">{{ error }}</p>
        </div>
        <div class="modal-footer">
          <button @click="showModal = false" class="btn btn-secondary">Annuler</button>
          <button @click="saveProduct" class="btn btn-primary" :disabled="saving">
            {{ saving ? 'Enregistrement...' : 'Enregistrer' }}
          </button>
        </div>
      </div>
    </div>
  </div>
</template>

<script setup>
import { ref, reactive, onMounted } from 'vue'
import api from '../../api'

const products = ref([])
const categories = ref([])
const loading = ref(true)
const showModal = ref(false)
const editingProduct = ref(null)
const saving = ref(false)
const error = ref('')

const form = reactive({
  name: '',
  description: '',
  category: null,
  price: 0,
  stock: 0,
  image: ''
})

onMounted(async () => {
  await loadData()
})

async function loadData() {
  try {
    const [prodResponse, catResponse] = await Promise.all([
      api.get('/products/'),
      api.get('/categories/')
    ])
    products.value = prodResponse.data
    categories.value = catResponse.data
  } catch (err) {
    console.error('Error loading data:', err)
  } finally {
    loading.value = false
  }
}

function openModal(product = null) {
  editingProduct.value = product
  if (product) {
    form.name = product.name
    form.description = product.description
    form.category = product.category
    form.price = product.price
    form.stock = product.stock
    form.image = product.image
  } else {
    form.name = ''
    form.description = ''
    form.category = categories.value[0]?.id || null
    form.price = 0
    form.stock = 0
    form.image = ''
  }
  error.value = ''
  showModal.value = true
}

async function saveProduct() {
  saving.value = true
  error.value = ''

  try {
    if (editingProduct.value) {
      await api.put(`/products/${editingProduct.value.id}/`, form)
    } else {
      await api.post('/products/', form)
    }
    showModal.value = false
    await loadData()
  } catch (err) {
    error.value = 'Erreur lors de l\'enregistrement'
  } finally {
    saving.value = false
  }
}

async function deleteProduct(id) {
  if (confirm('Êtes-vous sûr de vouloir supprimer ce produit?')) {
    try {
      await api.delete(`/products/${id}/`)
      await loadData()
    } catch (err) {
      console.error('Error deleting product:', err)
    }
  }
}

function formatPrice(price) {
  return new Intl.NumberFormat('fr-FR', { style: 'currency', currency: 'EUR' }).format(price)
}
</script>
