// Pickles, prices and rules. The website and the server both read this file, so change a price here once.
export const HEAT = ['', 'Mild', 'Medium', 'Hot']
export const SIZES = { 250: 1, 500: 1.6, 1000: 2.9 }
export const sizeName = (s) => (+s === 1000 ? '1 kg' : s + ' g')
export const CATS = { mango: 'Mango', lemon: 'Lemon', mixed: 'Mixed Veg', chilli: 'Chilli & Garlic', sweet: 'Sweet & Sour' }
export const TASTES = ['Tangy', 'Spicy', 'Salty', 'Sweet', 'Oily']
export const OILS = { mustard: 'Mustard oil', sesame: 'Sesame oil', none: 'Lemon juice, no oil' }
// tint is the card colour from the design; kind is what fills the 3D jar
export const PICKLES = [
  { id: 'aam', name: 'Aam ka Achaar', cat: 'mango', kind: 'mango', tint: '#E0A526', heat: 2, oil: 'mustard', price: 249, badge: 'Bestseller', days: 12, line: 'Raw mango, mustard oil, bold and tangy', about: 'Every summer, Nani would lay raw mangoes on the terrace in Mukerian and the whole lane knew achaar season had begun. We still follow her recipe: firm mangoes, hand-pounded spices and mustard oil, matured slowly in the sun.', main: 'Raw mango', made: 'Mangoes are washed, cut and sun-dried, tossed with roasted spices and oil, then rested in glass jars.', spices: ['saunf', 'methi', 'kalonji', 'rai'], taste: [90, 60, 50, 20, 55], with: ['Aloo paratha', 'Dal-chawal', 'Curd rice', 'Mathri'] },
  { id: 'nimbu', name: 'Nimbu ka Achaar', cat: 'lemon', kind: 'lemon', tint: '#D9B92E', heat: 1, oil: 'none', price: 199, days: 12, line: 'Sun-cured lemon, sweet-sour and zesty', about: 'Lemons, rock salt, ajwain and patience. The sun softens the peel until a spoon goes straight through it.', main: 'Lemon', made: 'Lemon wedges are salted, jarred and turned in the sun every day until they soften in their own juice.', spices: ['ajwain', 'kalimirch', 'hing'], taste: [95, 25, 60, 30, 5], with: ['Khichdi', 'Dal-chawal', 'Curd rice'] },
  { id: 'mirch', name: 'Hari Mirch Achaar', cat: 'chilli', kind: 'green', tint: '#6B7F3A', heat: 3, oil: 'mustard', price: 219, badge: 'New', days: 4, line: 'Fiery green chilli with mustard kick', about: 'Slit green chillies packed with coarse rai and soaked in lemon. It keeps its crunch, and it doesn’t hold back.', main: 'Green chilli and lemon juice', made: 'Chillies are wiped dry, slit, stuffed with coarse rai and rested in the sun for a few days.', spices: ['rai', 'saunf', 'hing'], taste: [55, 95, 50, 5, 35], with: ['Poori-aloo', 'Dal-chawal', 'Paratha'] },
  { id: 'mixed', name: 'Mixed Veg Achaar', cat: 'mixed', kind: 'mixed', tint: '#C0292B', heat: 2, oil: 'mustard', price: 229, badge: 'Bestseller', days: 6, line: 'Carrot, cauliflower and turnip crunch', about: 'The winter jar: gajar, gobhi and shalgam, dried on white cotton before they meet a warm Punjabi masala.', main: 'Carrot, cauliflower and turnip', made: 'Vegetables are blanched, dried on cotton for a day, then tossed with jaggery, rai and mustard oil.', spices: ['rai', 'jeera'], taste: [60, 50, 50, 40, 45], with: ['Makki ki roti', 'Saag', 'Paratha'] },
  { id: 'lehsun', name: 'Lehsun ka Achaar', cat: 'chilli', kind: 'garlic', tint: '#B5651D', heat: 2, oil: 'sesame', price: 259, days: 10, line: 'Slow-cooked garlic, rich and earthy', about: 'Peeled by hand, one clove at a time. They cook slowly until the bite goes and the flavour stays.', main: 'Garlic and lemon juice', made: 'Whole cloves are cooked slowly in sesame oil with lemon and masala, then rested until soft.', spices: ['rai', 'methi', 'jeera'], taste: [40, 65, 50, 10, 60], with: ['Dal-chawal', 'Khichdi', 'Bajra roti'] },
  { id: 'meetha', name: 'Meetha Aam Achaar', cat: 'sweet', kind: 'grated', tint: '#D98324', heat: 1, oil: 'none', price: 269, days: 12, line: 'Jaggery-sweet mango, gentle spice', about: 'Grated mango and jaggery sit under muslin until the sun turns them into a thick, glossy syrup. Children ask for this one.', main: 'Grated raw mango and jaggery', made: 'Mango is grated, mixed with jaggery and left in the sun under muslin until it thickens.', spices: ['jeera', 'kalimirch'], taste: [55, 15, 30, 90, 5], with: ['Thepla', 'Mathri', 'Paratha'] },
  { id: 'bharwa', name: 'Bharwa Lal Mirch', cat: 'chilli', kind: 'red', tint: '#A61E1E', heat: 3, oil: 'mustard', price: 289, badge: 'Spicy', days: 7, line: 'Stuffed red chilli, smoky and hot', about: 'Fat red chillies, emptied, stuffed by hand with roasted masala and laid out in a row to dry. One is enough for two parathas.', main: 'Whole red chilli', made: 'Each chilli is cleaned, stuffed with roasted spices, sun-dried and covered in mustard oil.', spices: ['saunf', 'kalonji', 'methi', 'rai'], taste: [45, 90, 55, 10, 60], with: ['Paratha', 'Dal-chawal', 'Curd'] },
  { id: 'amla', name: 'Amla ka Achaar', cat: 'sweet', kind: 'amla', tint: '#8A9A3B', heat: 1, oil: 'sesame', price: 209, days: 5, line: 'Tangy gooseberry, light on oil', about: 'Winter amla, steamed until the segments open and dressed lightly so the fruit stays sour.', main: 'Amla', made: 'Amla is steamed, dried for a day, then mixed with a light masala and a little sesame oil.', spices: ['saunf', 'rai', 'methi'], taste: [95, 20, 40, 15, 25], with: ['Moong dal', 'Khichdi', 'Roti'] },
]
export const COMBOS = [
  { id: 'trio', name: 'Punjabi Trio', line: 'Mango, Mixed Veg and Green Chilli, three 250 g jars', items: [['aam', 250], ['mixed', 250], ['mirch', 250]], price: 599, tint: '#6B7F3A' },
  { id: 'duo', name: 'Sweet & Spicy Duo', line: 'Meetha Aam with Bharwa Lal Mirch, two 500 g jars', items: [['meetha', 500], ['bharwa', 500]], price: 749, tint: '#C0292B' },
]
// Make your own jar: name, price for 250 g, how tangy, how spicy, how sweet
export const MAINS = { mango: ['Raw mango', 249, 75, 10, 10], lemon: ['Lemon', 219, 85, 5, 10], green: ['Green chilli', 229, 40, 45, 0], red: ['Red chilli', 279, 35, 45, 5], garlic: ['Garlic', 259, 30, 25, 10], amla: ['Amla', 219, 85, 5, 5] }
export const MASALA = { saunf: 'Saunf', kalonji: 'Kalonji', methi: 'Methi', rai: 'Rai', ajwain: 'Ajwain', jeera: 'Jeera', kalimirch: 'Kali mirch', hing: 'Hing' }
export const DAYS = 12
export const STATUS = { placed: 'Ordered', packed: 'Packed', shipped: 'Shipped', out: 'Out for delivery', delivered: 'Delivered', cancelled: 'Cancelled' }
export const COUPON = 'SWAAD10', FREE = 499
export const SHIPPING = { standard: ['Standard', '3 to 5 days', 40], express: ['Express', '1 to 2 days', 90] }
export const rupees = (n) => '₹' + Math.round(n).toLocaleString('en-IN')
export const find = (id) => PICKLES.find((p) => p.id === id), combo = (id) => COMBOS.find((c) => c.id === id)

const pick = (list, from, max) => [...new Set(Array.isArray(list) ? list : [])].filter((k) => typeof k === 'string' && Object.hasOwn(from, k)).slice(0, max)
export function cleanMix(m) {
  const mains = pick(m?.mains, MAINS, 2); if (!mains.length) return null
  const whole = (v, a, b) => Math.min(b, Math.max(a, Math.round(+v) || a))
  return { mains, masala: pick(m.masala, MASALA, 4), oil: typeof m.oil === 'string' && Object.hasOwn(OILS, m.oil) ? m.oil : 'mustard', heat: whole(m.heat, 1, 3), days: whole(m.days, 0, DAYS), name: typeof m.name === 'string' ? m.name.trim().slice(0, 16) : '' }
}
export const mixTaste = (m) => { const avg = (i) => m.mains.reduce((a, k) => a + MAINS[k][i], 0) / m.mains.length, lim = (n) => Math.max(5, Math.min(100, Math.round(n))); return [lim(avg(2) + (m.oil === 'none' ? 10 : 0) + m.days), lim(avg(3) + m.heat * 18 - m.days), lim(38 + m.days * 2), lim(avg(4) + m.days), { mustard: 60, sesame: 45, none: 5 }[m.oil]] }
export const mixName = (m) => (m.name ? `${m.name}’s Achaar` : 'Your Own Achaar')
export const mixText = (m) => [m.mains.map((k) => MAINS[k][0]).join(' and '), m.masala.map((k) => MASALA[k]).join(', '), OILS[m.oil], HEAT[m.heat], `${m.days} day${m.days === 1 ? '' : 's'} of sun`].filter(Boolean).join(' · ')

// A line in the cart is { id, size, qty }, { mix, size, qty } or { combo, qty }
export function cleanLines(list) {
  const out = []
  for (const l of Array.isArray(list) ? list.slice(0, 20) : []) {
    const size = +l?.size, qty = Math.min(10, Math.max(1, Math.round(+l?.qty) || 1)), mix = l?.mix && cleanMix(l.mix)
    if (combo(l?.combo)) out.push({ combo: l.combo, qty }); else if (find(l?.id) && SIZES[size]) out.push({ id: l.id, size, qty }); else if (mix && [250, 500].includes(size)) out.push({ mix, size, qty })
  }
  return out
}
export const priceOf = (base, size) => Math.round((base * SIZES[size]) / 10) * 10 - 1
export const unit = (l) => (l.combo ? combo(l.combo).price : l.mix ? priceOf(l.mix.mains.reduce((a, k) => a + MAINS[k][1], 0) / l.mix.mains.length + l.mix.masala.length * 5, l.size) : priceOf(find(l.id).price, l.size))
export const apart = (c) => c.items.reduce((a, [id, s]) => a + priceOf(find(id).price, s), 0)
export const lineName = (l) => (l.combo ? combo(l.combo).name : l.mix ? mixName(l.mix) : find(l.id).name)
export const lineText = (l) => (l.combo ? combo(l.combo).line : l.mix ? `${sizeName(l.size)} · ${mixText(l.mix)}` : `${sizeName(l.size)} jar`)
export function totals(lines, code = '', ship = 'standard') {
  const jars = lines.reduce((a, l) => a + l.qty, 0), sub = lines.reduce((a, l) => a + unit(l) * l.qty, 0), ok = code === COUPON && jars > 0, off = ok ? Math.round(sub * 0.1) : 0
  const delivery = !jars ? 0 : ship === 'express' ? SHIPPING.express[2] : sub >= FREE ? 0 : SHIPPING.standard[2]
  return { jars, sub, off, delivery, total: sub - off + delivery, code: ok ? code : '' }
}
