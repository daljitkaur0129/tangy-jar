// One jar you can turn, used on each pickle's page
import { Suspense, useRef } from 'react'
import { Canvas, useFrame } from '@react-three/fiber'
import Jar from './Jar.jsx'
import { Env } from './Roof.jsx'
import { calm } from '../kit.js'
function Turn({ spec, turn }) { const g = useRef(), ripe = useRef(0.9); useFrame(({ camera, size, clock }, dt) => { camera.position.set(0, 2.2, Math.max(6.9, 5.6 / (size.width / size.height))); camera.lookAt(0, 1.32, 0); if (!turn.held && !calm && turn.auto) turn.v += dt * 0.25; g.current.rotation.y += (turn.v + Math.sin(clock.elapsedTime * 0.4) * (calm ? 0 : 0.25) - g.current.rotation.y) * Math.min(1, dt * 7) }); return <group ref={g}><Jar spec={spec} ripe={ripe} /></group> }
export default function Spin({ spec }) {
  const turn = useRef({ v: 0, held: null }).current, end = () => { turn.held = null }
  return <div className="stage turn" aria-hidden="true" onPointerDown={(e) => { turn.held = [e.clientX, turn.v] }} onPointerMove={(e) => { if (turn.held) turn.v = turn.held[1] + (e.clientX - turn.held[0]) * 0.011 }} onPointerUp={end} onPointerLeave={end}><Canvas shadows="percentage" dpr={[1, 1.7]} camera={{ fov: 32 }} gl={{ alpha: true }}><Env k={0.45} /><hemisphereLight args={['#fff', '#e0b080', 0.5]} /><directionalLight position={[-4, 7, 5]} intensity={3} color="#fff0d8" castShadow shadow-mapSize={[1024, 1024]} shadow-normalBias={0.03} /><mesh rotation-x={-Math.PI / 2} receiveShadow><circleGeometry args={[6, 40]} /><shadowMaterial opacity={0.28} /></mesh><Suspense fallback={null}><Turn spec={spec} turn={turn} /></Suspense></Canvas></div>
}
