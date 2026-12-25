# Tangy Jar

Homemade pickles from Mukerian, Punjab. Designed in Figma by Daljit Kaur, then built as a full-stack store.

**Live website:** https://tangy-jar.vercel.app/

The home page is Nani's terrace in 3D. Move the sun and the light, the shadows and the pickles in the jars change with it. Visitors can also fill a jar of their own: drop in the mango, choose the masala, pour the oil, give it up to 12 days of sun and put a name on the label. Then they can order it.

**Front end:** React, Vite, Three.js (React Three Fiber)
**Back end:** Node.js functions on Vercel, PostgreSQL
**Pictures and models:** made in Blender from scratch, see `art/`

## What's in it
- Eight pickles, two combos and the make-your-own jar, with search and filters
- Cart, first-order coupon, free delivery above ₹499, standard and express delivery
- Pay on delivery, order tracking, customer accounts and a wishlist
- Reviews that only delivered orders can write
- A private kitchen page for orders, stock, messages and reviews
- Terrace music, off until someone turns it on

## Change prices
Every pickle, price and rule is in `shared.js`. The website and the server both read that file.

## Run it
Needs Node.js 20.19 or newer.
```
npm install
npm run dev
```
Open http://localhost:3000. A small local database is created in `.data`, and the terminal shows a kitchen password for that run. `npm test` checks prices, orders, accounts and reviews.

## Put it online
1. In Vercel, import the repository, then open **Storage** and connect a Postgres database. One Neon database can serve several projects, because every table here starts with `jar_`.
2. In **Settings, Environment Variables**, add `ADMIN_PASSWORD` with at least 12 characters.
3. Redeploy. The kitchen page is at `/#/kitchen`.

Until a database is connected, the store runs as a preview and says so when someone orders.
