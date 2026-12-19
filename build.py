#!/usr/bin/env python3
"""Build the Playas Club Music Group site (v1) into ~/workspace/playas-club-site/.

Pages: index, clay-james, a-pimp-named-sweet-tooth, quisha, store,
plus sitemap.xml and robots.txt. Design system copied from the
DatsJustice site Rock approved: dark, red #d21f3c, gold #c9a24b.
"""
import io, os, re, subprocess, json

BASE = "https://playas-club-music.rocklanone.workers.dev"
OUT = "/home/hatch/workspace/playas-club-site"

CSS = """
  :root{
    color-scheme: dark;
    --bg:#080507; --bg2:#100a0c; --panel:#150d10; --panel2:#1b1114;
    --ink:#f5f0ea; --muted:#c9bcb4; --faint:#9a8b84;
    --red:#d21f3c; --red-deep:#7a1224; --burgundy:#4a0e1a;
    --gold:#c9a24b; --gold-soft:#e3c98a;
    --line:rgba(245,240,234,.14); --line-gold:rgba(201,162,75,.45);
    --max:1180px;
  }
  *{box-sizing:border-box}
  html{scroll-behavior:smooth}
  body{margin:0;background:var(--bg);color:var(--ink);font-family:"Archivo",system-ui,sans-serif;font-size:16.5px;line-height:1.65;-webkit-font-smoothing:antialiased}
  img{display:block;max-width:100%}
  a{color:inherit}
  button,[role="button"],select,summary,input:not([type="checkbox"],[type="radio"]){min-height:2.25rem}
  .wrap{max-width:var(--max);margin:0 auto;padding:0 20px}
  h1,h2,h3{font-family:"Bebas Neue",sans-serif;font-weight:400;letter-spacing:.02em;line-height:.95;margin:0}
  .kicker{font-size:.78rem;font-weight:700;letter-spacing:.32em;text-transform:uppercase;color:var(--gold);margin:0 0 14px}
  .section{padding:84px 0}
  .section-head{margin-bottom:38px}
  .section-head h2{font-size:clamp(2.6rem,6vw,4.2rem)}
  .section-head p.lede{color:var(--muted);margin:14px 0 0;font-size:1.05rem}
  p{text-align:justify}
  .hero p,.foot-lines p{text-align:left}
  header.site{position:sticky;top:0;z-index:50;background:rgba(8,5,7,.9);backdrop-filter:blur(10px);border-bottom:1px solid var(--line)}
  .nav{display:flex;align-items:center;gap:18px;max-width:var(--max);margin:0 auto;padding:10px 20px}
  .brand{font-family:"Bebas Neue",sans-serif;font-size:1.55rem;letter-spacing:.08em;text-decoration:none;white-space:nowrap}
  .brand span{color:var(--red)}
  nav.links{display:flex;gap:4px;margin-left:auto;flex-wrap:wrap;justify-content:flex-end}
  nav.links a{text-decoration:none;font-size:.82rem;font-weight:600;letter-spacing:.14em;text-transform:uppercase;color:var(--muted);padding:10px 11px;min-height:36px;display:inline-flex;align-items:center}
  nav.links a:hover{color:var(--gold-soft)}
  .hero{position:relative;overflow:hidden;background:#000}
  .hero-grid{display:grid;grid-template-columns:1.05fr .95fr;max-width:var(--max);margin:0 auto;min-height:calc(100svh - 57px)}
  .hero-copy{padding:64px 20px 56px 20px;display:flex;flex-direction:column;justify-content:center}
  .hero-copy .over{font-size:.8rem;font-weight:700;letter-spacing:.34em;text-transform:uppercase;color:var(--gold);margin:0 0 10px}
  .hero h1{font-size:clamp(2.4rem,7.5vw,5.6rem);line-height:.95}
  .hero h1 .thin{color:transparent;-webkit-text-stroke:1.5px var(--ink)}
  .hero .tag-line{font-family:"Bebas Neue",sans-serif;font-size:clamp(1.5rem,3.4vw,2.3rem);letter-spacing:.06em;color:var(--gold-soft);margin:18px 0 4px}
  .hero .soon{color:var(--muted);font-size:1.05rem;margin:0 0 26px}
  .hero-photo{position:relative;min-height:420px;background:#000}
  .hero-photo img{position:absolute;inset:0;width:100%;height:100%}
  .hero-photo img.hero-bg{object-fit:cover;filter:blur(28px) brightness(.5);transform:scale(1.15)}
  .hero-photo img.hero-fg{object-fit:contain}
  .btnrow{display:flex;gap:12px;flex-wrap:wrap}
  .btn{display:inline-flex;align-items:center;justify-content:center;min-height:48px;padding:12px 24px;text-decoration:none;font-weight:700;font-size:.92rem;letter-spacing:.08em;text-transform:uppercase;border:1px solid transparent;cursor:pointer}
  .btn-red{background:var(--red);color:#fff}
  .btn-red:hover{background:#b51630}
  .btn-ghost{background:transparent;color:var(--ink);border-color:var(--line-gold)}
  .btn-ghost:hover{border-color:var(--gold);color:var(--gold-soft)}
  .big-quote{font-family:"Cormorant Garamond",serif;font-style:italic;font-size:clamp(1.45rem,3.2vw,2.05rem);line-height:1.4;color:var(--ink);border-left:3px solid var(--red);padding:6px 0 6px 26px;margin:36px 0 8px;text-align:justify}
  .big-quote + .attrib{color:var(--gold);font-size:.85rem;letter-spacing:.2em;text-transform:uppercase;font-weight:700;margin:0 0 10px 29px}
  .artist-grid{display:grid;grid-template-columns:repeat(3,1fr);gap:22px 18px;margin-top:34px}
  .acard{background:var(--panel);border:1px solid var(--line)}
  .acard img{width:100%;aspect-ratio:1100/1425;object-fit:cover;background:#000}
  .acard .txt{padding:22px 22px 24px}
  .acard h3{font-size:2.1rem;margin-bottom:4px}
  .acard .role{color:var(--gold);font-weight:700;font-size:.82rem;letter-spacing:.18em;text-transform:uppercase;margin:0 0 10px}
  .acard p{color:var(--muted);margin:0 0 14px;font-size:.97rem}
  .listen-link{font-weight:700;font-size:.85rem;letter-spacing:.12em;text-transform:uppercase;color:var(--gold-soft);text-decoration:none;border-bottom:1px solid var(--red);padding-bottom:2px}
  .listen-link:hover{color:#fff}
  .about-grid{display:grid;grid-template-columns:.9fr 1.1fr;gap:36px;align-items:start}
  .about-grid figure{margin:0}
  .about-grid figure img{width:100%}
  .about-grid figcaption{color:var(--faint);font-size:.85rem;margin-top:10px}
  .about-copy p{color:var(--muted);margin:0 0 16px;font-size:1.03rem}
  .about-copy p b,.about-copy p strong{color:var(--ink)}
  .about-copy h3{font-size:2rem;color:var(--gold-soft);margin:28px 0 10px}
  .about-copy .pull{font-family:"Cormorant Garamond",serif;font-style:italic;font-size:1.6rem;line-height:1.35;color:var(--ink);margin:24px 0;padding-left:22px;border-left:3px solid var(--gold)}
  .pillars{display:grid;grid-template-columns:repeat(3,1fr);gap:16px;margin-top:44px}
  .pillar{background:var(--panel);border:1px solid var(--line);padding:30px 26px 26px}
  .pillar h3{font-size:2.4rem}
  .pillar .num{font-family:"Bebas Neue",sans-serif;color:var(--red);font-size:1rem;letter-spacing:.3em}
  .pillar p{color:var(--muted);margin:10px 0 0}
  .magpages{display:grid;gap:26px;max-width:860px;margin:0 auto}
  .magpages img{width:100%;height:auto;display:block;border:1px solid var(--line);background:#0d0d0f}
  .photogrid{display:grid;grid-template-columns:repeat(3,1fr);gap:18px}
  .photogrid img{width:100%;aspect-ratio:1100/1425;object-fit:cover}
  .store-grid{display:grid;grid-template-columns:1fr 1fr;gap:22px}
  .store-card{background:var(--panel);border:1px solid var(--line);padding:34px 30px}
  .store-card img{width:100%;display:block;margin:0 0 20px}
  .store-card h3{font-size:2.6rem;margin-bottom:8px}
  .store-card .tagline{color:var(--gold);font-weight:700;font-size:.85rem;letter-spacing:.18em;text-transform:uppercase;margin:0 0 14px}
  .store-card p{color:var(--muted);margin:0 0 14px}
  .soon-badge{display:inline-block;font-size:.72rem;font-weight:700;letter-spacing:.22em;text-transform:uppercase;color:var(--gold);border:1px solid var(--line-gold);padding:5px 10px;margin-bottom:14px}
  footer.site{border-top:1px solid var(--line);padding:44px 0 54px;background:#050304}
  .foot-grid{display:flex;gap:34px;align-items:center;flex-wrap:wrap}
  .foot-lines{color:var(--muted);font-size:.95rem}
  .foot-lines p{margin:0 0 4px}
  .foot-lines .fname{font-family:"Bebas Neue",sans-serif;font-size:1.5rem;color:var(--ink);letter-spacing:.06em}
  .socials{display:flex;gap:12px;flex-wrap:wrap;margin-top:16px}
  .socials a{display:inline-block;padding:9px 16px;border:1px solid var(--line);color:var(--ink);text-decoration:none;font-weight:600;letter-spacing:.02em}
  .socials a:hover{border-color:var(--gold-soft);color:var(--gold-soft)}
  .bk-form{margin-top:30px;background:var(--panel);border:1px solid var(--line);border-radius:14px;padding:28px}
  .bk-field{margin-bottom:18px}
  .bk-field label{display:block;font-weight:700;font-size:.95rem;margin-bottom:7px}
  .bk-field label .req{color:var(--red)}
  .bk-field input,.bk-field textarea{width:100%;padding:13px 15px;border:1px solid var(--line);border-radius:10px;background:var(--bg2);color:var(--ink);font:inherit;font-size:1rem}
  .bk-field textarea{min-height:120px;resize:vertical}
  .bk-field input:focus,.bk-field textarea:focus{outline:2px solid var(--red);outline-offset:1px}
  .bk-pills{display:flex;flex-wrap:wrap;gap:10px}
  .bk-pill{position:relative;display:inline-block}
  .bk-pill input{position:absolute;opacity:0;inset:0;cursor:pointer;margin:0}
  .bk-pill span{display:inline-block;padding:11px 18px;border:1px solid var(--line);border-radius:999px;background:var(--bg2);font-weight:600;cursor:pointer}
  .bk-pill input:checked+span{background:var(--red);color:#fff;border-color:var(--red)}
  .bk-pill input:focus-visible+span{outline:2px solid var(--gold);outline-offset:1px}
  .bk-flabel{display:block;font-weight:700;font-size:.95rem;margin-bottom:7px}
  .bk-flabel .req{color:var(--red)}
  #bk-error{display:none;background:#3a0d14;color:#ffb3ba;border:1px solid var(--red-deep);border-radius:10px;padding:13px 16px;margin-bottom:18px}
  #bk-thanks{display:none}
  @media (max-width:900px){
    .hero-grid{grid-template-columns:1fr;min-height:0}
    .hero-photo{min-height:0;height:52svh;order:-1}
    .hero-copy{padding:38px 20px 44px}
    .artist-grid,.pillars,.store-grid,.photogrid{grid-template-columns:1fr}
    .about-grid{grid-template-columns:1fr}
    .section{padding:60px 0}
    .nav{flex-wrap:wrap;gap:6px 12px;padding:10px 16px}
    nav.links{margin-left:0;width:100%;display:grid;grid-template-columns:repeat(5,1fr);gap:2px}
    nav.links a{justify-content:center;padding:8px 4px;font-size:.72rem;min-height:38px}
  }
  @media (prefers-reduced-motion:reduce){html{scroll-behavior:auto}}
"""

NAV = """<header class="site">
  <div class="nav">
    <a class="brand" href="/">PLAYAS <span>CLUB</span></a>
    <nav class="links" aria-label="Site sections">
      <a href="/">Home</a>
      <a href="clay-james">Clay James</a>
      <a href="a-pimp-named-sweet-tooth">Sweet Tooth</a>
      <a href="quisha">Quisha</a>
      <a href="store">Store</a>
      <a href="contact">Contact</a>
    </nav>
  </div>
</header>"""

def page(title, desc, slug, og_img, body, extra_head=""):
    url = BASE + "/" if slug in ("", "index.html") else BASE + "/" + slug.replace(".html", "")
    ld = json.dumps({"@context": "https://schema.org", "@type": "MusicGroup",
        "name": "Playas Club Music Group", "url": BASE + "/",
        "image": BASE + "/img/playas-club-og-image.jpg",
        "genre": ["Hip-Hop", "R&B"],
        "sameAs": ["https://www.rocklanone.com", "https://www.instagram.com/pimpsweettooth"]})
    return f"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8" />
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover" />
<meta name="color-scheme" content="dark" />
<meta name="description" content="{desc}" />
<link rel="icon" href="data:," />
<title>{title}</title>
<script async src="https://www.googletagmanager.com/gtag/js?id=G-VD01F7YCJM"></script>
<script>
  window.dataLayer = window.dataLayer || [];
  function gtag(){{dataLayer.push(arguments);}}
  gtag('js', new Date());
  gtag('config', 'G-VD01F7YCJM');
</script>
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Bebas+Neue&family=Archivo:ital,wght@0,400;0,500;0,600;0,700;1,400&family=Cormorant+Garamond:ital,wght@1,500;1,600&display=swap" rel="stylesheet" />
<style>{CSS}</style>
<link rel="canonical" href="{url}" />
<meta name="robots" content="index, follow" />
<meta property="og:type" content="website" />
<meta property="og:site_name" content="Playas Club Music Group" />
<meta property="og:title" content="{title}" />
<meta property="og:description" content="{desc}" />
<meta property="og:url" content="{url}" />
<meta property="og:image" content="{BASE}/img/{og_img}" />
<meta name="twitter:card" content="summary_large_image" />
<meta name="twitter:title" content="{title}" />
<meta name="twitter:description" content="{desc}" />
<meta name="twitter:image" content="{BASE}/img/{og_img}" />
<script type="application/ld+json">{ld}</script>
{extra_head}</head>
<body>
{NAV}
<main id="top">
{body}
</main>
<footer class="site">
  <div class="wrap foot-grid">
    <div class="foot-lines">
      <p class="fname">&copy; 2026 Playas Club Music Group</p>
      <p>Marketing and Booking: RockLan One</p>
      <p>For bookings, press, and business inquiries: <a href="mailto:Info@RockLanOne.com">Info@RockLanOne.com</a></p>
    </div>
  </div>
</footer>
<script src="https://challenges.cloudflare.com/turnstile/v0/api.js" async defer></script>
</body>
</html>
"""

def booking_form(artist, subject):
    return f"""
  <section class="section" id="booking" style="background:linear-gradient(180deg,var(--bg),var(--burgundy) 220%)">
    <div class="wrap">
      <p class="kicker">Booking &amp; Management</p>
      <h2 style="font-size:clamp(2.6rem,6vw,4.2rem)">Book {artist}</h2>
      <p style="color:var(--muted)">For bookings, features, press, and business inquiries, contact RockLan One.</p>
      <div class="bk-form">
        <div id="bk-error">Something went wrong sending your inquiry. Please check your connection and try again.</div>
        <form id="booking-form" novalidate>
          <div class="bk-field"><label for="bk-name">Your Name <span class="req">*</span></label><input type="text" id="bk-name" name="Name" required></div>
          <div class="bk-field"><label for="bk-email">Email Address <span class="req">*</span></label><input type="email" id="bk-email" name="Email Address" required></div>
          <div class="bk-field"><label for="bk-phone">Phone Number <span class="req">*</span></label><input type="tel" id="bk-phone" name="Phone Number" required></div>
          <div class="bk-field"><span class="bk-flabel">Booking Type <span class="req">*</span></span>
            <div class="bk-pills">
              <label class="bk-pill"><input type="radio" name="Booking Type" value="Performance" required><span>Performance</span></label>
              <label class="bk-pill"><input type="radio" name="Booking Type" value="Feature"><span>Feature</span></label>
              <label class="bk-pill"><input type="radio" name="Booking Type" value="Interview"><span>Interview</span></label>
              <label class="bk-pill"><input type="radio" name="Booking Type" value="Appearance"><span>Appearance</span></label>
              <label class="bk-pill"><input type="radio" name="Booking Type" value="Other"><span>Other</span></label>
            </div>
          </div>
          <div class="bk-field"><label for="bk-date">Event Date <span class="req">*</span></label><input type="date" id="bk-date" name="Event Date" required></div>
          <div class="bk-field"><label for="bk-loc">Event Location (City, State) <span class="req">*</span></label><input type="text" id="bk-loc" name="Event Location" required></div>
          <div class="bk-field"><label for="bk-venue">Venue <span class="req">*</span></label><input type="text" id="bk-venue" name="Venue" required></div>
          <div class="bk-field"><label for="bk-budget">Budget <span class="req">*</span></label><input type="text" id="bk-budget" name="Budget" required></div>
          <div class="bk-field"><label for="bk-details">Event Details <span class="req">*</span></label><textarea id="bk-details" name="Event Details" required></textarea></div>
          <input type="text" name="_honey" style="display:none" tabindex="-1" autocomplete="off">
          <div class="cf-turnstile" data-sitekey="0x4AAAAAAGmgC8GQ9H78-NOM" style="margin:16px 0"></div>
          <button class="btn btn-red" type="submit" id="bk-submit">Send Booking Inquiry</button>
        </form>
        <div id="bk-thanks">
          <h3>Thank You</h3>
          <p>Your booking inquiry has been received. RockLan One will follow up with the next steps.</p>
        </div>
      </div>
    </div>
  </section>
<script>
document.getElementById('booking-form').addEventListener('submit', function (e) {{
  e.preventDefault();
  var form = e.target;
  if (!form.checkValidity()) {{ form.reportValidity(); return; }}
  var btn = document.getElementById('bk-submit');
  btn.disabled = true; btn.textContent = 'Sending...';
  var data = {{}};
  new FormData(form).forEach(function (v, k) {{ data[k] = v; }});
  data._subject = '{subject}';
  data._template = 'table';
  function sendForm() {{
    var fd = new FormData();
    Object.keys(data).forEach(function (k) {{ fd.append(k, data[k]); }});
    return fetch('https://rocklan-forms.rocklanone.workers.dev/', {{
      method: 'POST',
      body: fd,
      headers: {{ 'Accept': 'application/json' }}
    }}).then(function (r) {{
      if (!r.ok) {{ throw new Error('send failed'); }}
      return r.json();
    }}).then(function (j) {{
      if (String(j.success) !== 'true') {{ throw new Error('send failed'); }}
    }}).catch(function () {{
      throw new Error('send failed');
    }});
  }}
  sendForm().then(function () {{
    form.style.display = 'none';
    document.getElementById('bk-thanks').style.display = 'block';
    window.scrollTo({{ top: 0, behavior: 'smooth' }});
  }}).catch(function () {{
    document.getElementById('bk-error').style.display = 'block';
    btn.disabled = false; btn.textContent = 'Send Booking Inquiry';
  }});
}});
</script>"""


def booking_cta(artist, href, ig_handle, ig_url):
    return f"""
  <section class="section" id="booking" style="background:linear-gradient(180deg,var(--bg),var(--burgundy) 220%)">
    <div class="wrap">
      <p class="kicker">Booking &amp; Management</p>
      <h2 style="font-size:clamp(2.6rem,6vw,4.2rem)">Book {artist}</h2>
      <p style="color:var(--muted)">For bookings, features, press, and business inquiries, contact RockLan One.</p>
      <div class="btnrow" style="margin-top:22px">
        <a class="btn btn-red" href="{href}">Book {artist}</a>
        <a class="btn btn-ghost" href="{ig_url}" target="_blank" rel="noopener">Instagram: {ig_handle}</a>
      </div>
    </div>
  </section>"""

# ---------------- Pages ----------------

INDEX_BODY = """
  <section class="hero">
    <div class="hero-grid">
      <div class="hero-copy">
        <h1>PLAYAS <span class="thin">CLUB</span><br>MUSIC GROUP</h1>
        <p class="tag-line">Creativity. Independence. The Next Generation.</p>
        <p class="soon">Home of Clay James, A Pimp Named Sweet Tooth, and Quisha. Founded in Atlanta, built on ownership, and moving the culture forward, one record at a time.</p>
        <div class="btnrow">
          <a class="btn btn-red" href="#artists">Meet The Artists</a>
          <a class="btn btn-ghost" href="store">Visit The Store</a>
        </div>
      </div>
      <div class="hero-photo">
        <img class="hero-bg" src="img/playas-club-clay-seated.jpg" alt="" aria-hidden="true" />
        <img class="hero-fg" src="img/playas-club-clay-seated.jpg" alt="Clay James seated in a navy suit, co-founder of Playas Club Music Group" />
      </div>
    </div>
  </section>

  <section class="section" id="about">
    <div class="wrap">
      <div class="section-head">
        <p class="kicker">About The Group</p>
        <h2>Built On <span style="color:var(--red)">Ownership</span></h2>
      </div>
      <div class="about-grid">
        <figure>
          <img src="img/playas-club-quisha-full.jpg" alt="Quisha in a white lace outfit with a gold headdress, from her RockLan One Magazine editorial" />
          <figcaption>Quisha, from her RockLan One Magazine editorial. Photography by Azu Studios.</figcaption>
        </figure>
        <div class="about-copy">
          <p>Playas Club Music Group was established by <strong>Clay James</strong> and <strong>A Pimp Named Sweet Tooth</strong>, as a platform for creativity, independence, and the next generation of music.</p>
          <p>What began as a small, self-funded collective of creatives has quickly evolved into a full-service ecosystem offering artist development, brand strategy, content production, and digital distribution. Under Clay's leadership, the group has partnered with producers, videographers, publicists, and marketing professionals to provide a one-stop shop for independent success.</p>
          <p>The roster now runs three deep: Clay James, the Southern Playa blueprint; A Pimp Named Sweet Tooth, the smooth-talking original; and <strong>Quisha</strong>, the Hookah Queen turning life into anthems.</p>
          <blockquote class="big-quote">We give artists the knowledge, resources, and leverage they need to build empires, protect their rights, and create generational wealth.</blockquote>
          <p class="attrib">Clay James, Founder, Playas Club Music Group</p>
          <p>Beyond music, the founders have expanded the brand into fashion with their streetwear clothing line, <strong>Playas Only! Clothing Co.</strong>, and the <strong>YO! NUPE</strong> line, further establishing their presence as artists, executives, and businessmen. Quisha carries her own merch line, <strong>Qui Qui Yo Fav Tete</strong>, with the Third Eye Hockey jersey, the Lemonytitts tank, and more. All three lines live in the store.</p>
        </div>
      </div>
    </div>
  </section>

  <section class="section" id="artists" style="background:var(--bg2);border-top:1px solid var(--line);border-bottom:1px solid var(--line)">
    <div class="wrap">
      <div class="section-head">
        <p class="kicker">The Roster</p>
        <h2>The Artists</h2>
        <p class="lede">Three artists, three lanes, one movement. Each artist has their own page, their own story, and their own booking page.</p>
      </div>
      <div class="artist-grid">
        <article class="acard">
          <img src="img/playas-club-clay-portrait.jpg" alt="Clay James reaching toward the camera in a navy suit and hat" />
          <div class="txt">
            <h3>Clay James</h3>
            <p class="role">Co-Founder, Playas Club Music Group</p>
            <p>Savannah raised, Atlanta made. Kappa Alpha Psi. Co-signed by Big Boi and Snoop Dogg. Nupeology, Chapter 1, out now.</p>
            <a class="listen-link" href="clay-james">View Clay James</a>
          </div>
        </article>
        <article class="acard">
          <img src="img/playas-club-sweet-tooth.jpg" alt="A Pimp Named Sweet Tooth in a floral suit with an orange paisley tie" />
          <div class="txt">
            <h3>A Pimp Named Sweet Tooth</h3>
            <p class="role">Co-Founder, Playas Club Music Group</p>
            <p>A Pimp Named Sweet Tooth. First deal at 14, toured with Snoop Dogg. Pimp Juice and Sweet Sauce on the way.</p>
            <a class="listen-link" href="a-pimp-named-sweet-tooth">View Sweet Tooth</a>
          </div>
        </article>
        <article class="acard">
          <img src="img/playas-club-quisha-portrait.jpg" alt="Quisha, close up portrait in a white lace outfit with a gold beaded headdress" />
          <div class="txt">
            <h3>Quisha</h3>
            <p class="role">The Hookah Queen</p>
            <p>Atlanta raised her. Arnold Palmer, Heroic, and Mosh Pit. Her upcoming project, Metamorphosis, is on the way.</p>
            <a class="listen-link" href="quisha">View Quisha</a>
          </div>
        </article>
      </div>
    </div>
  </section>

  <section class="section" id="duo">
    <div class="wrap">
      <div class="section-head">
        <p class="kicker">Southern Playas</p>
        <h2>Two Playas, <span style="color:var(--red)">One Sound</span></h2>
      </div>
      <div class="about-copy">
        <p>Clay James and A Pimp Named Sweet Tooth share a musical connection as <strong>Southern Playas</strong>, a rap duo bringing together the talents and chemistry of Clay James and Sweet Tooth. The two connected through their mutual friend and manager Imari Curtis, instantly recognizing their shared love for soulful Southern production and storytelling.</p>
        <p>Their breakthrough single, <strong>Front 2 Back</strong>, solidified their chemistry, exploding on Pandora's The Sauce and Southern Hip-Hop playlists and accumulating over 8 million streams. The record became an anthem for independence and Southern excellence, drawing comparisons to the golden age of Atlanta rap.</p>
        <p class="pull">Balancing Clay's suave, reflective storytelling with Sweet Tooth's sharp, witty delivery, Southern Playas fuses live instrumentation, pimp-inspired aesthetics, and conscious lyricism into one sound.</p>
      </div>
      <div class="pillars">
        <div class="pillar"><p class="num">01</p><h3>Clay James</h3><p>Nupeology, Chapter 1. Six tracks of Southern greatness and fraternity pride, produced by Black Metaphor, Saucelord Rich, DJ Iceberg, RE, and JJR.</p></div>
        <div class="pillar"><p class="num">02</p><h3>Sweet Tooth</h3><p>Pimp Juice and Sweet Sauce, two highly anticipated projects on the horizon, carrying the flavor forward.</p></div>
        <div class="pillar"><p class="num">03</p><h3>Quisha</h3><p>Arnold Palmer, Heroic, and Mosh Pit. Her upcoming project Metamorphosis is her most vulnerable body of work to date.</p></div>
      </div>
    </div>
  </section>

  <section class="section" id="store-preview" style="background:var(--bg2);border-top:1px solid var(--line)">
    <div class="wrap">
      <div class="section-head">
        <p class="kicker">The Store</p>
        <h2>Playas Club <span style="color:var(--red)">Merch</span></h2>
        <p class="lede">Three collections from the Playas Club MG family: NUPEOLOGY, PLAYAS CLUB, and QUISHA. The store is a showcase for now, with no ordering yet.</p>
      </div>
      <div class="store-grid">
        <div class="store-card">
          <h3>NUPEOLOGY Collection</h3>
          <p class="tagline">YO! NUPE</p>
          <p>Clay James's Kappa Alpha Psi inspired line: the YO! NUPE satin bomber jackets in red and black, the Nupe-Lanta trucker hat, hoodies, crewnecks, tees, and the Nupelanta baseball shirt.</p>
          <a class="listen-link" href="nupeology-collection">View The Collection</a>
        </div>
        <div class="store-card">
          <h3>PLAYAS CLUB Collection</h3>
          <p class="tagline">Playas Only! Clothing Co.</p>
          <p>The streetwear line from Clay James and A Pimp Named Sweet Tooth: the red and tan zip jacket and the trucker hats in every colorway, worn by Sweet Tooth himself.</p>
          <a class="listen-link" href="playas-club-collection">View The Collection</a>
        </div>
        <div class="store-card">
          <h3>QUISHA Collection</h3>
          <p class="tagline">Qui Qui Yo Fav Tete</p>
          <p>Quisha's own merch: the Third Eye Hockey jersey in pink and white, the Lemonytitts tank, Eye Win Again sweats, the Queens and Kings tees, and Third Eye slides.</p>
          <a class="listen-link" href="quisha-collection">View The Collection</a>
        </div>
      </div>
    </div></section>
"""

CLAY_BODY = """
  <section class="hero">
    <div class="hero-grid">
      <div class="hero-copy">
        <p class="over">Playas Club Music Group &middot; Co-Founder</p>
        <h1>CLAY <span class="thin">JAMES</span></h1>
        <p class="tag-line">The Southern Playa Blueprint</p>
        <p class="soon">Southern hip-hop artist, entrepreneur, and proud member of Kappa Alpha Psi Fraternity. Founder of Playas Club Music Group.</p>
        <div class="btnrow">
          <a class="btn btn-red" href="clay-james-booking">Book Clay James</a>
          <a class="btn btn-ghost" href="https://open.spotify.com/search/Clay%20James" target="_blank" rel="noopener">Search On Spotify</a>
        </div>
      </div>
      <div class="hero-photo">
        <img class="hero-bg" src="img/playas-club-clay-portrait.jpg" alt="" aria-hidden="true" />
        <img class="hero-fg" src="img/playas-club-clay-portrait.jpg" alt="Clay James reaching toward the camera in a navy suit and hat" />
      </div>
    </div>
  </section>

  <section class="section" id="bio">
    <div class="wrap">
      <div class="section-head">
        <p class="kicker">RockLan One Editorial</p>
        <h2>From Savannah To <span style="color:var(--red)">The World</span></h2>
      </div>
      <div class="about-grid">
        <figure>
          <img src="img/playas-club-clay-standing.jpg" alt="Clay James standing in a navy suit with a floral lapel, against a light background" />
          <figcaption>Clay James. Photography by Azu Studios.</figcaption>
        </figure>
        <div class="about-copy">
          <p>Clay James is a Southern hip-hop artist, entrepreneur, and proud member of Kappa Alpha Psi Fraternity who has built a reputation for blending authenticity, lyrical storytelling, and unapologetic Southern pride. Born in Atlanta and raised on the westside of Savannah, Georgia, his journey began not with a microphone, but with a basketball. After a string of personal hardships, his mother sent him back to Atlanta for a fresh start, a move that would set the stage for his evolution from athlete to artist.</p>
          <p>At Georgia State University, his charisma, style, and leadership made him a standout figure in student life and Greek culture. A fraternity brother, Imari Curtis, encouraged him to step into the studio, and from the moment he touched the mic, something clicked. Mixtapes on DatPiff and a record-breaking seven-week undefeated streak on Hot 107.9's Battle Grounds positioned him as one of Atlanta's most promising new voices.</p>
          <h3>Co-Signs From Legends: Big Boi &amp; Snoop Dogg</h3>
          <p>Big Boi of OutKast personally invited Clay into the legendary Stankonia Studios, where he soaked up the creative energy of the Dungeon Family and learned firsthand about artistry, branding, and longevity. That momentum carried into 2016, when a breakout performance at SXSW caught the ear of Snoop Dogg's team. Within weeks, he was signed to Doggystyle Records and touring with the West Coast icon. Although internal disputes within Snoop's camp brought the partnership to an end, Clay walked away with a renewed sense of ownership, discipline, and independence.</p>
          <blockquote class="pull">That whole experience gave me the confidence, knowledge, and business acumen to bet on myself.</blockquote>
          <h3>Playas Club Music Group</h3>
          <p>Armed with years of hands-on industry experience and unstoppable entrepreneurial drive, Clay founded Playas Club Music Group, a multifaceted label, management, and consulting powerhouse created to help artists thrive on their own terms. Inspired by moguls like Master P, Jay-Z, and Nipsey Hussle, his mission is rooted in teaching ownership, financial literacy, and empowerment.</p>
          <blockquote class="pull">PCMG is a blueprint for independence. We give artists the knowledge, resources, and leverage they need to build empires, protect their rights, and create generational wealth.</blockquote>
          <h3>The Music: Nupeology, Chapter 1</h3>
          <p>In 2025, Clay released Nupeology, Chapter 1, a six-track statement piece that bridges his Savannah roots, Atlanta hustle, and Kappa Alpha Psi heritage. With production from Black Metaphor, Saucelord Rich, DJ Iceberg, RE, and JJR, each track carries its own tone and story, from the commanding confidence of New Face Of The League to the smooth but assertive Pimp Or Die, the competitive spirit of Wilt Chamberlain, and Nupeology, the project's cultural centerpiece, a declaration of brotherhood, discipline, and excellence.</p>
          <h3>Moments That Defined</h3>
          <p>His 2025 highlight reel is filled with milestones. His electric performance at the Atlanta Greek Picnic, in front of over 10,000 fans, became a defining full-circle moment. Shortly after, Clay made waves as a Diggs Boys Bourbon ambassador, joining a movement that honors Black entrepreneurship and heritage.</p>
          <p>Whether in the boardroom or on stage, Clay James embodies the independent spirit of the South, a visionary who has turned authenticity into a lifestyle, entrepreneurship into a movement.</p>
          <blockquote class="pull">Stay focused, keep it playa, and bet on yourself every time. Because no one can represent your vision better than you.</blockquote>
        </div>
      </div>
    </div>
  </section>

  <section class="section" style="background:var(--bg2);border-top:1px solid var(--line)">
    <div class="wrap">
      <div class="section-head">
        <p class="kicker">The Music</p>
        <h2>Singles &amp; <span style="color:var(--red)">Projects</span></h2>
      </div>
      <div class="about-copy">
        <p><strong>Nupeology, Chapter 1 (2025).</strong> Six tracks. New Face Of The League, Pimp Or Die, Wilt Chamberlain, Nupeology, and more. The production merges soulful brass, deep 808s, and classic Southern percussion, offering listeners a cinematic journey through Clay's experiences.</p>
        <p><strong>Front 2 Back</strong>, with Southern Playas. Over 8 million streams, exploding on Pandora's The Sauce and Southern Hip-Hop playlists.</p>
        <p><strong>She With The Nupes</strong> (feat. Joel Love), <strong>Southern Playa Shit</strong> (feat. A Pimp Named Sweet Tooth), <strong>Name Out Cha Mouf</strong> (feat. Southern Playas), and <strong>Pimp Or Die</strong> (feat. Kalvin Kosha).</p>
      </div>
      <div class="photogrid" style="margin-top:38px">
        <img src="img/playas-club-clay-portrait.jpg" alt="Clay James reaching toward the camera" />
        <img src="img/playas-club-clay-seated.jpg" alt="Clay James seated in a navy suit" />
        <img src="img/playas-club-clay-standing.jpg" alt="Clay James standing in a navy suit" />
      </div>
    </div>
  </section>

""" + booking_cta("Clay James", "clay-james-booking", "@whoisclayjames", "https://www.instagram.com/whoisclayjames")

SWEET_BODY = """
  <section class="hero">
    <div class="hero-grid">
      <div class="hero-copy">
        <p class="over">Playas Club Music Group &middot; Co-Founder</p>
        <h1>A PIMP NAMED <span class="thin">SWEET TOOTH</span></h1>
        <p class="tag-line">One Name. One Unforgettable Flavor.</p>
        <p class="soon">A Pimp Named Sweet Tooth. First deal at 14. Signed and toured with Snoop Dogg. Pimp Juice and Sweet Sauce on the way.</p>
        <div class="btnrow">
          <a class="btn btn-red" href="a-pimp-named-sweet-tooth-booking">Book Sweet Tooth</a>
          <a class="btn btn-ghost" href="https://www.instagram.com/pimpsweettooth" target="_blank" rel="noopener">Instagram: @pimpsweettooth</a>
        </div>
      </div>
      <div class="hero-photo">
        <img class="hero-bg" src="img/playas-club-sweet-tooth.jpg" alt="" aria-hidden="true" />
        <img class="hero-fg" src="img/playas-club-sweet-tooth.jpg" alt="A Pimp Named Sweet Tooth in a floral suit with an orange paisley tie and a red rose lapel pin" />
      </div>
    </div>
  </section>

  <section class="section" id="bio">
    <div class="wrap">
      <div class="section-head">
        <p class="kicker">The Bio</p>
        <h2>A Pimp Named <span style="color:var(--red)">Sweet Tooth</span></h2>
      </div>
      <div class="about-grid">
        <figure>
          <img src="img/playas-club-sweet-tooth.jpg" alt="A Pimp Named Sweet Tooth in a floral suit with an orange paisley tie" />
          <figcaption>A Pimp Named Sweet Tooth.</figcaption>
        </figure>
        <div class="about-copy">
          <p>Meet A Pimp Named Sweet Tooth &mdash; an artist whose name is just as unforgettable as his presence. With a career rooted in music practically his entire life, Sweet Tooth brings years of experience, charisma, clever wordplay, and undeniable swagger to the microphone. Originally from Greenville, South Carolina, Sweet Tooth made his way to Atlanta, Georgia, determined to turn his passion for music into a lasting legacy. His journey in the industry began at an incredibly young age, securing his first record deal at just 14 years old. Throughout his career, he has continued to build his name, experience, and reputation, including signing and touring with legendary hip-hop icon Snoop Dogg. Never one to limit himself to being just an artist, Sweet Tooth expanded his vision into entrepreneurship and music ownership. Alongside his business partner and Co-Founder Clay James, they established Playas Club Music Group, creating a platform for creativity, independence, and the next generation of music. The two also share a musical connection as Southern Playas, a rap duo bringing together the talents and chemistry of Clay James and Sweet Tooth. Beyond music, the two entrepreneurs have expanded their brand into fashion with their streetwear clothing line, Playas Only Co., further establishing their presence as artists, executives, and businessmen. Known for his smooth delivery, witty punchlines, slick lyrical storytelling, grown-man energy, and larger-than-life personality, Sweet Tooth continues to carve out his own lane. A Pimp Named Sweet Tooth is simply poetic, and embodies confidence, originality, and unapologetic individuality. With several highly anticipated projects on the horizon, including Pimp Juice and Sweet Sauce, Sweet Tooth is preparing to deliver a fresh dose of flavor to the music scene. He&rsquo;s not here to follow trends. He&rsquo;s here to create moments, build a legacy, and leave an undeniable mark on the culture. One name. One unforgettable flavor.</p>
          <h3>The Music</h3>
          <p><strong>Pimp Juice</strong> and <strong>Sweet Sauce</strong>, two highly anticipated projects, are on the horizon. Sweet Tooth is also featured on <strong>Taught To Be A Pimp</strong> from Clay James&rsquo;s Kool Water EP, and on <strong>Front 2 Back</strong> with Southern Playas, over 8 million streams.</p>
          <p>For the latest music, search <a class="listen-link" href="https://open.spotify.com/search/A%20Pimp%20Named%20Sweet%20Tooth" target="_blank" rel="noopener">A Pimp Named Sweet Tooth on Spotify</a> and follow <a class="listen-link" href="https://www.instagram.com/pimpsweettooth" target="_blank" rel="noopener">@pimpsweettooth on Instagram</a>.</p>
        </div>
      </div>
    </div>
  </section>
""" + booking_cta("A Pimp Named Sweet Tooth", "a-pimp-named-sweet-tooth-booking", "@pimpsweettooth", "https://www.instagram.com/pimpsweettooth")

QUISHA_BODY = """
  <section class="hero">
    <div class="hero-grid">
      <div class="hero-copy">
        <p class="over">Playas Club Music Group &middot; The Hookah Queen</p>
        <h1>QUISHA</h1>
        <p class="tag-line">The Hookah Queen Who Turns Life Into Anthems</p>
        <p class="soon">Atlanta raised her. Arnold Palmer, Heroic, and Mosh Pit. Her upcoming project, Metamorphosis, is on the way.</p>
        <div class="btnrow">
          <a class="btn btn-red" href="quisha-booking">Book Quisha</a>
          <a class="btn btn-ghost" href="https://open.spotify.com/search/Quisha" target="_blank" rel="noopener">Search On Spotify</a>
        </div>
      </div>
      <div class="hero-photo">
        <img class="hero-bg" src="img/playas-club-quisha-full.jpg" alt="" aria-hidden="true" />
        <img class="hero-fg" src="img/playas-club-quisha-full.jpg" alt="Quisha in profile in a white lace outfit with a gold headdress and a flowing veil" />
      </div>
    </div>
  </section>

  <section class="section" id="bio">
    <div class="wrap">
      <div class="section-head">
        <p class="kicker">RockLan One Editorial</p>
        <h2>From Jacksonville Roots <span style="color:var(--red)">To Atlanta Soul</span></h2>
      </div>
      <div class="about-grid">
        <figure>
          <img src="img/playas-club-quisha-portrait.jpg" alt="Quisha, close up portrait in a white lace outfit with a gold beaded headdress" />
          <figcaption>Quisha. Photography by Azu Studios.</figcaption>
        </figure>
        <div class="about-copy">
          <p>There are artists who walk into a room quietly, blending into the noise of the world, and then there are artists who arrive like a spark and shift the energy before they even say a word. Quisha is the latter. Known on the scene as the Hookah Queen and the Showstopper, she is the type of artist who understands the power of presence. She is part entertainer, part motivator, and part cultural anomaly, refusing to fit neatly into any one lane.</p>
          <p>Quisha&rsquo;s life began in Jacksonville, Florida, but she does not hesitate to say that Atlanta raised her. Her childhood shifted dramatically when her mother remarried and relocated the family to Atlanta, planting them in the Adamsville community near Fairburn Road. What followed were years of constant moving, College Park, Smyrna, the South Side, and in each neighborhood she picked up pieces of experience that became part of her character. &ldquo;We never stayed put for long,&rdquo; she remembers. &ldquo;But every side of Atlanta gave me a piece of who I am.&rdquo; If she had to choose one place that truly represents her, there is no hesitation: College Park.</p>
          <blockquote class="pull">College Park raised me the most. That&rsquo;s where I really came into myself.</blockquote>
          <h3>Raised By Music</h3>
          <p>Music has been a thread woven into Quisha&rsquo;s life since before she could talk. Her earliest memories are tied to the sounds of vinyl records spinning in her grandmother&rsquo;s and mother&rsquo;s living room. She grew up surrounded by the timeless voices of Michael Jackson, Teddy Pendergrass, and Anita Baker. At the same time, her uncles pushed a completely different palette of sounds through the speakers, Sting, Seal, and other artists with global appeal. By the age of three, she was already singing, and by four, she was experimenting with her own melodies. &ldquo;Nobody sounds like me,&rdquo; she says with conviction. &ldquo;And that&rsquo;s because my sound comes from so many places at once.&rdquo;</p>
          <h3>Performance As An Experience</h3>
          <p>For Quisha, music does not end with what happens in the studio. The stage is where her artistry comes alive, and she approaches every performance like it is a sacred moment. &ldquo;When people come to see me, I do not want them to just watch me,&rdquo; she explains. &ldquo;I want them to feel me. It should be like a pep rally, a celebration where everyone&rsquo;s energy rises together.&rdquo; To describe her place among other performers, she uses a striking metaphor: &ldquo;I am like a pink zebra among horses.&rdquo;</p>
          <h3>The Music: Lessons In Sound And Survival</h3>
          <p>Her 2025 single <strong>Arnold Palmer</strong> takes the old cliche, when life gives you lemons, make lemonade, and pushes it further with a Southern twist. &ldquo;Why stop at lemonade when you can squeeze harder and make something even better,&rdquo; she asks. Another track, <strong>Heroic</strong>, was written in the wake of the pandemic and serves as both an anthem and a mirror, directed toward women but also toward herself. Then there is <strong>Mosh Pit</strong>, a song inspired by a tense exchange with a woman at a Kroger self-checkout that escalated quickly, a high-energy track about standing your ground and refusing to let anyone diminish your power.</p>
          <h3>Metamorphosis: Becoming The Butterfly</h3>
          <p>Quisha&rsquo;s upcoming project, <strong>Metamorphosis</strong>, is the clearest reflection of her journey yet and the one she describes as her most vulnerable body of work to date. Inspired by the natural transformation of a caterpillar into a butterfly, the project is an honest and unfiltered look at growth, struggle, and triumph. Much of the project was written during a ninety-day fast Quisha undertook, a season where she stripped away distractions, leaned into spirituality, and confronted herself honestly. &ldquo;I went into that fast as one person and came out as another,&rdquo; she says.</p>
          <h3>Atlanta In Her DNA</h3>
          <p>Her earliest memories of Atlanta music came through the radio. She remembers listening to Ludacris back when he was Chris Lova Lova on Hot 97.5, falling in love with OutKast when her elementary school dance team introduced her to their music, and late nights with her best friend, playing Erykah Badu&rsquo;s records on repeat. &ldquo;Between OutKast and Badu, I was raised by Atlanta&rsquo;s sound,&rdquo; she says.</p>
          <h3>Her Why: Music As A Calling</h3>
          <p>For Quisha, music is not a career she stumbled into or a hustle she picked up. It is a calling. &ldquo;I did not choose this, God gave me this gift,&rdquo; she says firmly. Her why is simple but profound, to impact people. &ldquo;The end point of every song I write is the same, keep going. Do not stop. Push through whatever you are facing.&rdquo; She calls her supporters the <strong>Dream Catchers</strong>, a name that reflects her belief in no longer chasing dreams but actively catching and protecting them. With over 20,000 fans already connected to her online, she is laying the foundation for real-world connections, meetups, pop-ups, and events. &ldquo;We are building something that lasts beyond the music.&rdquo;</p>
          <blockquote class="pull">My journey is about transformation. I want my listeners to walk away stronger than they came.</blockquote>
        </div>
      </div>
    </div>
  </section>

  <section class="section" style="background:var(--bg2);border-top:1px solid var(--line)">
    <div class="wrap">
      <div class="section-head">
        <p class="kicker">The Photos</p>
        <h2>Quisha, <span style="color:var(--red)">In Full</span></h2>
      </div>
      <div class="photogrid">
        <img src="img/playas-club-quisha-full.jpg" alt="Quisha in profile in a white lace outfit with a gold headdress and flowing veil" />
        <img src="img/playas-club-quisha-front.jpg" alt="Quisha facing the camera in a white lace outfit with a gold headdress" />
        <img src="img/playas-club-quisha-portrait.jpg" alt="Quisha, close up portrait in a white lace outfit with a gold beaded headdress" />
      </div>
    </div>
  </section>

""" + booking_cta("Quisha", "quisha-booking", "@atlhookahqueen", "https://www.instagram.com/atlhookahqueen")

STORE_BODY = """
  <section class="section">
    <div class="wrap">
      <div class="section-head">
        <p class="kicker">Playas Club Music Group</p>
        <h2>The <span style="color:var(--red)">Store</span></h2>
        <p class="lede">Three collections from the Playas Club MG family: NUPEOLOGY, PLAYAS CLUB, and QUISHA. The store is a showcase for now, with no ordering yet.</p>
      </div>
      <div class="store-grid">
        <div class="store-card">
          <img src="img/playas-club-nupeology-bomber-red.jpg" alt="YO! NUPE Satin Bomber Jacket in red, front and back" />
          <h3>NUPEOLOGY Collection</h3>
          <p class="tagline">YO! NUPE</p>
          <p>Clay James's Kappa Alpha Psi inspired line: the YO! NUPE satin bomber jackets in red and black, the Nupe-Lanta trucker hat, hoodies, crewnecks, tees, and the Nupelanta baseball shirt.</p>
          <a class="listen-link" href="nupeology-collection">View The Collection</a>
        </div>
        <div class="store-card">
          <img src="img/playas-club-playas-only-zip-jacket-red-tan.jpg" alt="Playas Only! zip jacket in red and tan" />
          <h3>PLAYAS CLUB Collection</h3>
          <p class="tagline">Playas Only! Clothing Co.</p>
          <p>The streetwear line from Clay James and A Pimp Named Sweet Tooth: the red and tan zip jacket and the trucker hats in every colorway, worn by Sweet Tooth himself.</p>
          <a class="listen-link" href="playas-club-collection">View The Collection</a>
        </div>
        <div class="store-card">
          <img src="img/playas-club-quisha-third-eye-hockey-pink.jpg" alt="Quisha Third Eye Hockey jersey in pink" />
          <h3>QUISHA Collection</h3>
          <p class="tagline">Qui Qui Yo Fav Tete</p>
          <p>Quisha's own merch: the Third Eye Hockey jersey in pink and white, the Lemonytitts tank, Eye Win Again sweats, the Queens and Kings tees, and Third Eye slides.</p>
          <a class="listen-link" href="quisha-collection">View The Collection</a>
        </div>
      </div>
    </div>
  </section>
"""

CLAY_BOOKING_BODY = booking_form("Clay James", "Playas Club Booking Inquiry: Clay James")
SWEET_BOOKING_BODY = booking_form("A Pimp Named Sweet Tooth", "Playas Club Booking Inquiry: A Pimp Named Sweet Tooth")
QUISHA_BOOKING_BODY = booking_form("Quisha", "Playas Club Booking Inquiry: Quisha")

CONTACT_BODY = """
  <section class="section">
    <div class="wrap">
      <p class="kicker">Contact</p>
      <h2 style="font-size:clamp(2.6rem,6vw,4.2rem)">Get In <span style="color:var(--red)">Touch</span></h2>
      <p style="color:var(--muted)">For bookings, features, press, and business inquiries, contact RockLan One. For artist bookings, you can also use each artist's booking page: <a class="listen-link" href="clay-james-booking">Clay James</a>, <a class="listen-link" href="a-pimp-named-sweet-tooth-booking">A Pimp Named Sweet Tooth</a>, <a class="listen-link" href="quisha-booking">Quisha</a>. Or email us directly at <a class="listen-link" href="mailto:Info@RockLanOne.com">Info@RockLanOne.com</a>.</p>
      <div class="bk-form">
        <div id="bk-error">Something went wrong sending your message. Please check your connection and try again.</div>
        <form id="contact-form" novalidate>
          <div class="bk-field"><label for="ct-name">Your Name <span class="req">*</span></label><input type="text" id="ct-name" name="Name" required></div>
          <div class="bk-field"><label for="ct-email">Email Address <span class="req">*</span></label><input type="email" id="ct-email" name="Email Address" required></div>
          <div class="bk-field"><label for="ct-phone">Phone Number</label><input type="tel" id="ct-phone" name="Phone Number"></div>
          <div class="bk-field"><label for="ct-subject">Subject <span class="req">*</span></label><input type="text" id="ct-subject" name="Subject" required></div>
          <div class="bk-field"><label for="ct-message">Message <span class="req">*</span></label><textarea id="ct-message" name="Message" required></textarea></div>
          <input type="text" name="_honey" style="display:none" tabindex="-1" autocomplete="off">
          <div class="cf-turnstile" data-sitekey="0x4AAAAAAGmgC8GQ9H78-NOM" style="margin:16px 0"></div>
          <button class="btn btn-red" type="submit" id="ct-submit">Send Message</button>
        </form>
        <div id="bk-thanks">
          <h3>Thank You</h3>
          <p>Your message has been received. RockLan One will follow up with the next steps.</p>
        </div>
      </div>
    </div>
  </section>
<script>
document.getElementById('contact-form').addEventListener('submit', function (e) {
  e.preventDefault();
  var form = e.target;
  if (!form.checkValidity()) { form.reportValidity(); return; }
  var btn = document.getElementById('ct-submit');
  btn.disabled = true; btn.textContent = 'Sending...';
  var data = {};
  new FormData(form).forEach(function (v, k) { data[k] = v; });
  data._subject = 'Playas Club Contact: ' + (data['Subject'] || 'New Message');
  data._template = 'table';
  function sendForm() {
    var fd = new FormData();
    Object.keys(data).forEach(function (k) { fd.append(k, data[k]); });
    return fetch('https://rocklan-forms.rocklanone.workers.dev/', {
      method: 'POST',
      body: fd,
      headers: { 'Accept': 'application/json' }
    }).then(function (r) {
      if (!r.ok) { throw new Error('send failed'); }
      return r.json();
    }).then(function (j) {
      if (String(j.success) !== 'true') { throw new Error('send failed'); }
    }).catch(function () {
      throw new Error('send failed');
    });
  }
  sendForm().then(function () {
    form.style.display = 'none';
    document.getElementById('bk-thanks').style.display = 'block';
    window.scrollTo({ top: 0, behavior: 'smooth' });
  }).catch(function () {
    document.getElementById('bk-error').style.display = 'block';
    btn.disabled = false; btn.textContent = 'Send Message';
  });
});
</script>
"""

pages = [
 ("index.html", "Playas Club Music Group | Clay James, A Pimp Named Sweet Tooth, Quisha",
  "Playas Club Music Group, the official home of Clay James, A Pimp Named Sweet Tooth, and Quisha. Music, bios, booking, and merch from the RockLan One platform.",
  "index.html", "playas-club-og-image.jpg", INDEX_BODY),
 ("clay-james.html", "Clay James | The Southern Playa Blueprint | Playas Club Music Group",
  "Clay James, co-founder of Playas Club Music Group. Savannah raised, Atlanta made. Kappa Alpha Psi. Nupeology, Chapter 1, and the Southern Playas duo. Book Clay James.",
  "clay-james.html", "playas-club-clay-portrait.jpg", CLAY_BODY),
 ("a-pimp-named-sweet-tooth.html", "A Pimp Named Sweet Tooth | Playas Club Music Group",
  "A Pimp Named Sweet Tooth, co-founder of Playas Club Music Group. First deal at 14, toured with Snoop Dogg. Pimp Juice and Sweet Sauce coming. Book Sweet Tooth.",
  "a-pimp-named-sweet-tooth.html", "playas-club-sweet-tooth.jpg", SWEET_BODY),
 ("quisha.html", "Quisha | The Hookah Queen | Playas Club Music Group",
  "Quisha, the Hookah Queen who turns life into anthems. Atlanta raised her. Arnold Palmer, Heroic, and Mosh Pit. Her upcoming project Metamorphosis. Book Quisha.",
  "quisha.html", "playas-club-quisha-portrait.jpg", QUISHA_BODY),
 ("clay-james-booking.html", "Book Clay James | Playas Club Music Group",
  "Book Clay James for performances, features, interviews, and appearances. Booking and management through RockLan One.",
  "clay-james-booking.html", "playas-club-clay-portrait.jpg", CLAY_BOOKING_BODY),
 ("a-pimp-named-sweet-tooth-booking.html", "Book A Pimp Named Sweet Tooth | Playas Club Music Group",
  "Book A Pimp Named Sweet Tooth for performances, features, interviews, and appearances. Booking and management through RockLan One.",
  "a-pimp-named-sweet-tooth-booking.html", "playas-club-sweet-tooth.jpg", SWEET_BOOKING_BODY),
 ("quisha-booking.html", "Book Quisha | Playas Club Music Group",
  "Book Quisha for performances, features, interviews, and appearances. Booking and management through RockLan One.",
  "quisha-booking.html", "playas-club-quisha-portrait.jpg", QUISHA_BOOKING_BODY),
 ("store.html", "Store | NUPEOLOGY, PLAYAS CLUB and QUISHA Collections | Playas Club Music Group",
  "The Playas Club Music Group store: the NUPEOLOGY Collection, the PLAYAS CLUB Collection from Playas Only! Clothing Co., and the QUISHA Collection. A showcase store, with no ordering yet.",
  "store.html", "playas-club-og-image.jpg", STORE_BODY),
 ("contact.html", "Contact | Playas Club Music Group",
  "Contact Playas Club Music Group. Bookings, features, press, and business inquiries through RockLan One Marketing Agency.",
  "contact.html", "playas-club-og-image.jpg", CONTACT_BODY),
]

def main():
    for fname, title, desc, slug, og, body in pages:
        html = page(title, desc, slug, og, body)
        io.open(os.path.join(OUT, fname), "w", encoding="utf-8").write(html)
        print(fname, len(html), "bytes")
    urls = [BASE + "/" if s in ("", "index.html") else BASE + "/" + s.replace(".html", "") for _, _, _, s, _, _ in pages]
    urls += [BASE + "/nupeology-collection", BASE + "/playas-club-collection", BASE + "/quisha-collection"]
    sm = ['<?xml version="1.0" encoding="UTF-8"?>',
          '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">']
    for u in urls:
        sm.append(f"  <url><loc>{u}</loc><lastmod>2026-12-09</lastmod><changefreq>weekly</changefreq><priority>0.8</priority></url>")
    sm.append("</urlset>")
    io.open(os.path.join(OUT, "sitemap.xml"), "w", encoding="utf-8").write("\n".join(sm))
    io.open(os.path.join(OUT, "robots.txt"), "w", encoding="utf-8").write(
        "User-agent: *\nAllow: /\nSitemap: " + BASE + "/sitemap.xml\n")
    print("sitemap.xml + robots.txt written")

if __name__ == "__main__":
    main()
