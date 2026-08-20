# Elistar Tech — Website

A complete, static, mobile-first website for Elistar Tech (electronics & gadgets retailer, Mwanza). Built in plain HTML/CSS/JS — no build step, no framework, no server required. Chosen deliberately: a small retail site with WhatsApp as the main conversion channel doesn't need a JS framework's overhead, and plain files mean you (or anyone) can edit and deploy it with zero setup.

## 1. Project structure

```
elistar-tech/
├── index.html          Home
├── about.html           About Us
├── products.html         Products (catalog + filters)
├── product.html          Product detail (dynamic, ?id=p1)
├── faq.html              FAQ (accordion)
├── contact.html           Contact (form + map + info)
├── privacy.html            Privacy Policy
├── terms.html              Terms & Conditions
├── css/style.css          All styling (design system at the top)
├── js/main.js              Nav, FAQ accordion, form logic, WhatsApp links
├── js/products.js          Product catalog data + rendering
├── assets/logo.jpg          Your logo (currently the file you uploaded)
├── robots.txt / sitemap.xml  SEO
├── build.py / pages.py       Python scripts used to generate the HTML (optional — see below)
└── README.md
```

## 2. How to run it locally

No install needed. From inside the `elistar-tech` folder, run:

```
python3 -m http.server 8000
```

Then open `http://localhost:8000` in your browser. (Opening `index.html` directly by double-clicking also works for most pages, except the Google Maps embed and some browsers' handling of relative links.)

## 3. Sitemap — and what was intentionally left out

Built: Home, About Us, Products, Product Details, FAQ, Contact, Privacy Policy, Terms & Conditions.

Left out on purpose, per your business type:
- **Separate "Services" page** — Elistar Tech sells products, not services, so the equivalent content ("What we offer": genuine stock, warranty, WhatsApp ordering) lives as a homepage section instead.
- **Separate "Why Choose Us" page** — folded into a homepage section so it's seen without an extra click, which matters more for a WhatsApp-order-driven site.
- **Projects/Portfolio page** — not applicable to a retail electronics business (no client projects to showcase).
- **Separate Testimonials page** — shown as a homepage section instead, clearly marked as sample content until you add real reviews.

## 4. Editing company information

- **Phone / WhatsApp**: edit `SITE.whatsapp` and `SITE.phoneHref` at the top of `js/main.js`. Number is currently `255714920578` (Tanzania international format, no `+` or spaces).
- **Email**: edit `SITE.email` in `js/main.js` — currently a placeholder (`info@elistartech.co.tz`). Replace with your real business email.
- **Instagram**: edit `SITE.instagram` in `js/main.js`.
- **Address / map**: edit the `[ADD PHYSICAL ADDRESS]` placeholders in `contact.html`, `faq.html`, and `about.html`, and update the Google Maps embed URL in `contact.html` (search `output=embed`).
- **Stats/numbers** (years in business, customers served, etc.): search for `[ADD` across the HTML files — every bracketed placeholder marks a real statistic you should fill in. Nothing was invented.
- **Testimonials**: replace the three sample cards in `index.html` (search for `placeholder-flag`) with real customer quotes, and remove the "Sample — replace with real review" tag once they're genuine.

## 5. Editing products

All product data lives in one place: `js/products.js`, in the `PRODUCTS` array. Each product looks like:

```js
{
  id: "p1",
  name: "Elistar A12 Smartphone",
  category: "Smartphones",
  icon: "📱",          // placeholder emoji thumbnail — see note below
  price: 289000,         // TSh, numbers only
  oldPrice: 329000,       // optional, set to null if no discount
  tag: "Best seller",     // optional badge, or null
  short: "One-line description shown on cards.",
  specs: ["Spec one", "Spec two", "..."],
  stock: "In stock"        // or "Low stock" / "Out of stock"
}
```

Add, remove, or edit products by editing this array — the catalog page, filters, homepage "Featured products", and product detail pages all pull from it automatically. No other file needs to change.

## 6. Replacing images

- **Logo**: replace `assets/logo.jpg` with your logo file (keep the same filename, or update the `src="assets/logo.jpg"` references across all HTML files). For best results on the dark header, use a version with a transparent background.
- **Product photos**: products currently use emoji icons as placeholder thumbnails (visible in `product-thumb` boxes) since no product photography was provided. To use real photos:
  1. Add image files to `assets/products/` (create this folder).
  2. In `js/products.js`, add an `image: "assets/products/yourfile.jpg"` field to a product.
  3. In `js/products.js`, inside `renderProductCard()` and `initProductDetail()`, swap the `<span aria-hidden="true">${p.icon}</span>` line for `<img src="${p.image}" alt="${p.name}">` — happy to make this change for you if you share the photos.

## 7. Connecting the contact form

The contact form does **not** send email or store data anywhere — it validates your input, then opens WhatsApp with your message pre-filled, sent straight to your WhatsApp number. This avoids needing a backend/server for a simple lead-capture form. If you'd rather receive form submissions by email instead (or in addition), you'd need a form backend (e.g. Formspree, or your own server endpoint) — let me know if you want this added.

## 8. Deploying the website

Any static hosting works, since there's no build step:

- **Netlify / Vercel**: drag-and-drop the `elistar-tech` folder (or connect a Git repo) — deploys in seconds.
- **GitHub Pages**: push this folder to a repo and enable Pages in repo settings.
- **Shared hosting / cPanel**: upload all files via FTP into `public_html`.

Before going live:
1. Buy/point a domain (used in this project as a placeholder: `elistartech.co.tz`) and update it in every `<link rel="canonical">` and `og:` tag if it differs.
2. Fill in every `[ADD ...]` placeholder (statistics, address, dates, payment methods).
3. Replace the sample testimonials and product photos.
4. Update `sitemap.xml` if the domain changes.

No environment variables or API keys are required — the whole site is static and client-side.

## 9. Quality checklist already covered

- Mobile-first responsive layout (phones, tablets, laptops, desktops)
- Sticky header with working mobile hamburger menu
- FAQ accordion, product category filters, form validation — all vanilla JS, no dependencies
- Semantic HTML, heading hierarchy, alt text, visible focus states, reduced-motion support
- SEO: titles, meta descriptions, Open Graph tags, canonical URLs, robots.txt, sitemap.xml
- No secrets, API keys, or credentials anywhere in the code
