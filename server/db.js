// Postgres. Online it uses DATABASE_URL; server/dev.js plugs in a local one.
let query, ready
export function useDatabase(q) { query = q; ready = undefined }
// every table starts with jar_, so one database can serve more than one project
const schema = [
  `create table if not exists jar_orders (id uuid primary key default gen_random_uuid(), code text not null unique, name text not null, phone text not null, address text not null, city text not null, pin text not null, state text not null, ship text not null, user_id uuid, lines jsonb not null, coupon text not null default '', total int not null, status text not null default 'placed', created timestamptz not null default now())`,
  `create table if not exists jar_users (id uuid primary key default gen_random_uuid(), name text not null, email text not null unique, pass text not null, created timestamptz not null default now())`,
  `create table if not exists jar_sessions (token text primary key, user_id uuid not null references jar_users(id) on delete cascade, expires timestamptz not null)`,
  `create table if not exists jar_reviews (id uuid primary key default gen_random_uuid(), pickle text not null, order_id uuid not null, name text not null, city text not null, stars int not null, body text not null, hidden boolean not null default false, created timestamptz not null default now(), unique (pickle, order_id))`,
  `create table if not exists jar_news (email text primary key, created timestamptz not null default now())`,
  `create table if not exists jar_messages (id uuid primary key default gen_random_uuid(), name text not null, contact text not null, body text not null, done boolean not null default false, created timestamptz not null default now())`,
  `create table if not exists jar_soldout (id text primary key)`,
  `create table if not exists jar_attempts (key text not null, at timestamptz not null default now())`,
  `create table if not exists jar_admins (token text primary key, pass text not null, expires timestamptz not null)`,
]
async function open() {
  if (!query) {
    // Vercel can add a prefix to the name, e.g. JAR_DATABASE_URL
    const env = process.env, find = (end) => env[Object.keys(env).find((k) => k.endsWith('_' + end) && /^postgres(ql)?:/.test(env[k]))]
    const url = env.DATABASE_URL || env.POSTGRES_URL || find('DATABASE_URL') || find('POSTGRES_URL')
    if (!url) throw Object.assign(new Error('No database is connected'), { status: 503 })
    const { default: pg } = await import('pg'), pool = new pg.Pool({ connectionString: url, max: 3 })
    pool.on('error', (e) => console.error('database', e.message)); query = (t, v) => pool.query(t, v)
  }
  for (const s of schema) await query(s).catch((e) => { if (!['23505', '42P07'].includes(e.code)) throw e })
}
export async function sql(text, values = []) { ready ??= open().catch((e) => { ready = undefined; throw e }); await ready; return (await query(text, values)).rows }
