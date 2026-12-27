const API_BASE = import.meta.env.VITE_API_URL || 'http://localhost:8000/api'

export async function apiGet(path, params = {}) {
  const url = new URL(`${API_BASE}${path}`)
  Object.entries(params).forEach(([key, value]) => {
    if (value !== undefined && value !== null && value !== '') {
      url.searchParams.set(key, value)
    }
  })

  const response = await fetch(url)
  if (!response.ok) {
    throw new Error(`Error ${response.status} al cargar datos`)
  }
  const data = await response.json()
  if (Array.isArray(data)) return data
  if (data && Array.isArray(data.results)) return data.results
  return data
}
