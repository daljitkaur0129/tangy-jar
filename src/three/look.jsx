// Shared materials, and a loader that unpacks the small model files
import { useMemo } from 'react'
import { useLoader } from '@react-three/fiber'
import { GLTFLoader } from 'three/examples/jsm/loaders/GLTFLoader.js'
import * as THREE from 'three'
export const shiny = []
// tiny pits, dust and masala specks, so nothing looks like plastic
export function textured(m, { bump = 0.5, scale = 26, speck = 0, mottle = 0.25 } = {}) {
  m.onBeforeCompile = (s) => {
    s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nvarying vec3 vO;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvO = position;\n#ifdef USE_INSTANCING\nvO += instanceMatrix[3].xyz * 3.7;\n#endif')
    s.fragmentShader = s.fragmentShader.replace('#include <common>', `#include <common>
varying vec3 vO; uniform mat3 normalMatrix;
float h3(vec3 p){ p = fract(p * .3183 + vec3(.1,.17,.13)); p *= 17.; return fract(p.x * p.y * p.z * (p.x + p.y + p.z)); }
float n3(vec3 x){ vec3 i = floor(x), f = fract(x); f = f*f*(3.-2.*f); return mix(mix(mix(h3(i),h3(i+vec3(1,0,0)),f.x),mix(h3(i+vec3(0,1,0)),h3(i+vec3(1,1,0)),f.x),f.y),mix(mix(h3(i+vec3(0,0,1)),h3(i+vec3(1,0,1)),f.x),mix(h3(i+vec3(0,1,1)),h3(i+vec3(1,1,1)),f.x),f.y),f.z); }
float g3(vec3 p){ return n3(p) * .65 + n3(p * 2.7) * .35; }`)
      .replace('#include <color_fragment>', `#include <color_fragment>
vec3 q = vO * ${scale.toFixed(1)}; float n0 = g3(q); diffuseColor.rgb *= 1. + (n3(vO * ${(scale * 0.22).toFixed(2)}) - .5) * ${mottle.toFixed(2)} + (n0 - .5) * ${(mottle * 0.7).toFixed(2)};
${speck ? `float sp = smoothstep(.6, .72, n3(vO * 21.) * .55 + n3(vO * 47. + 4.) * .45); diffuseColor.rgb = mix(diffuseColor.rgb, vec3(.34,.05,.012), sp * ${speck.toFixed(2)});` : ''}`)
      .replace('#include <normal_fragment_maps>', `#include <normal_fragment_maps>
float e = .35; vec3 dn = vec3(g3(q + vec3(e,0,0)), g3(q + vec3(0,e,0)), g3(q + vec3(0,0,e))) - n0; normal = normalize(normal - normalMatrix * dn * ${bump.toFixed(2)});`)
  }; m.customProgramCacheKey = () => [bump, scale, speck, mottle].join(); return m
}
const std = (p) => new THREE.MeshStandardMaterial({ vertexColors: true, ...p }), phys = (p) => new THREE.MeshPhysicalMaterial({ vertexColors: true, ...p }), metal = (m, k) => { m.userData.k = k; shiny.push(m); return m }
export const LOOK = {
  skin: textured(phys({ roughness: 0.46, clearcoat: 0.3, clearcoatRoughness: 0.3 }), { bump: 0.35, scale: 30, mottle: 0.22 }), fresh: textured(std({ roughness: 0.55 }), { bump: 0.7, scale: 22, speck: 0.25 }), matte: textured(std({ roughness: 0.9, side: 2 }), { bump: 0.9, scale: 24, mottle: 0.35 }), wood: textured(std({ roughness: 0.62 }), { bump: 0.7, scale: 14, mottle: 0.5 }), cloth: textured(std({ roughness: 1, side: 2 }), { bump: 0.5, scale: 70, mottle: 0.1 }), leaf: std({ roughness: 0.6, side: 2 }), gloss: phys({ roughness: 0.3, clearcoat: 1, clearcoatRoughness: 0.12 }), steel: metal(std({ metalness: 1, roughness: 0.24, side: 2 }), 1.25), brass: metal(std({ metalness: 1, roughness: 0.3, side: 2 }), 1.2),
  meat: textured(phys({ roughness: 0.4, clearcoat: 0.75, clearcoatRoughness: 0.16 }), { bump: 0.75, scale: 17, speck: 0.8, mottle: 0.35 }),
}
const whole = (n) => { n.updateMatrix(); const g = n.geometry.clone(); for (const k of ['position', 'normal', 'color']) { const a = g.attributes[k]; if (!a) continue; const o = new Float32Array(a.count * 3); for (let i = 0; i < a.count; i++) { o[i * 3] = a.getX(i); o[i * 3 + 1] = a.getY(i); o[i * 3 + 2] = a.getZ(i) } g.setAttribute(k, new THREE.BufferAttribute(o, 3)) } return g.applyMatrix4(n.matrix) }
const cache = {}
export const useModels = (file) => { const g = useLoader(GLTFLoader, file); return useMemo(() => (cache[file] ??= (() => { const o = {}; g.scene.traverse((n) => { if (n.isMesh) { let m = n; while (m.parent && m.parent !== g.scene && !m.name) m = m.parent; o[n.name || m.name] = whole(n) } }); return o })()), [g]) }
export const usePieces = () => useModels('./pieces.glb')
export function Prop({ id, s = 1, flat, ...p }) { const lib = useModels('./props.glb'); return <group scale={s} {...p}>{Object.keys(lib).filter((k) => k.split('__')[0] === id).map((k) => <mesh key={k} geometry={lib[k]} material={LOOK[k.split('__')[1]]} castShadow={!flat} receiveShadow />)}</group> }
