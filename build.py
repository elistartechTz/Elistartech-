import os

ROOT = os.path.dirname(os.path.abspath(__file__))

def nav(active):
    items = [
        ("index.html", "Home"),
        ("about.html", "About"),
        ("products.html", "Products"),
        ("faq.html", "FAQ"),
        ("contact.html", "Contact"),
    ]
    links = []
    for href, label in items:
        cls = ' class="active"' if href == active else ""
        links.append(f'<a href="{href}"{cls}>{label}</a>')
    return "\n        ".join(links)

def header(active):
    return f"""  <header class="site-header">
    <div class="header-inner">
      <a href="index.html" class="brand">
        <img src="assets/logo.jpg" alt="Elistar Tech logo">
        <span class="brand-name">Elistar<span> Tech</span></span>
      </a>
      <nav class="main-nav" aria-label="Primary">
        {nav(active)}
      </nav>
      <div class="header-actions">
        <a class="btn btn-gold btn-sm" data-wa data-wa-msg="Hello Elistar Tech, I'd like to know more about your products." href="#">Order on WhatsApp</a>
      </div>
      <button class="hamburger" aria-label="Open menu" aria-expanded="false">
        <span></span><span></span><span></span>
      </button>
    </div>
    <nav class="mobile-nav" aria-label="Mobile">
      {nav(active)}
      <a class="btn btn-gold" data-wa data-wa-msg="Hello Elistar Tech, I'd like to know more about your products." href="#">Order on WhatsApp</a>
    </nav>
  </header>
"""

FOOTER = """  <footer class="site-footer">
    <div class="container">
      <div class="footer-grid">
        <div class="footer-brand">
          <div class="brand-name">Elistar<span style="color:var(--gold);"> Tech</span></div>
          <p>Genuine phones, gadgets and accessories in Mwanza — order on WhatsApp and get fast, reliable delivery across the city.</p>
          <div class="footer-social">
            <a href="#" data-ig aria-label="Instagram">IG</a>
            <a href="#" data-wa data-wa-msg="Hello Elistar Tech!" aria-label="WhatsApp">WA</a>
            <a href="#" data-phone aria-label="Call Elistar Tech">☎</a>
          </div>
        </div>
        <div class="footer-col">
          <h4>Explore</h4>
          <a href="index.html">Home</a>
          <a href="about.html">About Us</a>
          <a href="products.html">Products</a>
          <a href="faq.html">FAQ</a>
          <a href="contact.html">Contact</a>
        </div>
        <div class="footer-col">
          <h4>Categories</h4>
          <a href="products.html?category=Smartphones">Smartphones</a>
          <a href="products.html?category=Audio">Audio</a>
          <a href="products.html?category=Accessories">Accessories</a>
          <a href="products.html?category=Smart%20Devices">Smart Devices</a>
          <a href="products.html?category=Computers">Computers</a>
        </div>
        <div class="footer-col">
          <h4>Contact</h4>
          <a href="#" data-phone data-phone-text>+255 714 920 578</a>
          <a href="#" data-wa data-wa-msg="Hello Elistar Tech!">WhatsApp us</a>
          <a href="#" data-email data-email-text>info@elistartech.co.tz</a>
          <a href="#" data-ig>@elistartech</a>
          <a href="#" style="pointer-events:none; opacity:.7;">Mwanza, Tanzania</a>
        </div>
      </div>
      <div class="footer-bottom">
        <span>© 2026 Elistar Tech. All rights reserved.</span>
        <div>
          <a href="privacy.html">Privacy Policy</a> &nbsp;·&nbsp; <a href="terms.html">Terms &amp; Conditions</a>
        </div>
      </div>
    </div>
  </footer>

  <a href="#" class="wa-float" data-wa data-wa-msg="Hello Elistar Tech, I have a question." aria-label="Chat on WhatsApp">
    <span aria-hidden="true">&#9993;</span>
  </a>

  <script src="js/products.js"></script>
  <script src="js/main.js"></script>
</body>
</html>
"""

def page(filename, title, description, active, body, extra_head=""):
    html = f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{title}</title>
<meta name="description" content="{description}">
<meta name="robots" content="index, follow">
<link rel="canonical" href="https://www.elistartech.co.tz/{filename}">
<meta property="og:type" content="website">
<meta property="og:title" content="{title}">
<meta property="og:description" content="{description}">
<meta property="og:image" content="assets/logo.jpg">
<meta property="og:locale" content="en_TZ">
<meta name="theme-color" content="#0F1613">
<link rel="icon" href="assets/logo.jpg">
<link rel="stylesheet" href="css/style.css">
{extra_head}</head>
<body>
{header(active)}
{body}
{FOOTER}"""
    with open(os.path.join(ROOT, filename), "w", encoding="utf-8") as f:
        f.write(html)
    print("wrote", filename)
