export function parseISODate(value) {
  if (!value) return null
  const [year, month, day] = String(value).split('-').map(Number)
  if (!year || !month || !day) return null
  return new Date(year, month - 1, day)
}

export function formatExpirationDate(value) {
  const date = parseISODate(value)
  if (!date) return ''
  const pad = (number) => String(number).padStart(2, '0')
  return `${pad(date.getDate())}/${pad(date.getMonth() + 1)}/${date.getFullYear()}`
}

export function daysUntil(value) {
  const date = parseISODate(value)
  if (!date) return null
  const today = new Date()
  today.setHours(0, 0, 0, 0)
  return Math.round((date - today) / 86400000)
}

export function getExpirationSeverity(value) {
  const days = daysUntil(value)
  if (days === null) return 'normal'
  if (days < 0) return 'expired'
  if (days < 7) return 'soon'
  return 'normal'
}

export function formatPrice(value) {
  return `S/ ${Number(value ?? 0).toFixed(2)}`
}
