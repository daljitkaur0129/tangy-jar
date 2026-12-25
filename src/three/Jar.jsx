// The glass jar: pieces drop in, spices settle, oil rises, and everything deepens in colour as the days pass
import { useEffect, useLayoutEffect, useMemo, useRef } from 'react'
import { useFrame } from '@react-three/fiber'
import * as THREE from 'three'
import { calm } from '../kit.js'
import { LOOK, Prop, shiny, usePieces } from './look.jsx'
export const seeded = (s) => () => { s = (s * 16807) % 2147483647; return (s - 1) / 2147483646 }
export const mix = (a, b, t) => a + (b - a) * t, ease = (t) => t * t * (3 - 2 * t), clamp = (t, a = 0, b = 1) => Math.min(b, Math.max(a, t))
// piece shapes in each filling, how much room one takes, and what the sun turns it into
export const FILL = { mango: [['mango'], 0.2, '#d98f4a'], lemon: [['lemon'], 0.2, '#dca04a'], green: [['green'], 0.155, '#b9a86a'], red: [['red'], 0.185, '#c9685c'], garlic: [['garlic'], 0.18, '#d99452'], mixed: [['carrot', 'gobhi', 'turnip'], 0.2, '#e08f5c'], grated: [['grated'], 0.115, '#d97a35'], amla: [['amla'], 0.225, '#c9b070'] }
const SEED = { saunf: ['#8d8a45', 0.022, 3], kalonji: ['#17120e', 0.021, 1.4], methi: ['#b9822e', 0.026, 1.3], rai: ['#5a2f18', 0.02, 1], ajwain: ['#84693f', 0.016, 2], jeera: ['#8f6a36', 0.017, 3.2], kalimirch: ['#241a14', 0.036, 1], hing: ['#cf9a48', 0.03, 1], flake: ['#a8200f', 0.03, 0.4] }
const OIL = { mustard: ['#ffd978', '#e08a3c'], sesame: ['#f5d3a0', '#cf7a3c'], none: ['#fff6d2', '#efc074'] }
const packs = {}
function pack(r, tight) {
  const key = r + ':' + tight; if (packs[key]) return packs[key]
  const rnd = seeded(77), d = r * tight, R = 0.9, H = 1.98, out = []
  while (out.length < 700) { let best
    for (let k = 0; k < 24; k++) { const a = rnd() * 6.283, q = (R - r) * (rnd() < 0.5 ? 1 : Math.sqrt(rnd())), x = Math.cos(a) * q, z = Math.sin(a) * q; let y = d; for (let i = Math.max(0, out.length - 160); i < out.length; i++) { const p = out[i], h = 4 * d * d - (x - p[0]) ** 2 - (z - p[2]) ** 2; if (h > 0) y = Math.max(y, p[1] + Math.sqrt(h)) } if (!best || y < best[1]) best = [x, y, z] }
    if (best[1] > H - d) break; out.push(best) }
  return (packs[key] = out)
}
const grain = new THREE.MeshStandardMaterial({ roughness: 0.55 }), dummy = new THREE.Object3D(), white = new THREE.Color('#fff'), tone = new THREE.Color()
// clear in the middle, bright at the edges
const glass = new THREE.MeshPhysicalMaterial({ color: '#0a0f0c', transparent: true, depthWrite: false, roughness: 0.04, clearcoat: 1, clearcoatRoughness: 0.02 })
glass.onBeforeCompile = (s) => { s.fragmentShader = s.fragmentShader.replace('#include <opaque_fragment>', 'float rim = pow(1. - abs(dot(normalize(vNormal), normalize(vViewPosition))), 3.); float shine = max(outgoingLight.r, outgoingLight.b); diffuseColor.a = clamp(shine * .85 + rim * .3 - .03, 0., .92); outgoingLight /= max(diffuseColor.a, .12) * 1.25;\n#include <opaque_fragment>') }
glass.userData.k = 0.9; shiny.push(glass)
const ball = new THREE.SphereGeometry(1, 7, 5)
const LIP = 2.62, FALL = 0.3, POUR = 0.55 // the bowl arrives, then tips
function Pieces({ kinds, ripe, clock, core }) {
  const lib = usePieces(), refs = useRef([]), seen = useRef(-1)
  const sets = useMemo(() => {
    const rnd = seeded(kinds.join().length * 131 + 7), names = kinds.flatMap((k) => FILL[k][0].map((n) => [n, FILL[k][2]])), r = kinds.reduce((a, k) => a + FILL[k][1], 0) / kinds.length, long = (n) => n === 'green' || n === 'red', sets = names.map(([n, c]) => ({ n, c: new THREE.Color(c), list: [] })), e = new THREE.Euler(), v = new THREE.Vector3()
    pack(r, names.some(([n]) => long(n)) ? 0.86 : 0.76).forEach(([x, y, z], i) => {
      const s = sets[Math.floor(rnd() * sets.length)], pos = lib[s.n].attributes.position, a = Math.atan2(z, x), q = new THREE.Quaternion()
      if (long(s.n)) { e.set((rnd() - 0.5) * 0.75, -a, (rnd() - 0.5) * 0.24 + (rnd() < 0.4 ? Math.PI : 0)); q.setFromEuler(e) } else { e.set(rnd() * 6.3, rnd() * 6.3, rnd() * 6.3); q.setFromEuler(e) }
      for (let k = 0; k < 3; k++) { let m = 0, mx = 0, mz = 0; for (let j = 0; j < pos.count; j += 2) { v.fromBufferAttribute(pos, j).applyQuaternion(q); const w = Math.hypot(v.x + x, v.z + z); if (w > m) { m = w; mx = v.x + x; mz = v.z + z } } if (m <= 0.93) break; const f = (m - 0.925) / m; x -= mx * f; z -= mz * f }
      let lo = 9, hi = -9; for (let j = 0; j < pos.count; j += 2) { v.fromBufferAttribute(pos, j).applyQuaternion(q); lo = Math.min(lo, v.y); hi = Math.max(hi, v.y) }
      s.list.push({ x, y: clamp(y, 0.07 - lo, 2.1 - hi), z, q, at: POUR + (y / 2) * 1.7 + rnd() * 0.12, sx: (rnd() - 0.5) * 0.4, sz: (rnd() - 0.5) * 0.5, k: 0.82 + rnd() * 0.3 })
    }); return sets.filter((s) => s.list.length)
  }, [lib, kinds.join()])
  const lay = () => sets.forEach((s, i) => { const m = refs.current[i]; if (!m) return; s.list.forEach((p, j) => { const u = clamp((clock.current - p.at) / FALL), w = u * (0.4 + 0.6 * u); dummy.position.set(mix(p.sx, p.x, w), mix(LIP, p.y, w), mix(p.sz, p.z, w)); dummy.quaternion.copy(p.q); dummy.scale.setScalar(u > 0 ? Math.min(1, 0.6 + u * 2) : 0); dummy.updateMatrix(); m.setMatrixAt(j, dummy.matrix) }); dummy.scale.set(1, 1, 1); m.instanceMatrix.needsUpdate = true })
  const paint = (r) => sets.forEach((s, i) => { const m = refs.current[i]; if (!m) return; s.list.forEach((p, j) => m.setColorAt(j, tone.copy(white).lerp(s.c, r).multiplyScalar(p.k))); m.instanceColor.needsUpdate = true })
  useLayoutEffect(() => { seen.current = -1; lay(); core.current.scale.y = clock.current > 9 ? 1 : 0.01 }, [sets])
  useFrame((_, dt) => { if (clock.current < 3.4) { lay(); core.current.scale.y = clamp((clock.current - POUR - 0.3) / 1.7, 0.01) } if (Math.abs(ripe.current - seen.current) > 0.008) { seen.current = ripe.current; paint(ripe.current) } })
  return sets.map((s, i) => <instancedMesh key={s.n + s.list.length} ref={(m) => { refs.current[i] = m }} args={[lib[s.n], LOOK.meat, s.list.length]} frustumCulled={false} castShadow />)
}
function Spice({ list, heat, clock }) {
  const ref = useRef(), data = useMemo(() => { const rnd = seeded(list.length * 91 + heat * 7 + 5), all = [...list, ...Array(heat).fill('flake')]; return all.flatMap((k) => Array.from({ length: k === 'flake' ? 70 : 110 }, () => { const a = rnd() * 6.283, q = 0.85 + rnd() * 0.08, y = 0.1 + rnd() * 1.88; return { k, x: Math.cos(a) * q, y, z: Math.sin(a) * q, sx: (rnd() - 0.5) * 0.5, sz: (rnd() - 0.5) * 0.5, at: POUR + y * 0.85 + rnd() * 0.1, r: [rnd() * 6, rnd() * 6, rnd() * 6], s: 0.8 + rnd() * 0.5 } })) }, [list.join(), heat])
  const lay = () => { const m = ref.current; data.forEach((p, i) => { const [, s, l] = SEED[p.k], u = clamp((clock.current - p.at) / FALL), w = u * (0.4 + 0.6 * u), z = u > 0 ? s * p.s : 0; dummy.position.set(mix(p.sx, p.x, w), mix(LIP, p.y, w), mix(p.sz, p.z, w)); dummy.rotation.set(...p.r); dummy.scale.set(z, z * l, z); dummy.updateMatrix(); m.setMatrixAt(i, dummy.matrix) }); dummy.scale.set(1, 1, 1); m.instanceMatrix.needsUpdate = true }
  useLayoutEffect(() => { data.forEach((p, i) => ref.current.setColorAt(i, tone.set(SEED[p.k][0]))); ref.current.instanceColor.needsUpdate = true; lay() }, [data])
  useFrame(() => { if (clock.current < 3.4) lay() })
  return <instancedMesh key={data.length} ref={ref} args={[ball, grain, data.length]} frustumCulled={false} />
}
// A steel bowl tips everything in, then a brass can pours the oil
const lean = (g, k, lip, at, side) => { const a = k * 1.75 * side, c = Math.cos(a), s = Math.sin(a), [x, y] = lip; g.rotation.z = a; g.position.set(at[0] - (x * c - y * s), at[1] - (x * s + y * c), 0) }
function Bowl({ clock, kinds }) {
  const g = useRef(), heap = useRef(), lib = usePieces(), names = useMemo(() => kinds.flatMap((k) => FILL[k][0]), [kinds.join()])
  useFrame(() => { const t = clock.current, go = ease(clamp(t / 0.45)) * (1 - ease(clamp((t - 2.75) / 0.5))), tip = ease(clamp((t - 0.3) / 0.5)) * (1 - ease(clamp((t - 2.6) / 0.45))); g.current.visible = t < 3.25 && go > 0.01; lean(g.current, 0.12 + tip * 0.88, [0.62, 0.4], [-0.1 - (1 - go) * 4.2, 2.74 + (1 - go) * 0.8], -1); heap.current.scale.setScalar(clamp(1 - (t - 0.7) / 1.7, 0.001)) })
  return <group ref={g} visible={false}><Prop id="bowl" s={0.62} /><group ref={heap} position-y={0.2}>{Array.from({ length: 16 }, (_, i) => { const a = i * 2.4, q = Math.sqrt(i / 16) * 0.36; return <mesh key={i} geometry={lib[names[i % names.length]]} material={LOOK.meat} position={[Math.cos(a) * q, 0.24 - q * 0.45, Math.sin(a) * q]} rotation={[i, i * 2, i * 3]} scale={0.72} /> })}</group></group>
}
function Can({ clock, level, tint }) {
  const g = useRef(), flow = useRef()
  useFrame(() => { const t = clock.current, go = ease(clamp(t / 0.5)) * (1 - ease(clamp((t - 2.35) / 0.55))), tip = ease(clamp((t - 0.35) / 0.4)) * (1 - ease(clamp((t - 2.1) / 0.4))), on = t > 0.7 && t < 2.2; g.current.visible = t < 2.95 && go > 0.01; lean(g.current, tip * 0.62, [-0.8, 0.84], [0.12 + (1 - go) * 4.2, 2.84 + (1 - go) * 0.7], 1); flow.current.visible = on; const top = 2.82 - clamp((t - 2.05) / 0.15) * 0.7, low = 0.1 + level.current * 1.9, h = Math.max(0.01, (top - low) * clamp((t - 0.7) / 0.16)); flow.current.scale.set(1, h, 1); flow.current.position.set(0.12, top - h / 2, 0) })
  return <><group ref={g} visible={false}><group rotation-y={Math.PI}><Prop id="can" s={0.7} /></group></group><mesh ref={flow} visible={false}><cylinderGeometry args={[0.028, 0.04, 1, 12]} /><meshPhysicalMaterial color={tint} roughness={0.08} clearcoat={1} transparent opacity={0.85} /></mesh></>
}
const curve = (pts) => pts.map(([x, y]) => new THREE.Vector2(x, y)), GLASS = curve([[0.0, 0.02], [0.86, 0.02], [0.95, 0.05], [1, 0.14], [1, 2], [0.985, 2.12], [0.9, 2.26], [0.82, 2.33], [0.8, 2.36], [0.8, 2.52]]), CORE = curve([[0, 0], [0.58, 0], [0.62, 0.1], [0.55, 1.5], [0, 1.62]]), LIQUID = curve([[0, 0.05], [0.9, 0.05], [0.955, 0.12], [0.955, 2], [0.9, 2.01], [0, 2.01]])
let lidGeo; const lid = () => (lidGeo ??= (() => { const n = 180, P = [[0, 2.79, 0], [0.8, 2.79, 0], [0.86, 2.775, 0], [0.885, 2.73, 1], [0.885, 2.45, 1], [0.9, 2.42, 0], [0.885, 2.39, 0], [0.84, 2.39, 0]], v = [], f = []; P.forEach(([r, y, k]) => { for (let j = 0; j < n; j++) { const a = (j / n) * 6.28318, q = r + k * 0.013 * Math.cos(a * 60); v.push(Math.cos(a) * q, y, Math.sin(a) * q) } }); for (let i = 0; i < P.length - 1; i++) for (let j = 0; j < n; j++) { const a = i * n + j, b = i * n + ((j + 1) % n); f.push(a, b, b + n, a, b + n, a + n) } const g = new THREE.BufferGeometry(); g.setAttribute('position', new THREE.Float32BufferAttribute(v, 3)); g.setIndex(f); g.computeVertexNormals(); return g })())
// The paper label, drawn to match the design
export function useLabel({ name, sub, foot, tint }) {
  return useMemo(() => {
    const W = 1100, H = 760, c = document.createElement('canvas'); c.width = W; c.height = H; const x = c.getContext('2d'), t = new THREE.CanvasTexture(c); t.colorSpace = THREE.SRGBColorSpace; t.anisotropy = 8
    const line = (s, y, font, size, col, max = 880) => { do x.font = `${font.replace('$', size)}`; while (x.measureText(s).width > max && (size -= 2) > 20); x.fillStyle = col; x.fillText(s, W / 2, y) }
    const draw = () => { x.textAlign = 'center'; x.textBaseline = 'middle'; x.fillStyle = '#FFF8EC'; x.fillRect(0, 0, W, H); x.strokeStyle = tint; x.lineWidth = 11; x.strokeRect(27, 27, W - 54, H - 54); x.strokeStyle = '#3B1D14'; x.lineWidth = 3; x.strokeRect(45, 45, W - 90, H - 90); line('Tangy Jar', 150, '800 $px "Playfair Display Variable",serif', 118, '#C0292B'); x.fillStyle = tint; x.fillRect(90, 235, W - 180, 175); const l = new THREE.Color(tint), dark = l.r * 0.3 + l.g * 0.6 + l.b * 0.1 > 0.3; line(name, 326, '800 $px "Playfair Display Variable",serif', 112, dark ? '#3B1D14' : '#FFF8EC', 850); line(sub, 485, '600 $px Poppins,sans-serif', 56, '#3B1D14'); line('Handmade in Mukerian, Punjab', 575, '400 $px Poppins,sans-serif', 44, '#3B1D14'); line(foot, 655, '600 $px Poppins,sans-serif', 46, '#C0292B'); t.needsUpdate = true }
    draw(); document.fonts?.ready.then(draw); document.fonts?.load('800 40px "Playfair Display Variable"').then(draw).catch(() => {}); return t
  }, [name, sub, foot, tint])
}
const cap = new THREE.MeshStandardMaterial({ color: '#4d2013', metalness: 0.8, roughness: 0.32, side: 2 }); cap.userData.k = 1; shiny.push(cap)
const Label = ({ on, still, ...p }) => { const map = useLabel(p), m = useRef(), k = useRef(on && still ? 1 : 0); useFrame((_, dt) => { k.current = clamp(k.current + (on ? 1 : -2) * Math.min(dt, 0.05) * 1.6); m.current.visible = k.current > 0; const e = ease(k.current); m.current.scale.setScalar(1 + (1 - e) * 0.5); m.current.position.z = (1 - e) * 1.5 }); return <mesh ref={m}><cylinderGeometry args={[1.014, 1.014, 1.1, 60, 1, true, -1.02, 2.04]} /><meshStandardMaterial map={map} roughness={0.7} /></mesh> }
// spec: { kinds, spices, oil, heat, label }. ripe is a ref from 0 (just cut) to 1 (ready). With pour, the jar is filled as you watch
export default function Jar({ spec, ripe, sealed = true, tag = true, pour = false, ...p }) {
  const live = pour && !calm, top = useRef(), oil = useRef(), core = useRef(), k = useRef(sealed && !live ? 1 : 0), lvl = useRef(live ? 0 : 1), fill = useRef(live ? 0 : 99), oiling = useRef(live ? -2.6 : 99), first = useRef(true), [a, b] = useMemo(() => OIL[spec.oil].map((c) => new THREE.Color(c)), [spec.oil])
  const kinds = spec.kinds.join(), spices = spec.spices.join() + spec.heat, was = useRef(kinds)
  useMemo(() => { if (!live || first.current) return; if (was.current !== kinds) { was.current = kinds; fill.current = 0; oiling.current = -2.6; lvl.current = 0 } }, [kinds])
  const dust = useRef(live ? 0 : 99); useMemo(() => { if (live && !first.current) dust.current = 0 }, [spices, kinds])
  useEffect(() => { if (first.current) { first.current = false; return } if (live && oiling.current > 0) { oiling.current = 0; lvl.current = 0.25 } }, [spec.oil])
  const bowl = useRef(0)
  useFrame((_, dt) => { const d = Math.min(dt, 0.05); if (fill.current < 9) fill.current += d; if (dust.current < 9) dust.current += d; if (oiling.current < 9) oiling.current += d; bowl.current = Math.min(fill.current, dust.current)
    if (oiling.current > 0.8 && lvl.current < 1) lvl.current = Math.min(1, lvl.current + d * 0.72)
    k.current = clamp(k.current + (sealed && fill.current > 3 && oiling.current > 2.4 ? 1 : -1.6) * d * 1.1); const e = ease(k.current); top.current.position.set((1 - e) * 1.5, Math.sin(clamp(1 - e) * 1.9) * 1.1, 0); top.current.rotation.set(0, e * 7, (1 - e) * -0.35); top.current.visible = k.current > 0.02
    oil.current.scale.y = Math.max(0.02, lvl.current); oil.current.visible = lvl.current > 0.02; oil.current.material.color.copy(a).lerp(b, clamp(ripe.current * 0.8 + spec.heat * 0.05)) })
  return <group {...p}>
    <mesh ref={core} position-y={0.08}><latheGeometry args={[CORE, 24]} /><meshStandardMaterial color="#4a1f0a" roughness={0.6} /></mesh>
    <Pieces kinds={spec.kinds} ripe={ripe} clock={fill} core={core} />{(spec.spices.length > 0 || spec.heat > 0) && <Spice list={spec.spices} heat={spec.heat} clock={dust} />}
    {live && <><Bowl clock={bowl} kinds={spec.kinds} /><Can clock={oiling} level={lvl} tint={OIL[spec.oil][0]} /></>}
    <mesh ref={oil} renderOrder={2}><latheGeometry args={[LIQUID, 48]} /><meshBasicMaterial transparent premultipliedAlpha blending={THREE.MultiplyBlending} depthWrite={false} toneMapped={false} fog={false} /></mesh>
    <mesh renderOrder={3} material={glass}><latheGeometry args={[GLASS, 72]} /></mesh>
    <mesh position-y={0.05} rotation-x={Math.PI / 2} renderOrder={3}><torusGeometry args={[0.95, 0.05, 10, 72]} /><meshPhysicalMaterial color="#dfeee8" transparent opacity={0.5} roughness={0.05} clearcoat={1} /></mesh>
    <group ref={top}><mesh geometry={lid()} material={cap} castShadow /></group>
    {spec.label && <group position-y={1.07}><Label on={tag} still={!live} {...spec.label} /></group>}
  </group>
}
