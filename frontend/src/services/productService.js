import { apiGet } from './api'

function slugify(value) {
  return String(value || '')
    .normalize('NFKD')
    .replace(/[\u0300-\u036f]/g, '')
    .toLowerCase()
    .replace(/[^a-z0-9]+/g, '-')
    .replace(/(^-|-$)/g, '')
}

function normalizeProduct(product) {
  const categoryName = product.category_name || ''
  return {
    id: product.id,
    nombre: product.name,
    categoria: product.category_slug || slugify(categoryName),
    categoriaNombre: categoryName,
    marca: '',
    precio: Number(product.sale_price),
    fechaVencimiento: product.expiration_date || '',
    status: product.status,
  }
}

function normalizeCategory(category) {
  return {
    id: category.id,
    slug: category.slug || slugify(category.name),
    nombre: category.name,
    productCount: category.product_count ?? 0,
  }
}

let categoriesCache = null

export async function getCategories() {
  const data = await apiGet('/categories')
  const categories = data.map(normalizeCategory)
  categoriesCache = categories
  return categories
}

export async function getCategoryBySlug(slug) {
  const categories = categoriesCache || (await getCategories())
  return categories.find((category) => category.slug === slug) || null
}

export async function getProducts() {
  const data = await apiGet('/products')
  return data.map(normalizeProduct)
}

export async function getProductsByCategory(slug) {
  const category = await getCategoryBySlug(slug)
  if (!category) return []
  const data = await apiGet('/products', { category: category.id })
  return data.map(normalizeProduct)
}

export async function searchProducts(query, list = null) {
  const term = String(query || '').trim()
  if (list) {
    if (!term) return list
    const normalized = term.toLowerCase()
    return list.filter((product) =>
      [product.nombre, product.marca, product.categoriaNombre]
        .filter(Boolean)
        .some((field) => field.toLowerCase().includes(normalized)),
    )
  }
  if (!term) return []
  const data = await apiGet('/products', { search: term })
  return data.map(normalizeProduct)
}

function daysUntil(value) {
  if (!value) return null
  const [year, month, day] = String(value).split('-').map(Number)
  if (!year || !month || !day) return null
  const date = new Date(year, month - 1, day)
  const today = new Date()
  today.setHours(0, 0, 0, 0)
  return Math.round((date - today) / 86400000)
}

export async function getExpiringSoon(limit = 12, windowDays = 30) {
  const products = await getProducts()
  return products
    .filter((product) => {
      const days = daysUntil(product.fechaVencimiento)
      return days !== null && days <= windowDays
    })
    .sort((a, b) => {
      const diff = daysUntil(a.fechaVencimiento) - daysUntil(b.fechaVencimiento)
      return diff || a.nombre.localeCompare(b.nombre)
    })
    .slice(0, limit)
}
