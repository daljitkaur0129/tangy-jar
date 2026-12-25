import { lazy, Suspense, useEffect, useRef, useState } from 'react'
import { CATS } from '../shared.js'
import { cart, sound, toast, toggleSound, wish } from './kit.js'
import { go, Icon } from './bits.jsx'
import Home from './Home.jsx'
import { Combos, Pickle, Shop } from './Shop.jsx'
import { Cart, Checkout, Track } from './Cart.jsx'
import { Account, Contact, Faqs, Policies, Saved, Story } from './Info.jsx'
const Make = lazy(() => import('./Make.jsx')), Kitchen = lazy(() => import('./Kitchen.jsx'))
const PAGES = { '': Home, shop: Shop, combos: Combos, pickle: Pickle, make: Make, cart: Cart, checkout: Checkout, track: Track, story: Story, contact: Contact, faqs: Faqs, policies: Policies, saved: Saved, account: Account, kitchen: Kitchen }, NAV = [['shop', 'Shop'], ['make', 'Fill your own jar'], ['combos', 'Combos'], ['story', 'Our story'], ['contact', 'Contact']]
const at = () => location.hash.replace(/^#\/?/, '').split('/').map(decodeURIComponent)
export default function App() {
  const [parts, setParts] = useState(at), [q, setQ] = useState(''), [menu, setMenu] = useState(false), n = cart.use().reduce((a, l) => a + l.qty, 0), hearts = wish.use().length, on = sound.use(), t = toast.use(), first = useRef(true), page = parts[0] in PAGES ? parts[0] : '', Page = PAGES[page]
  useEffect(() => { const f = () => { setParts(at()); setMenu(false); scrollTo(0, 0) }; addEventListener('hashchange', f); return () => removeEventListener('hashchange', f) }, []); useEffect(() => { if (first.current) first.current = false; else document.getElementById('page').focus({ preventScroll: true }); if (page !== 'shop') setQ('') }, [parts.join('/')])
  return <><header className="top"><p className="strip">Free delivery above ₹499. Your first order is 10% off with SWAAD10.</p><div className="wrap bar"><a className="logo" href="#/"><img src="./icon.svg" alt="" width="34" height="34" />Tangy Jar</a><nav className={menu ? 'open' : ''} aria-label="Main">{NAV.map(([p, l]) => <a key={p} href={'#/' + p} aria-current={page === p ? 'page' : undefined}>{l}</a>)}</nav><form className="search" role="search" onSubmit={(e) => { e.preventDefault(); go('shop') }}><Icon n="search" /><input type="search" placeholder="Search pickles" aria-label="Search pickles" value={q} onChange={(e) => { setQ(e.target.value); if (page !== 'shop' && e.target.value) go('shop') }} /></form>
      <div className="tools2"><button aria-pressed={on} aria-label="Terrace music" title="Terrace music" className={on ? 'playing' : ''} onClick={toggleSound}><Icon n={on ? 'on' : 'off'} /></button><a href="#/saved" aria-label={`Wishlist, ${hearts} saved`}><Icon n="heart" fill={hearts > 0} /></a><a href="#/account" aria-label="Your account"><Icon n="user" /></a><a href="#/cart" aria-label={`Cart, ${n} jar${n === 1 ? '' : 's'}`}><Icon n="cart" />{n > 0 && <b key={n}>{n}</b>}</a><button className="burger" aria-expanded={menu} aria-label="Menu" onClick={() => setMenu(!menu)}><Icon n={menu ? 'close' : 'menu'} /></button></div></div></header>
    <div id="page" tabIndex="-1"><Suspense fallback={<main className="wait" />}><Page arg={parts[1]} parts={parts} q={q} /></Suspense></div>
    {page !== 'kitchen' && page !== 'make' && <footer><div className="wrap"><div><a className="logo" href="#/">Tangy Jar</a><p>Ghar jaisa swaad, har jar mein.</p></div><nav aria-label="Pickles">{Object.entries(CATS).map(([k, l]) => <a key={k} href={'#/shop/' + k}>{l}</a>)}</nav><nav aria-label="Help"><a href="#/track">Track an order</a><a href="#/faqs">FAQs</a><a href="#/policies">Policies</a><a href="#/contact">Contact</a><a href="#/kitchen">Kitchen</a></nav><address>Tangy Jar Kitchen<br />Mukerian, Punjab 144211<br />Monday to Saturday, 10:00 to 18:00</address></div><p className="wrap end"><span>© 2026 Tangy Jar</span><span>Designed by Daljit Kaur</span></p></footer>}
    <div className="toast" role="status">{t && <p key={t.at}>{t.text}{t.link && <a href={'#/' + t.link}>View cart</a>}</p>}</div></>
}
