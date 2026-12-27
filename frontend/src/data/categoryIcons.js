import {
  Apple,
  Beer,
  Carrot,
  Cherry,
  Cookie,
  CupSoda,
  Milk,
  Package,
  Salad,
  Wheat,
} from 'lucide-vue-next'

export const ICON_COMPONENTS = {
  Apple,
  Beer,
  Carrot,
  Cherry,
  Cookie,
  CupSoda,
  Milk,
  Package,
  Salad,
  Wheat,
}

export const CATEGORY_ICON_MAP = {
  bebidas: { icono: 'CupSoda', color: '#e3f2fd' },
  verduras: { icono: 'Carrot', color: '#e8f5e9' },
  frutas: { icono: 'Apple', color: '#fdecea' },
  'fideos-arroz': { icono: 'Wheat', color: '#fff4df' },
  'galletas-snacks': { icono: 'Cookie', color: '#fbeede' },
  lacteos: { icono: 'Milk', color: '#eef2ff' },
}

const KEYWORD_RULES = [
  { keywords: ['bebida', 'gaseosa', 'jugo', 'agua', 'cerveza'], icono: 'CupSoda', color: '#e3f2fd' },
  { keywords: ['verdura', 'legumbre', 'hortaliza'], icono: 'Carrot', color: '#e8f5e9' },
  { keywords: ['fruta'], icono: 'Apple', color: '#fdecea' },
  { keywords: ['fideo', 'arroz', 'pasta', 'grano', 'avena'], icono: 'Wheat', color: '#fff4df' },
  { keywords: ['galleta', 'snack', 'dulce', 'chocolate'], icono: 'Cookie', color: '#fbeede' },
  { keywords: ['lacteo', 'leche', 'queso', 'yogur'], icono: 'Milk', color: '#eef2ff' },
]

export const FALLBACK_PRESENTATION = { icono: 'Package', color: '#f1f3f5' }

export function getIconComponent(name) {
  return ICON_COMPONENTS[name] || ICON_COMPONENTS.Package
}

export function getCategoryPresentation(slug, nombre = '') {
  if (slug && CATEGORY_ICON_MAP[slug]) {
    return CATEGORY_ICON_MAP[slug]
  }
  const text = `${slug || ''} ${nombre || ''}`.toLowerCase()
  for (const rule of KEYWORD_RULES) {
    if (rule.keywords.some((keyword) => text.includes(keyword))) {
      return { icono: rule.icono, color: rule.color }
    }
  }
  return FALLBACK_PRESENTATION
}

export function getProductPresentation(product, category) {
  const base = category
    ? getCategoryPresentation(category.slug, category.nombre)
    : FALLBACK_PRESENTATION
  if (product.icono && ICON_COMPONENTS[product.icono]) {
    return { icono: product.icono, color: base.color }
  }
  return base
}
