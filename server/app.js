import { createHash, randomBytes, randomInt, scrypt as slow, timingSafeEqual } from 'node:crypto'
import { promisify } from 'node:util'
import { sql } from './db.js'
import { cleanLines, combo, COUPON, find, lineName, STATUS, totals } from '../shared.js'
const fail = (status, message) => { throw Object.assign(new Error(message), { status }) }, sha = (t) => createHash('sha256').update(t).digest('hex')
const text = (v, max) => (typeof v === 'string' ? v.trim().slice(0, max) : ''), who = (req) => req.headers['x-real-ip'] || req.socket?.remoteAddress || 'unknown'
const contact = (v) => { const t = text(v, 120); return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(t) || /^\+?\d{10,13}$/.test(t.replace(/[\s()-]/g, '')) ? t : fail(400, 'Enter an email address or a phone number with at least 10 digits.') }
async function limit(name, key, max) { const k = sha(name + ':' + key); await sql(`delete from jar_attempts where at < now() - interval '15 minutes'`); await sql('insert into jar_attempts (key) values ($1)', [k]); const [{ n }] = await sql('select count(*)::int as n from jar_attempts where key = $1', [k]); if (n > max) fail(429, 'Too many tries. Please wait 15 minutes.') }
const secret = () => { const p = process.env.ADMIN_PASSWORD || ''; return p.length >= 12 ? p : fail(503, 'The kitchen page is off. Add an ADMIN_PASSWORD of at least 12 characters in the server settings.') }
const token = (req) => /(?:^|;\s*)jar_admin=([a-f0-9]{64})/.exec(req.headers.cookie || '')?.[1]
async function admin(req) { const t = token(req), [a] = t ? await sql('select 1 from jar_admins where token = $1 and pass = $2 and expires > now()', [sha(t), sha(secret())]) : []; if (!a) fail(401, 'Please sign in first.') }
const cookie = (res, v, age) => res.setHeader('Set-Cookie', `jar_admin=${v}; Path=/; HttpOnly; SameSite=Strict; Max-Age=${age}${process.env.VERCEL ? '; Secure' : ''}`)
const scrypt = promisify(slow), hash = async (p, salt = randomBytes(16).toString('hex')) => `${salt}:${(await scrypt(p, salt, 32)).toString('hex')}`
const email = (v) => { const t = text(v, 120).toLowerCase(); return /^[^\s@]+@[^\s@]+\.[^\s@]+$/.test(t) ? t : fail(400, 'Enter a valid email address.') }
const session = (req) => /(?:^|;\s*)jar_user=([a-f0-9]{64})/.exec(req.headers.cookie || '')?.[1]
async function user(req) { const t = session(req), [u] = t ? await sql('select u.id, u.name, u.email from jar_sessions s join jar_users u on u.id = s.user_id where s.token = $1 and s.expires > now()', [sha(t)]) : []; return u }
const stay = (res, v, age) => res.setHeader('Set-Cookie', `jar_user=${v}; Path=/; HttpOnly; SameSite=Lax; Max-Age=${age}${process.env.VERCEL ? '; Secure' : ''}`)
async function begin(res, u) { const t = randomBytes(32).toString('hex'); await sql('delete from jar_sessions where expires < now()'); await sql(`insert into jar_sessions values ($1, $2, now() + interval '30 days')`, [sha(t), u.id]); stay(res, t, 2592000); return { user: { name: u.name, email: u.email } } }
const uuid = (v) => (/^[0-9a-f-]{36}$/.test(v) ? v : fail(400, 'Not found.')), phone = (v) => { const d = text(v, 30).replace(/\D/g, '').slice(-10); return /^[6-9]\d{9}$/.test(d) ? d : fail(400, 'Enter a 10-digit mobile number.') }
const soldOut = async () => (await sql('select id from jar_soldout')).map((r) => r.id), code = () => 'TJ' + Array.from({ length: 6 }, () => 'ABCDEFGHJKMNPQRSTUVWXYZ23456789'[randomInt(31)]).join('')
const routes = {
  'GET health': async () => { await sql('select 1'); return { ok: true } },
  'GET stock': async () => ({ off: await soldOut() }),
  'POST order': async (req, res, b) => {
    await limit('order', who(req), 20)
    const lines = cleanLines(b.lines); if (!lines.length) fail(400, 'Your cart is empty.')
    const off = await soldOut(), has = (l) => (l.combo ? combo(l.combo).items.map(([i]) => i) : [l.id]), gone = lines.find((l) => has(l).some((i) => off.includes(i))); if (gone) fail(409, `${lineName(gone)} has just sold out. Please remove it from your cart.`)
    const name = text(b.name, 60) || fail(400, 'Enter your full name.'), tel = phone(b.phone), address = text(b.address, 200), city = text(b.city, 60) || fail(400, 'Enter your city.'), state = text(b.state, 40) || fail(400, 'Enter your state.'), pin = text(b.pin, 6)
    if (address.length < 5) fail(400, 'Enter your house number, street and area.'); if (!/^[1-9]\d{5}$/.test(pin)) fail(400, 'Enter a 6-digit pincode.')
    const ship = b.ship === 'express' ? 'express' : 'standard', t = totals(lines, text(b.coupon, 12).toUpperCase(), ship), id = code(), u = await user(req)
    if (t.code && (await sql(`select 1 from jar_orders where phone = $1 and status <> 'cancelled' limit 1`, [tel])).length) fail(409, `${COUPON} is for your first order only. Remove it to continue.`)
    await sql('insert into jar_orders (code, name, phone, address, city, pin, state, ship, user_id, lines, coupon, total) values ($1,$2,$3,$4,$5,$6,$7,$8,$9,$10::text::jsonb,$11,$12)', [id, name, tel, address, city, pin, state, ship, u?.id || null, JSON.stringify(lines), t.code, t.total])
    return { code: id, total: t.total }
  },
  'POST track': async (req, res, b) => { await limit('track', who(req), 30); const [o] = await sql('select code, lines, coupon, ship, total, status, created from jar_orders where code = $1 and phone = $2', [text(b.code, 12).toUpperCase(), phone(b.phone)]); return o || fail(404, 'No order matches that number and phone.') },
  'GET me': async (req) => { const u = await user(req); return u ? { user: { name: u.name, email: u.email }, orders: await sql('select code, lines, coupon, ship, total, status, created, name, phone, address, city, state, pin from jar_orders where user_id = $1 order by created desc limit 50', [u.id]) } : { user: null } },
  'POST join': async (req, res, b) => { await limit('join', who(req), 8); const name = text(b.name, 60) || fail(400, 'Enter your name.'), mail = email(b.email); if (typeof b.password !== 'string' || b.password.length < 8 || b.password.length > 200) fail(400, 'Use a password with at least 8 characters.'); const [u] = await sql('insert into jar_users (name, email, pass) values ($1,$2,$3) on conflict do nothing returning id, name, email', [name, mail, await hash(b.password)]); return u ? begin(res, u) : fail(409, 'There is already an account with this email. Please log in.') },
  'POST login': async (req, res, b) => { await limit('user', who(req), 12); const [u] = await sql('select * from jar_users where email = $1', [email(b.email)]), kept = u?.pass || '00:' + '0'.repeat(64), got = await hash(typeof b.password === 'string' ? b.password.slice(0, 200) : '', kept.split(':')[0]); if (!u || !timingSafeEqual(Buffer.from(got), Buffer.from(kept))) fail(401, 'That email and password don’t match.'); return begin(res, u) },
  'POST logout': async (req, res) => { const t = session(req); if (t) await sql('delete from jar_sessions where token = $1', [sha(t)]); stay(res, '', 0); return { ok: true } },
  'GET reviews': async () => ({ list: await sql('select pickle, name, city, stars, body, created from jar_reviews where not hidden order by created desc limit 200') }),
  'POST review': async (req, res, b) => { await limit('review', who(req), 10); if (!find(b.pickle)) fail(400, 'Not found.'); const stars = Math.round(+b.stars), body = text(b.body, 600); if (!(stars >= 1 && stars <= 5)) fail(400, 'Choose 1 to 5 stars.'); if (body.length < 5) fail(400, 'Write a few words about it.'); const [o] = await sql('select id, name, city, lines, status from jar_orders where code = $1 and phone = $2', [text(b.code, 12).toUpperCase(), phone(b.phone)]); if (!o) fail(404, 'No order matches that number and phone.'); if (!o.lines.some((l) => l.id === b.pickle || (l.combo && combo(l.combo).items.some(([i]) => i === b.pickle)))) fail(400, 'That order doesn’t include this pickle.'); if (o.status !== 'delivered') fail(400, 'You can review it once your jar is delivered.'); await sql('insert into jar_reviews (pickle, order_id, name, city, stars, body) values ($1,$2,$3,$4,$5,$6) on conflict (pickle, order_id) do update set stars = $5, body = $6', [b.pickle, o.id, o.name.split(' ')[0], o.city, stars, body]); return { ok: true } },
  'POST news': async (req, res, b) => { await limit('news', who(req), 6); await sql('insert into jar_news (email) values ($1) on conflict do nothing', [email(b.email)]); return { ok: true, code: COUPON } },
  'POST message': async (req, res, b) => { await limit('message', who(req), 6); const name = text(b.name, 60) || fail(400, 'Enter your name.'), from = contact(b.contact), body = text(b.body, 1500) || fail(400, 'Write a short message.'); await sql('insert into jar_messages (name, contact, body) values ($1,$2,$3)', [name, from, body]); return { ok: true } },
  'POST kitchen/login': async (req, res, b) => { await limit('login', who(req), 8); if (!timingSafeEqual(Buffer.from(sha(typeof b.password === 'string' ? b.password : '')), Buffer.from(sha(secret())))) fail(401, 'That password is not right.'); const t = randomBytes(32).toString('hex'); await sql('delete from jar_admins where expires < now()'); await sql(`insert into jar_admins values ($1, $2, now() + interval '12 hours')`, [sha(t), sha(secret())]); cookie(res, t, 43200); return { ok: true } },
  'POST kitchen/logout': async (req, res) => { const t = token(req); if (t) await sql('delete from jar_admins where token = $1', [sha(t)]); cookie(res, '', 0); return { ok: true } },
  'GET kitchen': async (req) => { await admin(req); return { orders: await sql('select * from jar_orders order by created desc limit 300'), messages: await sql('select * from jar_messages order by created desc limit 200'), reviews: await sql('select * from jar_reviews order by created desc limit 200'), news: (await sql('select email from jar_news order by created desc limit 500')).map((n) => n.email), off: await soldOut() } },
  'POST kitchen/review': async (req, res, b) => { await admin(req); await sql('update jar_reviews set hidden = $2 where id = $1', [uuid(b.id), !!b.hidden]); return { ok: true } },
  'POST kitchen/status': async (req, res, b) => { await admin(req); if (typeof b.status !== 'string' || !Object.hasOwn(STATUS, b.status)) fail(400, 'Not found.'); const [r] = await sql('update jar_orders set status = $2 where id = $1 returning id, status', [uuid(b.id), b.status]); return r || fail(404, 'Not found.') },
  'POST kitchen/stock': async (req, res, b) => { await admin(req); if (!find(b.id)) fail(400, 'Not found.'); await sql(b.off ? 'insert into jar_soldout values ($1) on conflict do nothing' : 'delete from jar_soldout where id = $1', [b.id]); return { off: await soldOut() } },
  'POST kitchen/message': async (req, res, b) => { await admin(req); await sql('update jar_messages set done = $2 where id = $1', [uuid(b.id), !!b.done]); return { ok: true } },
}
export default async function handler(req, res) {
  const send = (s, v) => { res.statusCode = s; res.setHeader('Content-Type', 'application/json'); res.setHeader('Cache-Control', 'no-store'); res.end(JSON.stringify(v)) }
  try {
    const url = new URL(req.url, 'http://x'), path = (url.searchParams.get('path') || url.pathname.replace(/^\/api\/?/, '')).replace(/\/$/, ''), run = routes[`${req.method} ${path}`]
    if (!run) return send(404, { error: 'Not found.' })
    if (req.method === 'POST') { const o = req.headers.origin; if (!/^application\/json/.test(req.headers['content-type'] || '') || (o && new URL(o).host !== (req.headers['x-forwarded-host'] || req.headers.host))) return send(403, { error: 'Not allowed.' }) }
    let b = req.body; if (typeof b === 'string') b = JSON.parse(b || '{}'); send(200, await run(req, res, b && typeof b === 'object' ? b : {}, url.searchParams))
  } catch (e) { if (!e.status) console.error(e); send(e.status || 500, { error: e.status ? e.message : 'Something went wrong. Please try again.' }) }
}
