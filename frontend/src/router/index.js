import { createRouter, createWebHistory } from 'vue-router'
import HomeView from '../views/HomeView.vue'
import SearchView from '../views/SearchView.vue'
import SearchResultsView from '../views/SearchResultsView.vue'
import CategoriesView from '../views/CategoriesView.vue'
import CategoryDetailView from '../views/CategoryDetailView.vue'

const routes = [
  { path: '/', name: 'home', component: HomeView },
  { path: '/buscar', name: 'search', component: SearchView },
  { path: '/buscar/resultados', name: 'search-results', component: SearchResultsView },
  { path: '/categorias', name: 'categories', component: CategoriesView },
  {
    path: '/categorias/:nombre',
    name: 'category-detail',
    component: CategoryDetailView,
    props: true,
  },
  { path: '/:pathMatch(.*)*', redirect: '/' },
]

const router = createRouter({
  history: createWebHistory(),
  routes,
  scrollBehavior() {
    return { top: 0 }
  },
})

export default router
