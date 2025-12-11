<template>
  <div>
    <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 1.5rem;">
      <h1 class="page-title" style="margin-bottom: 0;">Gestion des catégories</h1>
      <button @click="openModal()" class="btn btn-primary">Ajouter une catégorie</button>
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
            <th>Description</th>
            <th>Produits</th>
            <th>Actions</th>
          </tr>
        </thead>
        <tbody>
          <tr v-for="category in categories" :key="category.id">
            <td>
              <img :src="category.image || 'https://via.placeholder.com/50'" :alt="category.name" style="width: 50px; height: 50px; object-fit: cover; border-radius: 4px;">
            </td>
            <td>{{ category.name }}</td>
            <td>{{ category.description?.substring(0, 50) }}{{ category.description?.length > 50 ? '...' : '' }}</td>
            <td>{{ category.product_count }}</td>
            <td>
              <button @click="openModal(category)" class="btn btn-outline btn-sm" style="margin-right: 0.5rem;">Modifier</button>
              <button @click="deleteCategory(category.id)" class="btn btn-danger btn-sm">Supprimer</button>
            </td>
          </tr>
        </tbody>
      </table>
    </div>

    <!-- Modal -->
    <div v-if="showModal" class="modal-overlay" @click.self="showModal = false">
      <div class="modal">
        <div class="modal-header">
          <h3>{{ editingCategory ? 'Modifier la catégorie' : 'Nouvelle catégorie' }}</h3>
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
            <label class="form-label">URL de l'image</label>
            <input v-model="form.image" type="url" class="form-input">
          </div>
          <p v-if="error" class="message message-error">{{ error }}</p>
        </div>
        <div class="modal-footer">
          <button @click="showModal = false" class="btn btn-secondary">Annuler</button>
          <button @click="saveCategory" class="btn btn-primary" :disabled="saving">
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

const categories = ref([])
const loading = ref(true)
const showModal = ref(false)
const editingCategory = ref(null)
const saving = ref(false)
const error = ref('')

const form = reactive({
  name: '',
  description: '',
  image: ''
})

onMounted(async () => {
  await loadData()
})

async function loadData() {
  try {
    const response = await api.get('/categories/')
    categories.value = response.data
  } catch (err) {
    console.error('Error loading categories:', err)
  } finally {
    loading.value = false
  }
}

function openModal(category = null) {
  editingCategory.value = category
  if (category) {
    form.name = category.name
    form.description = category.description
    form.image = category.image
  } else {
    form.name = ''
    form.description = ''
    form.image = ''
  }
  error.value = ''
  showModal.value = true
}

async function saveCategory() {
  saving.value = true
  error.value = ''

  try {
    if (editingCategory.value) {
      await api.put(`/categories/${editingCategory.value.id}/`, form)
    } else {
      await api.post('/categories/', form)
    }
    showModal.value = false
    await loadData()
  } catch (err) {
    error.value = 'Erreur lors de l\'enregistrement'
  } finally {
    saving.value = false
  }
}

async function deleteCategory(id) {
  if (confirm('Êtes-vous sûr de vouloir supprimer cette catégorie? Les produits associés seront également supprimés.')) {
    try {
      await api.delete(`/categories/${id}/`)
      await loadData()
    } catch (err) {
      console.error('Error deleting category:', err)
    }
  }
}
</script>
