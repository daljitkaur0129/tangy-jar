import { lazy, Suspense, useEffect, useRef, useState } from 'react'
import { CATS, COMBOS, COUPON, DAYS, find, PICKLES } from '../shared.js'
import { api, calm, evening, has3D, reviews, specOf } from './kit.js'
import { Card, Combo, go, useForm } from './bits.jsx'
const Roof = lazy(() => import('./three/Roof.jsx'))
const JARS = [['mirch', -2.35, -1.05, 0.88], ['aam', 0, -0.75, 1.08], ['bharwa', 2.4, -1.15, 0.9]]
const words = (t) => (t < 0.12 ? 'Sunrise' : t < 0.32 ? 'Morning' : t < 0.52 ? 'Noon' : t < 0.7 ? 'Afternoon' : t < 0.82 ? 'Sunset' : 'Night')
function Hero() {
  const time = useRef(calm ? 0.2 : 0.1), day = useRef(3), ripe = useRef(0.3), held = useRef(0), bar = useRef(), [now, setNow] = useState({ d: 3, w: 'Morning', dark: false }), [ready, setReady] = useState(false), solid = has3D()
  useEffect(() => { if (!solid) return; let id, last = performance.now(), shown = ''
    const tick = (n) => { id = requestAnimationFrame(tick); const dt = Math.min(0.05, (n - last) / 1000); last = n; if (document.hidden) return
      if (!calm && n > held.current) time.current += dt / (time.current > 0.8 ? 16 : 46)
      if (time.current >= 1) { time.current = 0; day.current = day.current >= DAYS ? 1 : day.current + 1 }
      const target = (day.current - 1 + Math.min(1, time.current / 0.82)) / DAYS; ripe.current += (target - ripe.current) * Math.min(1, dt * 3); evening(Math.max(0, Math.min(1, (time.current - 0.74) / 0.08)) * (time.current > 0.97 ? 0 : 1))
      if (n > held.current && bar.current) bar.current.value = Math.min(82, time.current * 100)
      const w = words(time.current), dark = time.current > 0.7 && time.current < 0.985, k = w + day.current + dark; if (k !== shown) { shown = k; setNow({ d: day.current, w, dark }) } }
    id = requestAnimationFrame(tick); return () => { cancelAnimationFrame(id); evening(0) } }, [solid])
  return <section className={`hero${now.dark ? ' dark' : ''}${ready ? ' ready' : ''}${solid ? '' : ' flat'}`}>{solid ? <Suspense fallback={null}><Roof time={time} onReady={() => setReady(true)} jars={JARS.map(([id, x, z, s]) => ({ at: [x, 0, z], scale: s, spec: specOf(find(id)), ripe, 'rotation-y': x * -0.07 }))} /></Suspense> : <img className="stage" src="./jars/dry.webp" alt="" />}
    <div className="wrap"><h1>Ghar jaisa swaad, har jar mein</h1><p>Homemade pickles from Nani’s terrace in Mukerian, Punjab, cured the slow way in the sun.</p><div className="row"><a className="btn" href="#/shop">Shop pickles</a><a className="btn line" href="#/make">Fill your own jar</a></div></div>
    {solid && <label className="sunbar"><span><b>Move the sun</b><output>Day {now.d} of {DAYS}, {now.w.toLowerCase()}</output></span><input ref={bar} type="range" min="0" max="82" step="0.5" defaultValue="10" onInput={(e) => { time.current = +e.target.value / 100; held.current = performance.now() + 2500 }} /></label>}
  </section>
}
const STEPS = [['pick', 'Handpick', 'Firm, sour produce, chosen fresh each season.'], ['sun', 'Sun-dry', 'Cut by hand and dried on white muslin.'], ['mix', 'Hand-mix', 'Tossed with spices we roast ourselves and cold-pressed oil.'], ['rest', 'Rest and pack', 'Matured in glass on the terrace, then sealed.']]
export default function Home() {
  const list = reviews.use().filter((r) => r.stars >= 4).slice(0, 3), f = useForm(async (d, el) => { await api('news', d); el.reset(); setDone(true) }), [done, setDone] = useState(false)
  return <main><Hero />
    <section className="wrap band"><h2>Pick a flavour</h2><div className="cats">{Object.entries(CATS).map(([k, n]) => { const p = PICKLES.find((x) => x.cat === k); return <a key={k} href={'#/shop/' + k} style={{ '--t': p.tint }}><img src={`./jars/${p.id}.webp`} alt="" loading="lazy" width="900" height="900" /><span>{n}</span></a> })}</div></section>
    <section className="wrap band"><div className="between"><h2>Our bestsellers</h2><a className="more" href="#/shop">All eight pickles</a></div><div className="grid">{['aam', 'nimbu', 'mirch', 'mixed'].map((id) => <Card key={id} p={find(id)} />)}</div></section>
    <section className="promo"><img src="./jars/rest.webp" alt="Four jars of pickle resting on a sunny terrace ledge" loading="lazy" width="1600" height="1000" /><div className="wrap"><div><h2>Make a jar nobody else has</h2><p>Drop in the mango, choose the masala, pour the oil and leave it in the sun for as many days as you like. Then put your name on the label. We’ll make it for real.</p><button className="btn gold" onClick={() => go('make')}>Fill your own jar</button></div></div></section>
    <section className="wrap band"><h2>How we make it</h2><ol className="steps">{STEPS.map(([k, t, d]) => <li key={k}><img src={`./jars/${k}.webp`} alt="" loading="lazy" width="900" height="1100" /><h3>{t}</h3><p>{d}</p></li>)}</ol></section>
    <section className="wrap band"><h2>Combos</h2><div className="combos">{COMBOS.map((c) => <Combo key={c.id} c={c} />)}</div></section>
    {list.length > 0 && <section className="wrap band"><h2>What our customers say</h2><div className="revs">{list.map((r, i) => <Review key={i} r={r} />)}</div></section>}
    <section className="thali"><img src="./jars/thali.webp" alt="A steel thali with parathas, dal, curd and mango pickle" loading="lazy" width="1600" height="1100" /><div><h2>10% off your first order</h2><p>Leave your email and we’ll tell you when a new batch comes off the terrace.</p>{done ? <p className="code">Your code is <b>{COUPON}</b>. Use it in your cart.</p> : <form onSubmit={f.submit}><input name="email" type="email" required placeholder="Your email" aria-label="Your email" autoComplete="email" /><button className="btn" disabled={f.busy}>Get my code</button></form>}<p className="err" role="alert">{f.err}</p></div></section>
  </main>
}
export const Review = ({ r }) => <figure><span className="stars" role="img" aria-label={`${r.stars} out of 5`}>{'★'.repeat(r.stars)}<i>{'★'.repeat(5 - r.stars)}</i></span><blockquote>{r.body}</blockquote><figcaption>{r.name}, {r.city}</figcaption></figure>
