// Fill your own jar, then let the days pass
import { lazy, Suspense, useEffect, useMemo, useRef, useState } from 'react'
import { DAYS, HEAT, MAINS, MASALA, mixName, mixTaste, mixText, OILS, rupees, sizeName, TASTES, unit } from '../shared.js'
import { add, blip, calm, evening, has3D } from './kit.js'
import { Taste } from './bits.jsx'
const Roof = lazy(() => import('./three/Roof.jsx')), TINT = { mango: '#E0A526', lemon: '#D9B92E', green: '#6B7F3A', red: '#A61E1E', garlic: '#B5651D', amla: '#8A9A3B' }
const kindOf = { mango: 'mango', lemon: 'lemon', green: 'green', red: 'red', garlic: 'garlic', amla: 'amla' }
export default function Make() {
  const [m, setM] = useState({ mains: ['mango'], masala: ['saunf', 'kalonji'], oil: 'mustard', heat: 2, days: 6, name: '' }), [size, setSize] = useState(250), [shut, setShut] = useState(false), [shown, setShown] = useState(calm ? 6 : 0), three = has3D()
  const time = useRef(0.3), ripe = useRef(0), now = useRef(calm ? 6 : 0), goal = useRef(6), wait = useRef(calm ? 0 : 6.4); goal.current = m.days
  useEffect(() => { let id, last = performance.now(); const tick = (n) => { id = requestAnimationFrame(tick); const dt = Math.min(0.05, (n - last) / 1000); last = n; wait.current -= dt; const g = wait.current > 0 ? Math.min(now.current, goal.current) : goal.current
    if (now.current < g) { time.current += dt / 0.62; if (time.current >= 1) { time.current = 0; now.current++; setShown(now.current); blip('day') } } else if (now.current > g) { now.current = g; setShown(g) } else if (Math.abs(time.current - 0.3) > 0.01) { time.current += Math.min(dt / 1.4, 0.3 - time.current + (time.current > 0.31 ? 1 : 0)); if (time.current >= 1) time.current = 0 }
    ripe.current += ((now.current + Math.min(1, time.current) * (now.current < g ? 1 : 0)) / DAYS - ripe.current) * Math.min(1, dt * 5); evening(time.current > 0.78 && time.current < 0.98 ? 1 : 0) }; id = requestAnimationFrame(tick); return () => { cancelAnimationFrame(id); evening(0) } }, [])
  const hold = (ms) => { if (!calm) wait.current = ms / 1000 }
  const set = (p) => { setM((o) => ({ ...o, ...p })); setShut(false) }, flip = (k, v, max, min = 0) => { const has = m[k].includes(v), n = has ? m[k].filter((x) => x !== v) : [...m[k], v].slice(-max); if (n.length < min) return; set({ [k]: n }); hold(k === 'mains' ? 6200 : 3300); if (k === 'mains') { now.current = 0; setShown(0) } blip(k === 'mains' ? 'drop' : 'seed') }
  const line = { mix: { ...m, name: m.name.trim() }, size, qty: 1 }, tint = TINT[m.mains[0]]
  const jars = useMemo(() => [{ spec: { kinds: m.mains.map((k) => kindOf[k]), spices: m.masala, oil: m.oil, heat: m.heat, label: { name: mixName(m), sub: m.mains.map((k) => MAINS[k][0]).join(' and '), foot: `${sizeName(size)} · ${m.days} days of sun`, tint } }, ripe, sealed: shut, tag: shut, pour: true }], [m, shut, size])
  return <main className="make"><div className="view">{three ? <Suspense fallback={null}><Roof focus time={time} jars={jars} /></Suspense> : <img className="stage" src="./jars/rest.webp" alt="" />}<p className="day" aria-live="polite">{shown ? `Day ${shown}` : 'Just cut'}</p></div>
    <form className="mixer" onSubmit={(e) => { e.preventDefault(); if (!shut) { setShut(true); blip('lid') } else add(line, mixName(line.mix)) }}><h1>Fill your own jar</h1>
      <fieldset><legend>What goes in <small>one or two</small></legend><div className="opts">{Object.entries(MAINS).map(([k, v]) => <label key={k} style={{ '--t': TINT[k] }}><input type="checkbox" checked={m.mains.includes(k)} onChange={() => flip('mains', k, 2, 1)} /><span>{v[0]}</span></label>)}</div></fieldset>
      <fieldset><legend>Masala <small>up to four</small></legend><div className="opts">{Object.entries(MASALA).map(([k, n]) => <label key={k}><input type="checkbox" checked={m.masala.includes(k)} onChange={() => flip('masala', k, 4)} /><span>{n}</span></label>)}</div></fieldset>
      <fieldset><legend>Poured over with</legend><div className="opts">{Object.entries(OILS).map(([k, n]) => <label key={k}><input type="radio" name="oil" checked={m.oil === k} onChange={() => { set({ oil: k }); hold(3000) }} /><span>{n}</span></label>)}</div></fieldset>
      <fieldset><legend>Red chilli</legend><div className="opts">{[1, 2, 3].map((n) => <label key={n}><input type="radio" name="heat" checked={m.heat === n} onChange={() => { set({ heat: n }); hold(3300); blip('seed') }} /><span>{HEAT[n]}</span></label>)}</div></fieldset>
      <label className="days"><span><b>Days in the sun</b><output>{m.days}</output></span><input type="range" min="0" max={DAYS} value={m.days} onChange={(e) => set({ days: +e.target.value })} /><small>{m.days < 4 ? 'Fresh and crunchy' : m.days < 9 ? 'Softer, with a deeper tang' : 'Dark, soft and mellow'}</small></label>
      <label className="field"><span>Name on the label</span><input value={m.name} maxLength="16" placeholder="Biji" onChange={(e) => set({ name: e.target.value })} /></label>
      <Taste names={TASTES} list={mixTaste(m)} />
      <fieldset><legend>Jar size</legend><div className="opts">{[250, 500].map((s) => <label key={s}><input type="radio" name="size" checked={size === s} onChange={() => { setSize(s); setShut(false) }} /><span>{sizeName(s)}</span></label>)}</div></fieldset>
      <div className="seal"><strong>{rupees(unit(line))}</strong><button className="btn">{shut ? 'Add to cart' : 'Seal the jar'}</button>{shut && <button type="button" className="btn line" onClick={() => setShut(false)}>Open it again</button>}</div><p className="hint">{mixText(line.mix)}</p></form></main>
}
