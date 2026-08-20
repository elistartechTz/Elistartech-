# -*- coding: utf-8 -*-
from build import page

# ============================================================ HOME
home_body = """
  <section class="hero shaft-bg">
    <div class="container hero-grid">
      <div>
        <span class="eyebrow">Genuine electronics · Mwanza</span>
        <h1>Order genuine phones &amp; gadgets, <em>delivered fast</em> across Mwanza.</h1>
        <p class="hero-desc">Elistar Tech stocks smartphones, audio gear, smart devices and accessories — all genuine, all backed by warranty, all one WhatsApp message away.</p>
        <div class="hero-ctas">
          <a class="btn btn-gold" data-wa data-wa-msg="Hello Elistar Tech, I'd like to place an order." href="#">Order on WhatsApp</a>
          <a class="btn btn-outline" href="products.html">Browse products</a>
        </div>
        <div class="hero-stats">
          <div class="hero-stat"><b>[ADD YEARS]+</b><span>Years serving Mwanza</span></div>
          <div class="hero-stat"><b>[ADD NUMBER]+</b><span>Devices sold</span></div>
          <div class="hero-stat"><b>100%</b><span>Genuine products</span></div>
        </div>
      </div>
      <div class="hero-visual">
        <div class="device-card">
          <span class="badge">In stock now</span>
          <div class="device-row">
            <div class="device-tile"><div class="icon">📱</div><b>Smartphones</b><span>from TSh 189,000</span></div>
            <div class="device-tile"><div class="icon">🎧</div><b>Audio</b><span>from TSh 25,000</span></div>
            <div class="device-tile"><div class="icon">⌚</div><b>Smart Devices</b><span>from TSh 45,000</span></div>
            <div class="device-tile"><div class="icon">🔌</div><b>Accessories</b><span>from TSh 8,000</span></div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <div class="trust-bar">
    <div class="container trust-grid">
      <div class="trust-item"><b>[ADD YEARS]+</b><span>Years in business</span></div>
      <div class="trust-item"><b>[ADD NUMBER]+</b><span>Happy customers</span></div>
      <div class="trust-item"><b>100%</b><span>Genuine, warrantied stock</span></div>
      <div class="trust-item"><b>&lt;24h</b><span>Typical delivery in Mwanza city</span></div>
    </div>
  </div>

  <section class="section">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">What we offer</span>
        <h2>Everything you need, sorted honestly.</h2>
        <p>We keep it simple: real devices, fair prices, and support that doesn't disappear after you pay.</p>
      </div>
      <div class="grid-3">
        <div class="card">
          <div class="icon-badge">📦</div>
          <h3>Genuine devices only</h3>
          <p>Every phone, earbud and gadget we sell is sourced from verified suppliers — no counterfeits, no re-boxed fakes.</p>
          <a class="card-link" href="products.html">Browse stock →</a>
        </div>
        <div class="card">
          <div class="icon-badge">🛡️</div>
          <h3>Warranty &amp; after-sales support</h3>
          <p>Products come with a stated warranty period, and we're reachable on WhatsApp if anything needs sorting out.</p>
          <a class="card-link" href="faq.html">Warranty details →</a>
        </div>
        <div class="card">
          <div class="icon-badge">💬</div>
          <h3>WhatsApp ordering &amp; delivery</h3>
          <p>Message us your order, confirm the price, and get it delivered around Mwanza or ready for pickup at our shop.</p>
          <a class="card-link" href="contact.html">Start an order →</a>
        </div>
      </div>
    </div>
  </section>

  <section class="section section-bone2">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Popular right now</span>
        <h2>Featured products</h2>
        <p>A few of the devices customers ask for most. See the full catalog for everything in stock.</p>
      </div>
      <div class="grid-4" id="featured-grid"></div>
      <div class="text-center" style="text-align:center; margin-top:36px;">
        <a class="btn btn-outline-dark" href="products.html">View all products</a>
      </div>
    </div>
  </section>

  <section class="section shaft-bg">
    <div class="container">
      <div class="hero-grid" style="align-items:flex-start;">
        <div>
          <span class="eyebrow">Why choose Elistar Tech</span>
          <h2 style="color:#fff; font-size:clamp(24px,3vw,32px);">Buying electronics in Mwanza shouldn't feel like a gamble.</h2>
          <p style="color:rgba(247,245,239,0.72); max-width:480px;">Fake chargers, resold "new" phones and vanishing sellers are common complaints in the local market. Here's how we do it differently.</p>
        </div>
        <div class="why-list">
          <div class="why-item">
            <div class="mark">✓</div>
            <div><h3 style="color:#fff;">Verified, genuine stock</h3><p style="color:rgba(247,245,239,0.65);">We buy from licensed distributors and can show proof of authenticity on request.</p></div>
          </div>
          <div class="why-item">
            <div class="mark">✓</div>
            <div><h3 style="color:#fff;">Transparent pricing</h3><p style="color:rgba(247,245,239,0.65);">The price you see on WhatsApp is the price you pay — no last-minute add-ons.</p></div>
          </div>
          <div class="why-item">
            <div class="mark">✓</div>
            <div><h3 style="color:#fff;">Real person, real answers</h3><p style="color:rgba(247,245,239,0.65);">You're chatting with our team directly, not a bot that goes quiet after you pay.</p></div>
          </div>
          <div class="why-item">
            <div class="mark">✓</div>
            <div><h3 style="color:#fff;">Fast local delivery</h3><p style="color:rgba(247,245,239,0.65);">Same-day delivery within Mwanza city for most in-stock items, arranged over WhatsApp.</p></div>
          </div>
        </div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head text-center" style="margin-left:auto; margin-right:auto; text-align:center;">
        <span class="eyebrow" style="justify-content:center;">How it works</span>
        <h2>From browsing to delivery in four steps</h2>
      </div>
      <div class="steps">
        <div class="step"><span class="num">01</span><h3>Browse products</h3><p>Check our catalog online or ask us directly on WhatsApp for what you need.</p></div>
        <div class="step"><span class="num">02</span><h3>Message your order</h3><p>Send the product and quantity — we confirm price, stock and delivery time.</p></div>
        <div class="step"><span class="num">03</span><h3>Confirm &amp; pay</h3><p>Pay via mobile money or cash on delivery/pickup, whichever suits you.</p></div>
        <div class="step"><span class="num">04</span><h3>Receive your device</h3><p>Get it delivered around Mwanza or collect it at our shop, warranty included.</p></div>
      </div>
    </div>
  </section>

  <section class="section section-bone2">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Customer feedback</span>
        <h2>What customers say</h2>
        <p>Sample reviews shown below — replace with real customer testimonials as they come in.</p>
      </div>
      <div class="grid-3">
        <div class="testi-card">
          <div class="testi-stars">★★★★★</div>
          <p class="testi-quote">"Ordered a phone on WhatsApp in the morning and it was at my door by evening. Genuine product, exactly as described."</p>
          <div class="testi-person"><div class="testi-avatar">JM</div><div><p class="testi-name">J. Mwakalinga</p><p class="testi-role">Mwanza</p></div></div>
          <span class="placeholder-flag">Sample — replace with real review</span>
        </div>
        <div class="testi-card">
          <div class="testi-stars">★★★★★</div>
          <p class="testi-quote">"Good prices and they actually answer their phone when you have a warranty question. That matters a lot here."</p>
          <div class="testi-person"><div class="testi-avatar">FA</div><div><p class="testi-name">F. Athumani</p><p class="testi-role">Mwanza</p></div></div>
          <span class="placeholder-flag">Sample — replace with real review</span>
        </div>
        <div class="testi-card">
          <div class="testi-stars">★★★★★</div>
          <p class="testi-quote">"Bought earphones and a power bank together, both still working great months later. Will order again."</p>
          <div class="testi-person"><div class="testi-avatar">NK</div><div><p class="testi-name">N. Kessy</p><p class="testi-role">Mwanza</p></div></div>
          <span class="placeholder-flag">Sample — replace with real review</span>
        </div>
      </div>
    </div>
  </section>

  <section class="section-tight">
    <div class="container">
      <div class="cta-band">
        <div>
          <h2>Know what you want? Order it now.</h2>
          <p>Send us a WhatsApp message with the product name — we'll confirm price, stock and delivery in minutes.</p>
        </div>
        <a class="btn btn-gold" data-wa data-wa-msg="Hello Elistar Tech, I'd like to place an order." href="#">Order on WhatsApp</a>
      </div>
    </div>
  </section>

  <script>
    document.addEventListener("DOMContentLoaded", () => {
      const grid = document.getElementById("featured-grid");
      if (grid && typeof PRODUCTS !== "undefined") {
        const featured = PRODUCTS.slice(0, 4);
        grid.innerHTML = featured.map(renderProductCard).join("");
        grid.querySelectorAll("[data-wa]").forEach(el => {
          const msg = el.getAttribute("data-wa-msg") || "";
          el.href = `https://wa.me/${SITE.whatsapp}?text=${encodeURIComponent(msg)}`;
          el.target = "_blank"; el.rel = "noopener";
        });
      }
    });
  </script>
"""

page(
    "index.html",
    "Elistar Tech — Genuine Phones, Gadgets &amp; Accessories in Mwanza",
    "Elistar Tech sells genuine smartphones, audio gear, smart devices and accessories in Mwanza, Tanzania. Order on WhatsApp with fast local delivery.",
    "index.html",
    home_body
)

# ============================================================ ABOUT
about_body = """
  <section class="hero shaft-bg" style="padding:56px 0 64px;">
    <div class="container">
      <span class="eyebrow">About Elistar Tech</span>
      <h1 style="max-width:680px;">Connecting Mwanza to genuine technology, one order at a time.</h1>
      <p class="hero-desc" style="max-width:620px;">We started Elistar Tech to fix a simple problem: it's hard to know if the phone or gadget you're buying locally is actually genuine. We source verified stock, price it fairly, and stand behind it after the sale.</p>
    </div>
  </section>

  <section class="section">
    <div class="container grid-2">
      <div>
        <span class="eyebrow">Our story</span>
        <h2>Built around trust, not just transactions</h2>
        <p>Elistar Tech is a Mwanza-based electronics retailer supplying smartphones, audio equipment, smart devices and accessories to individuals and small businesses across the region. [ADD FOUNDING STORY / YEAR ESTABLISHED — replace this placeholder with a short paragraph on how and why the business started.]</p>
        <p>What hasn't changed since day one is our approach: every device is checked before it reaches a customer, every price quoted on WhatsApp is honored, and every warranty claim gets a real response from a real person.</p>
      </div>
      <div>
        <span class="eyebrow">Our mission</span>
        <h2>Connect to the world, without the guesswork</h2>
        <p>Our tagline — "Connect to the World" — reflects what we actually do: give people in Mwanza reliable access to the devices that keep them connected to work, family and opportunity, without the risk of counterfeit products or disappearing sellers.</p>
        <p>[ADD MISSION / VISION DETAIL — replace this placeholder with 2–3 sentences on long-term goals, e.g. expanding categories, opening a second location, or community initiatives.]</p>
      </div>
    </div>
  </section>

  <div class="trust-bar">
    <div class="container trust-grid">
      <div class="trust-item"><b>[ADD YEARS]+</b><span>Years in business</span></div>
      <div class="trust-item"><b>[ADD NUMBER]+</b><span>Customers served</span></div>
      <div class="trust-item"><b>[ADD NUMBER]+</b><span>Products in catalog</span></div>
      <div class="trust-item"><b>100%</b><span>Genuine, warrantied stock</span></div>
    </div>
  </div>

  <section class="section section-bone2">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Who we serve</span>
        <h2>Built for everyday buyers and small businesses</h2>
        <p>Whether you need one phone for personal use or several devices for your shop or office, we handle both with the same care.</p>
      </div>
      <div class="grid-3">
        <div class="card">
          <div class="icon-badge">👤</div>
          <h3>Individual customers</h3>
          <p>Everyday buyers looking for a genuine, fairly priced phone, earbuds or accessory — with support if something goes wrong.</p>
        </div>
        <div class="card">
          <div class="icon-badge">🏪</div>
          <h3>Small businesses</h3>
          <p>Shops and offices around Mwanza that need reliable devices and accessories in small bulk, delivered on schedule.</p>
        </div>
        <div class="card">
          <div class="icon-badge">🎓</div>
          <h3>Students &amp; young professionals</h3>
          <p>Budget-conscious buyers who want genuine tech at fair prices, with flexible ordering over WhatsApp.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">Our values</span>
        <h2>What guides how we operate</h2>
      </div>
      <div class="why-list">
        <div class="why-item"><div class="mark">1</div><div><h3>Authenticity first</h3><p>We only stock devices we can vouch for. If we're not confident it's genuine, we don't sell it.</p></div></div>
        <div class="why-item"><div class="mark">2</div><div><h3>Straight talk on price</h3><p>No inflated "was" prices or hidden charges — what's quoted on WhatsApp is what you pay.</p></div></div>
        <div class="why-item"><div class="mark">3</div><div><h3>Support after the sale</h3><p>Warranty claims and questions get answered by the same team you ordered from.</p></div></div>
      </div>
    </div>
  </section>

  <section class="section-tight">
    <div class="container">
      <div class="cta-band">
        <div>
          <h2>Have a question before you order?</h2>
          <p>Message us directly — we're happy to help you pick the right device.</p>
        </div>
        <a class="btn btn-gold" data-wa data-wa-msg="Hello Elistar Tech, I have a question about your products." href="#">Chat on WhatsApp</a>
      </div>
    </div>
  </section>
"""

page(
    "about.html",
    "About Us — Elistar Tech Mwanza",
    "Learn about Elistar Tech, a Mwanza-based retailer of genuine smartphones, audio gear, smart devices and accessories.",
    "about.html",
    about_body
)

# ============================================================ PRODUCTS
products_body = """
  <section class="section-tight shaft-bg" style="padding:44px 0 40px;">
    <div class="container">
      <span class="eyebrow">Full catalog</span>
      <h1 style="color:#fff; font-size:clamp(26px,3.6vw,40px); margin-bottom:6px;">Products</h1>
      <p style="color:rgba(247,245,239,0.72); margin:0;">Genuine smartphones, audio gear, smart devices, computers and accessories — all in stock or available to order.</p>
    </div>
  </section>

  <section class="section">
    <div class="container">
      <div class="filter-bar">
        <button class="filter-btn" data-filter="All">All</button>
        <button class="filter-btn" data-filter="Smartphones">Smartphones</button>
        <button class="filter-btn" data-filter="Audio">Audio</button>
        <button class="filter-btn" data-filter="Accessories">Accessories</button>
        <button class="filter-btn" data-filter="Smart Devices">Smart Devices</button>
        <button class="filter-btn" data-filter="Computers">Computers</button>
      </div>
      <div class="grid-4" id="product-grid"></div>
    </div>
  </section>

  <section class="section-tight section-bone2">
    <div class="container">
      <div class="cta-band" style="background:var(--ink);">
        <div>
          <h2 style="color:#fff;">Can't find what you're looking for?</h2>
          <p style="color:rgba(247,245,239,0.75);">Tell us the device or brand you want — we can often source it within a few days.</p>
        </div>
        <a class="btn btn-gold" data-wa data-wa-msg="Hello Elistar Tech, I'm looking for a product that's not listed on your website." href="#">Ask on WhatsApp</a>
      </div>
    </div>
  </section>
"""

page(
    "products.html",
    "Products — Smartphones, Audio, Accessories | Elistar Tech",
    "Browse Elistar Tech's full catalog of genuine smartphones, audio gear, smart devices, computers and accessories in Mwanza.",
    "products.html",
    products_body
)

# ============================================================ PRODUCT DETAIL
product_body = """
  <section class="section" style="padding-top:40px;">
    <div class="container">
      <p class="breadcrumb"><a href="index.html">Home</a> / <a href="products.html">Products</a> / Product</p>
      <div id="product-detail"></div>
    </div>
  </section>

  <section class="section section-bone2">
    <div class="container">
      <div class="section-head">
        <span class="eyebrow">You may also like</span>
        <h2>Related products</h2>
      </div>
      <div class="grid-4" id="related-products"></div>
    </div>
  </section>
"""

page(
    "product.html",
    "Product Details — Elistar Tech",
    "View specifications, pricing and warranty details for products from Elistar Tech, Mwanza.",
    "products.html",
    product_body
)

# ============================================================ FAQ
faq_items = [
    ("Are your products genuine / original?",
     "Yes. Every device we sell is sourced from verified suppliers and distributors. We do not knowingly stock counterfeit or refurbished-as-new items, and we can discuss sourcing on request."),
    ("How do I place an order?",
     "Message us on WhatsApp with the product name (or a link from our Products page) and your delivery location. We'll confirm availability, final price and delivery time before you pay anything."),
    ("What payment methods do you accept?",
     "We currently accept mobile money (M-Pesa, Tigo Pesa, Airtel Money) and cash on delivery/pickup. [ADD/CONFIRM bank transfer or card options if available.]"),
    ("Do you deliver outside Mwanza city?",
     "We deliver within Mwanza city, typically same day for in-stock items. For areas outside the city, message us and we'll confirm delivery time and cost. [ADD specific regions covered.]"),
    ("What warranty do products come with?",
     "Warranty length depends on the product category and is stated on each product's detail page (typically 6–12 months). Keep your receipt/WhatsApp order confirmation as proof of purchase."),
    ("Can I return or exchange a product?",
     "If a product arrives faulty or not as described, contact us within 48 hours of delivery with photos/video and we'll arrange a repair, replacement or refund per our Terms & Conditions. Change-of-mind returns are handled case by case."),
    ("Do you sell to shops or in bulk?",
     "Yes, we supply small businesses and shops around Mwanza. Message us with the quantities you need for a bulk quote."),
    ("Where is your shop located?",
     "[ADD PHYSICAL ADDRESS] in Mwanza. Message us on WhatsApp for directions or to confirm opening hours before visiting."),
]

faq_html = ""
for i, (q, a) in enumerate(faq_items):
    faq_html += f"""
        <div class="acc-item">
          <button class="acc-trigger" aria-expanded="false">
            <span>{q}</span><span class="plus">+</span>
          </button>
          <div class="acc-panel"><div class="acc-panel-inner"><p>{a}</p></div></div>
        </div>"""

faq_body = f"""
  <section class="section-tight shaft-bg" style="padding:44px 0 40px;">
    <div class="container">
      <span class="eyebrow">Support</span>
      <h1 style="color:#fff; font-size:clamp(26px,3.6vw,40px); margin-bottom:6px;">Frequently asked questions</h1>
      <p style="color:rgba(247,245,239,0.72); margin:0;">Answers to what customers ask most before ordering. Still unsure? Message us directly.</p>
    </div>
  </section>

  <section class="section">
    <div class="container" style="max-width:820px;">
      <div class="accordion">{faq_html}
      </div>
    </div>
  </section>

  <section class="section-tight section-bone2">
    <div class="container">
      <div class="cta-band">
        <div>
          <h2>Still have a question?</h2>
          <p>We reply fastest on WhatsApp — usually within a few hours during business hours.</p>
        </div>
        <a class="btn btn-gold" data-wa data-wa-msg="Hello Elistar Tech, I have a question that's not on your FAQ page." href="#">Ask on WhatsApp</a>
      </div>
    </div>
  </section>
"""

page(
    "faq.html",
    "FAQ — Elistar Tech",
    "Frequently asked questions about ordering, payment, delivery and warranty at Elistar Tech, Mwanza.",
    "faq.html",
    faq_body
)

# ============================================================ CONTACT
contact_body = """
  <section class="section-tight shaft-bg" style="padding:44px 0 40px;">
    <div class="container">
      <span class="eyebrow">Get in touch</span>
      <h1 style="color:#fff; font-size:clamp(26px,3.6vw,40px); margin-bottom:6px;">Contact Elistar Tech</h1>
      <p style="color:rgba(247,245,239,0.72); margin:0;">Fastest response is on WhatsApp. For anything else, use the form below or reach out directly.</p>
    </div>
  </section>

  <section class="section">
    <div class="container contact-grid">
      <div>
        <h2 style="font-size:20px;">Contact details</h2>
        <div class="contact-info-item">
          <div class="icon-badge">💬</div>
          <div><h3>WhatsApp</h3><p><a href="#" data-wa data-wa-msg="Hello Elistar Tech!" data-phone-text style="color:var(--green); font-weight:600;"></a></p></div>
        </div>
        <div class="contact-info-item">
          <div class="icon-badge">📞</div>
          <div><h3>Phone / Call</h3><p><a href="#" data-phone data-phone-text style="color:var(--green); font-weight:600;"></a></p></div>
        </div>
        <div class="contact-info-item">
          <div class="icon-badge">✉️</div>
          <div><h3>Email</h3><p><a href="#" data-email data-email-text style="color:var(--green); font-weight:600;"></a></p></div>
        </div>
        <div class="contact-info-item">
          <div class="icon-badge">📷</div>
          <div><h3>Instagram</h3><p><a href="#" data-ig style="color:var(--green); font-weight:600;">@elistartech</a></p></div>
        </div>
        <div class="contact-info-item">
          <div class="icon-badge">📍</div>
          <div><h3>Location</h3><p>[ADD PHYSICAL ADDRESS], Mwanza, Tanzania</p></div>
        </div>
        <div class="map-frame">
          <iframe src="https://www.google.com/maps?q=Mwanza,Tanzania&output=embed" width="100%" height="230" style="border:0; display:block;" loading="lazy" referrerpolicy="no-referrer-when-downgrade" title="Elistar Tech location map"></iframe>
        </div>
        <p style="font-size:12.5px; margin-top:8px;">Map shows Mwanza city center — update the query in the embed URL with your exact shop address.</p>
      </div>

      <div class="card" style="padding:32px;">
        <h2 style="font-size:20px;">Send us a message</h2>
        <p style="font-size:14px; margin-bottom:20px;">Fill this in and we'll open WhatsApp with your message ready to send.</p>
        <form id="contact-form" novalidate>
          <div class="field">
            <label for="cf-name">Full name *</label>
            <input type="text" id="cf-name" name="name" required>
            <span class="error">Please enter your name.</span>
          </div>
          <div class="field">
            <label for="cf-phone">Phone number *</label>
            <input type="tel" id="cf-phone" name="phone" placeholder="e.g. 0714 920 578" required>
            <span class="error">Please enter a valid phone number.</span>
          </div>
          <div class="field">
            <label for="cf-interest">I'm interested in</label>
            <select id="cf-interest" name="interest">
              <option value="">Select a category (optional)</option>
              <option>Smartphones</option>
              <option>Audio</option>
              <option>Accessories</option>
              <option>Smart Devices</option>
              <option>Computers</option>
              <option>Bulk / business order</option>
              <option>Something else</option>
            </select>
          </div>
          <div class="field">
            <label for="cf-message">Message *</label>
            <textarea id="cf-message" name="message" rows="4" required placeholder="Tell us what you're looking for..."></textarea>
            <span class="error">Please enter a message.</span>
          </div>
          <button type="submit" class="btn btn-primary btn-block">Send via WhatsApp</button>
          <p class="form-note" style="margin-top:10px;">By submitting, you agree to be contacted about your inquiry. We don't share your details with third parties.</p>
          <div id="form-status" class="form-status"></div>
        </form>
      </div>
    </div>
  </section>
"""

page(
    "contact.html",
    "Contact Us — Elistar Tech Mwanza",
    "Contact Elistar Tech in Mwanza via WhatsApp, phone, email or the contact form to order genuine phones and gadgets.",
    "contact.html",
    contact_body
)

# ============================================================ PRIVACY
privacy_body = """
  <section class="section" style="padding-top:56px;">
    <div class="container legal-content" style="max-width:780px;">
      <span class="eyebrow">Legal</span>
      <h1>Privacy Policy</h1>
      <p class="legal-updated">Last updated: [ADD DATE]</p>
      <p>Elistar Tech ("we", "us", "our") respects your privacy. This policy explains what information we collect when you use this website or contact us, and how we use it.</p>

      <h2>1. Information we collect</h2>
      <p>When you use our contact form, WhatsApp link, or place an order, we may collect your name, phone number, email address, delivery location, and details of the products you're interested in.</p>

      <h2>2. How we use your information</h2>
      <ul>
        <li>To respond to inquiries and process orders</li>
        <li>To arrange delivery or pickup</li>
        <li>To provide warranty or after-sales support</li>
        <li>To improve our products and service</li>
      </ul>

      <h2>3. Sharing of information</h2>
      <p>We do not sell your personal information. We may share limited details with delivery partners solely to fulfil an order, and where required by Tanzanian law or a lawful authority request.</p>

      <h2>4. WhatsApp &amp; third-party services</h2>
      <p>Messages sent via our WhatsApp link are subject to WhatsApp's own privacy policy. The contact form on this site does not store submissions on our servers — it opens WhatsApp with your message pre-filled for you to send.</p>

      <h2>5. Data retention</h2>
      <p>We retain order and contact information only as long as needed to fulfil your order, meet warranty obligations, and comply with applicable record-keeping requirements.</p>

      <h2>6. Your rights</h2>
      <p>You may ask us to correct or delete personal information we hold about you by contacting us using the details on our Contact page, subject to any legal retention requirements.</p>

      <h2>7. Changes to this policy</h2>
      <p>We may update this policy from time to time. Changes will be posted on this page with an updated date.</p>

      <h2>8. Contact us</h2>
      <p>Questions about this policy can be sent to <a href="#" data-email data-email-text style="color:var(--green); font-weight:600;"></a> or via WhatsApp.</p>
    </div>
  </section>
"""

page(
    "privacy.html",
    "Privacy Policy — Elistar Tech",
    "Read Elistar Tech's privacy policy covering how we collect and use your information.",
    "",
    privacy_body
)

# ============================================================ TERMS
terms_body = """
  <section class="section" style="padding-top:56px;">
    <div class="container legal-content" style="max-width:780px;">
      <span class="eyebrow">Legal</span>
      <h1>Terms &amp; Conditions</h1>
      <p class="legal-updated">Last updated: [ADD DATE]</p>
      <p>These terms govern your use of the Elistar Tech website and any purchase made from us. By ordering from Elistar Tech, you agree to the terms below.</p>

      <h2>1. Products &amp; pricing</h2>
      <p>Prices listed on this website are indicative and may change without notice. The price confirmed with you on WhatsApp at the time of order is the price payable. All prices are in Tanzanian Shillings (TSh) unless stated otherwise.</p>

      <h2>2. Orders</h2>
      <p>An order is confirmed once we acknowledge it via WhatsApp with final price, availability and delivery details. We reserve the right to decline or cancel an order if stock is unavailable, in which case any payment made will be refunded.</p>

      <h2>3. Payment</h2>
      <p>We accept mobile money and cash on delivery/pickup as stated on our Contact page. Full payment (or an agreed deposit) is required before dispatch unless otherwise agreed in writing.</p>

      <h2>4. Delivery</h2>
      <p>Delivery times quoted are estimates. We are not liable for delays caused by circumstances outside our control (e.g. weather, network, or courier delays). Risk in the product passes to you on delivery.</p>

      <h2>5. Warranty</h2>
      <p>Warranty periods are stated per product on its product page. Warranty covers manufacturing defects under normal use and does not cover physical damage, water damage, unauthorized repairs, or misuse.</p>

      <h2>6. Returns &amp; exchanges</h2>
      <p>Faulty or misdescribed items must be reported within 48 hours of delivery with supporting photos/video. Approved returns will be repaired, replaced, or refunded at our discretion. Products must be returned in their original condition with all accessories and packaging where applicable.</p>

      <h2>7. Limitation of liability</h2>
      <p>To the extent permitted by Tanzanian law, Elistar Tech's liability for any claim relating to a product is limited to the purchase price of that product.</p>

      <h2>8. Governing law</h2>
      <p>These terms are governed by the laws of the United Republic of Tanzania. Any disputes will be subject to the jurisdiction of the courts of Tanzania.</p>

      <h2>9. Contact</h2>
      <p>Questions about these terms can be sent to <a href="#" data-email data-email-text style="color:var(--green); font-weight:600;"></a> or via WhatsApp.</p>
    </div>
  </section>
"""

page(
    "terms.html",
    "Terms & Conditions — Elistar Tech",
    "Read the terms and conditions for ordering products from Elistar Tech, Mwanza.",
    "",
    terms_body
)

print("All pages generated.")
