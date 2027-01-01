import os, re, html

O = os.path.dirname(os.path.abspath(__file__))
C = [
    ("FMCG - Grocery", "Packaged grocery and household goods for retail shelves.", "Beverages|Branded Atta & Rice|Cosmetic Items|Branded Spices|Indian Snacks|Instant Food Products|Pickles & Chutneys"),
    ("Spices", "Whole and ground spices from Indian farms.", "Whole Cumin Seed|Cumin Seeds Powder|Coriander Seed|Coriander Seeds Powder|Ajwain Seeds|Fennel Seeds|Fenugreek Seeds|Turmeric Finger|Dry Red Chilli"),
    ("Pulses", "Whole and split pulses for food buyers and wholesalers.", "Black Eye Beans|Black Urad|Chana Dal|Desi Chana|Green Moong Dal|Green Moong|Green Peas|Masoor Dal|Moth Beans|Rajma Red & White|Toor Dal|Urad Dal|Urad Gota|White Chickpeas|White Peas|Yellow Moong Dal"),
    ("Grains, Millet & Flour", "Grains, millets and milled flours.", "Corn Flour|Green Millets|Maida Flour|Maize (Yellow Corn)|Multigrain Atta|Rice Flour|Sorghum Seeds (Jowar)|Wheat Flour|Wheat Whole|Whole Ragi"),
    ("Oil Seeds", "Sesame, peanuts and other oil seeds.", "Black Sesame Seeds|Blanched Peanuts|Bold Peanuts|Flax Seeds|Hulled Sesame Seeds|Java Peanuts|Mustard Seeds|Natural Sesame Seeds|TJ Peanuts"),
    ("Rice", "Basmati and non-basmati varieties.", "1121 Dark Steam Basmati Rice|1121 Golden Sella Basmati Rice|1121 Light Steam Basmati Rice|1121 White Sella Basmati Rice|1509 Golden Sella Basmati Rice|1509 Steam Basmati Rice|1509 White Sella Basmati Rice|1718 Steam Basmati Rice|DP Steam Basmati Rice|PR 11 Steam Non-Basmati Rice|PR Creamy Sella Non-Basmati Rice"),
    ("Fruits", "Fresh seasonal Indian fruits.", "Jamun|Guava|Chameli Ber|Chaniya Ber|Custard Apple|Jalebi Imli|Wood Apple|Musk Melon|Elaichi Banana|Kamrakh|Grapes|Khatumda (Star Gooseberry)|Pink Guava|Watermelon"),
    ("Mango", "Indian mango varieties and pulp.", "Alphonso Mango|Amrapali Mango|Badami Mango|Chaunsa Mango|Dasheri Mango|Kesar Mango|Langra Mango|Pyari Mango|Rajapuri Mango|Raw Mango|Totapuri Mango|Mango Pulp"),
    ("Vegetables", "Fresh Indian vegetables.", "Arbi (Colocasia)|Bottle Gourd (Long Dudhi)|Pointed Gourd (Parwal)|Drumstick|Spine Gourd (Kantola)|Lady Finger (Okra)|Pavta Papdi|Red Carrot|Small Karela (Baby Bitter Gourds)|Suran (Elephant Yam)|Baby Eggplant / Brinjal (Ravaiya)|Indian Broad Beans (Papdi)"),
    ("Roasted Items", "Roasted chickpeas and peanuts.", "Haldi Roasted Chickpeas With Skin|Haldi Roasted Chickpeas Without Skin|Roasted Chickpeas With Skin|Roasted Chickpeas Without Skin|Roasted Salted Jumbo Peanuts"),
    ("Other Products", "Snack bases, soya, coconut, leaves and flowers.", "Fryums|Murmura (Puffed Rice)|Poha Thick|Poha Thin|Soya Chunks|Coconut|Haldi Leaf (Turmeric Leaves)|Jasmine Flower|Lotus Flower|Marigold Mala|Saffron Marigold"),
]

e = html.escape
slug = lambda s: re.sub(r'[^a-z0-9]+', '-', s.lower()).strip('-')

def img(n, d="images/products"):
    return f'<div class="ph"><span>{e(n)}</span><img src="{d}/{slug(n)}.jpg" alt="{e(n)}" loading="lazy" onerror="this.remove()"></div>'

def catimg(n, p):
    first = p.split("|")[0]
    return img(first).replace(f"<span>{e(first)}</span>", f"<span>{e(n)}</span>")

def cats():
    return '<div class="grid">' + ''.join(
        f'<a class="card" href="{slug(n)}.html">{catimg(n, p)}<h3>{e(n)}</h3><p>{e(d)}</p><span class="count">{len(p.split("|"))} products</span></a>'
        for n, d, p in C
    ) + '</div>'

def save(f, h):
    h = re.sub(r'href="index\.html"', 'href="/"', h)
    h = re.sub(r'href="([a-z0-9-]+)\.html(\?[^"]*)?"', lambda m: f'href="/{m[1]}/{m[2] or ""}"', h)
    h = re.sub(r'(href|src)="(css|js|images|video)/', r'\1="/\2/', h)
    d = O if f == "index.html" else f"{O}/{f[:-5]}"
    os.makedirs(d, exist_ok=True)
    with open(f"{d}/index.html", "w", encoding="utf-8") as fp:
        fp.write(h)
    if f != "index.html" and os.path.exists(f"{O}/{f}"):
        os.remove(f"{O}/{f}")

def page(f, title, body):
    nav = ''.join(
        f'<a href="{h}"{" aria-current=page" if h == f else ""}>{t}</a>'
        for h, t in [
            ("index.html", "Home"),
            ("about.html", "About us"),
            ("products.html", "Products"),
            ("certificates.html", "Certificates"),
            ("contact.html", "Contact us"),
        ]
    )
    out = (
        f'<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{e(title)} | Sky Exim</title>'
        f'<link href="https://fonts.googleapis.com/css2?family=Poppins:wght@600;700;800&family=Playfair+Display:wght@700;800&family=Anton&family=Archivo:wght@400;500;600&family=JetBrains+Mono&family=Instrument+Sans:wght@400;600&display=swap" rel="stylesheet">'
        f'<link rel="stylesheet" href="https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.5.2/css/all.min.css"><link rel="icon" href="images/logo/favicon.ico" sizes="any"><link rel="icon" type="image/svg+xml" href="images/logo/favicon.svg"><link rel="apple-touch-icon" href="images/logo/app-icon.png"><link rel="stylesheet" href="css/style.css"></head><body>'
        f'<div class="topbar"><span><i class="fa-solid fa-location-dot"></i> Halvad, Gujarat, India</span><span><a href="tel:+919725595025"><i class="fa-solid fa-phone"></i> +91 97255 95025</a><a href="mailto:info@skyexim.com"><i class="fa-solid fa-envelope"></i> info@skyexim.com</a></span></div>'
        f'<header><a class="logo" href="index.html">Sky <b>Exim</b><img src="images/logo/logo.svg" alt="Sky Exim" onload="this.parentNode.classList.add(\'has\')" onerror="this.remove()"></a><button id="menu" aria-expanded="false">Menu</button><nav>{nav}</nav><a class="btn quote" href="contact.html">Get a quote <i class="fa-solid fa-arrow-right"></i></a></header>'
        f'<main>{body}</main>'
        f'<div class="cta"><div><h2>Ready to source from India?</h2><p>Tell us the product, quantity and destination port.</p></div><p><a class="btn alt" href="contact.html">Request a quote</a><a class="btn line" href="https://wa.me/919725595025" target="_blank" rel="noopener">Chat on WhatsApp</a></p></div>'
        f'<footer><div><img class="flogo" src="images/logo/logo-white.svg" alt="Sky Exim"><p>Exporting Indian agricultural products and grocery worldwide.</p><p><i class="fa-solid fa-location-dot" aria-hidden="true"></i> Halvad, Gujarat, India, 363351</p></div>'
        f'<div><h3>Quick links</h3><a href="about.html">About us</a><a href="products.html">Products</a><a href="certificates.html">Certificates</a><a href="contact.html">Contact us</a></div>'
        f'<div><h3>Get in touch</h3><a href="tel:+919725595025"><i class="fa-solid fa-phone" aria-hidden="true"></i> +91 97255 95025</a><a href="tel:+919328279733"><i class="fa-solid fa-phone" aria-hidden="true"></i> +91 93282 79733</a><a href="mailto:info@skyexim.com"><i class="fa-solid fa-envelope" aria-hidden="true"></i> info@skyexim.com</a></div>'
        f'<div><h3>Follow us</h3><div class="social"><a href="https://wa.me/919725595025" target="_blank" rel="noopener"><i class="fa-brands fa-whatsapp" aria-hidden="true"></i> WhatsApp</a><a href="https://www.instagram.com/gj_36_vlogger" target="_blank" rel="noopener"><i class="fa-brands fa-instagram" aria-hidden="true"></i> Instagram</a><a href="https://www.linkedin.com/in/ketanchauhan1533/" target="_blank" rel="noopener"><i class="fa-brands fa-linkedin-in" aria-hidden="true"></i> LinkedIn</a></div></div></footer>'
        f'<a class="wa" href="https://wa.me/919725595025"><i class="fa-brands fa-whatsapp" aria-hidden="true"></i> WhatsApp us</a>'
        f'<script src="js/main.js"></script><script src="js/anim.js"></script><script src="js/products.js"></script><script src="js/journey.js"></script></body></html>'
    )
    save(f, out)

for d in ["css", "js", "images/products", "images/logo", "images/certificates", "images/banners", "video"]:
    os.makedirs(f"{O}/{d}", exist_ok=True)

with open(f"{O}/js/anim.js", "w", encoding="utf-8") as fp:
    fp.write("""const head=document.querySelector("header");
addEventListener("scroll",()=>head.classList.toggle("small",head.classList.contains("small")?scrollY>20:scrollY>120),{passive:true});
if(!matchMedia("(prefers-reduced-motion: reduce)").matches&&"IntersectionObserver" in window){
  const io=new IntersectionObserver(list=>list.filter(x=>x.isIntersecting).forEach((x,i)=>{
    const el=x.target;io.unobserve(el);
    el.style.animationDelay=i%6*0.1+"s";el.classList.replace("pre","in");
    el.addEventListener("animationend",()=>{el.classList.remove("in");el.style.animationDelay=""},{once:true});
    const b=el.querySelector("b");
    if(b&&/^[0-9]+$/.test(b.textContent)){
      const n=+b.textContent,t0=performance.now();
      const step=t=>{const p=Math.max(0,Math.min(1,(t-t0)/1200));b.textContent=Math.round(n*p);if(p<1)requestAnimationFrame(step)};
      requestAnimationFrame(step);
    }
  }),{threshold:0.1});
  document.querySelectorAll("main h2,.grid>*,.stats p,.founder,.steps li,.mv article,.story>div,.cta,.map,form,footer>div").forEach(el=>{el.classList.add("pre");io.observe(el)});
}
const lb=document.getElementById("lb");
if(lb){
  const li=lb.querySelector("img");
  document.querySelectorAll(".cert-card").forEach(c=>c.onclick=()=>{li.src=c.querySelector("img").src;lb.hidden=false});
  lb.onclick=ev=>{if(ev.target!==li)lb.hidden=true};
  addEventListener("keydown",ev=>{if(ev.key==="Escape")lb.hidden=true});
}
""")

with open(f"{O}/js/journey.js", "w", encoding="utf-8") as fp:
    fp.write("""(()=>{
const T=document.querySelector(".fx");if(!T)return;
const $=q=>T.querySelector(q),scene=$(".scene"),v=$("video"),strip=$(".strip"),big=$(".giant"),spd=$(".spd"),cards=[...T.querySelectorAll(".svc")];
const CDN="https://d2ol7oe51mr4n9.cloudfront.net/user_38xzZboKViGWJOttwIXH07lWA1P/";
v.poster=CDN+"2307e4bf-be39-42b4-b579-e168aeccabf0.jpg";
v.src=CDN+(innerWidth<=900?"b3718419-7a0a-478d-bfb0-0ff8bef7f3f7.mp4":"409763c0-95f4-49d3-a601-dc564d55072b.mp4");
const clamp=(n,a=0,b=1)=>Math.max(a,Math.min(b,n)),A=2.4;
let vw,vh,B,sw,bw,off,cur=0,want=0,last=scrollY,then=performance.now(),speed=0;
function size(){
  const tb=document.querySelector(".topbar");
  const hd=document.querySelector("header");
  off=(tb?tb.offsetHeight:0)+(hd?hd.offsetHeight:0);
  scene.style.top=off+"px";scene.style.height=innerHeight-off+"px";
  vw=scene.clientWidth;vh=scene.clientHeight;
  const narrow=vw<768||vw<=vh;T.classList.toggle("phone",narrow);
  T.style.setProperty("--u",(narrow?Math.min(vw/430,1.4):Math.min(vw/1440,vh/960))+"px");
  let w,h,x,y;
  if(narrow){w=1.55*vw;h=w*9/16;x=vw/2-.4*w;y=.36*vh-.448*h}else{const k=Math.max(vw/1920,vh/1080);w=1920*k;h=1080*k;x=(vw-w)/2;y=(vh-h)/2}
  Object.assign(v.style,{width:w+"px",height:h+"px",left:x+"px",top:y+"px"});
  scene.style.setProperty("--edge",y+.448*h+"px");scene.style.setProperty("--line",y+.9*h+"px");
  sw=strip.scrollWidth;bw=big.scrollWidth;B=(sw+.45*vw)/vw*1.1;
  T.style.height=(1+A+B)*vh+"px";
}
function frame(now){
  requestAnimationFrame(frame);
  const dt=Math.max(now-then,1),dy=Math.abs(scrollY-last);then=now;last=scrollY;
  speed+=(Math.min(99,dy/dt*1000/32)-speed)*.1;
  const r0=T.getBoundingClientRect();if(r0.bottom<0||r0.top>innerHeight)return;
  const y=off-r0.top,q=clamp(y/(A*vh)),r=clamp((y-A*vh)/(B*vh));
  if(v.duration){want=q*(v.duration-1/48);cur+=(want-cur)*.2;if(!v.seeking&&Math.abs(v.currentTime-cur)>1/60)v.currentTime=cur}
  scene.classList.toggle("settled",q>=.94);
  spd.textContent=String(Math.round(speed)).padStart(2,"0")+" KM/H";
  strip.style.transform=`translateX(${vw-r*(sw+.45*vw)}px)`;
  big.style.transform=`translate(${vw-r*(bw+vw)}px,-100%)`;
  cards.forEach(c=>c.style.setProperty("--s",clamp((.98-c.getBoundingClientRect().left/vw)/.3,-.4,1.6)*100+"%"));
}
v.addEventListener("seeked",()=>{if(Math.abs(v.currentTime-cur)>1/60)v.currentTime=cur});
v.addEventListener("loadedmetadata",size);addEventListener("resize",size);addEventListener("load",size);
document.fonts.ready.then(size);size();requestAnimationFrame(frame);
})();
""")

items = [
    ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M2 14l20-9-6 15-4-6-10 0zM12 14l10-9"/></svg>', "Air cargo", "Fresh produce and urgent orders sent by air."),
    ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 15h18l-3 5H6zM6 15V9h12v6M12 9V4"/></svg>', "Ocean freight", "Container shipments to ports around the world."),
    ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 21V10M12 14C6 14 4 10 4 6c5 0 8 2 8 8M12 11c0-5 3-7 8-7 0 5-3 8-8 8"/></svg>', "Product sourcing", "Agricultural goods and grocery sourced to your requirement."),
    ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M3 8l9-5 9 5v9l-9 5-9-5zM3 8l9 5 9-5M12 13v9"/></svg>', "Export packing", "Bulk or retail packing, agreed with you before dispatch."),
    ('<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M6 3h9l4 4v14H6zM15 3v4h4M9 14l2 2 5-5"/></svg>', "Documentation", "Export paperwork prepared to help your goods clear customs."),
]
cards = "".join(f'<div class="svc">{i}<b>{a.replace(" ","<br>",1)}</b><p>{b}</p></div>' for i, a, b in items)
journey = (
    f'<div class="fx"><div class="scene"><video muted playsinline preload="auto" aria-label="A container is loaded onto a truck"></video>'
    f'<div class="giant" aria-hidden="true">SKY EXIM • SKY EXIM</div><div class="tone"></div><span class="spd">00 KM/H</span>'
    f'<div class="band"><div class="strip"><div class="lead"><div class="head">EVERYTHING YOUR<br>ORDER NEEDS.<br><em>FROM INDIA.</em></div>'
    f'<div class="intro"><p>From spices and rice to fresh produce, we supply Indian goods to buyers abroad.</p>'
    f'<p>One point of contact from your first enquiry to shipment.</p></div></div>{cards}</div>'
    f'<a class="pill" href="products.html">EXPLORE PRODUCTS</a></div></div></div>'
)
total_products = sum(len(c[2].split("|")) for c in C)
page(
    "index.html",
    "Indian exporter",
    journey + f'''<section class="hero"><div><span class="kicker">Indian exporter · Gujarat</span><h1>From India’s fields to every port in the world</h1><p>Sky Exim exports spices, rice, pulses, fresh produce and grocery from Gujarat.</p><a class="btn" href="products.html">View products</a> <a class="btn alt" href="contact.html">Request a quote</a></div>
<div class="sea" aria-hidden="true"><i class="sun"></i><div class="ship"><i></i><i></i><i></i><i></i></div><div class="wave"></div><video src="video/hero.mp4" autoplay muted loop playsinline onerror="this.remove()"></video></div></section>
<section class="stats"><p><i class="fa-solid fa-layer-group"></i><b>{len(C)}</b><span>Product categories</span></p><p><i class="fa-solid fa-boxes-stacked"></i><b>{total_products}</b><span>Products to choose from</span></p><p><i class="fa-solid fa-earth-asia"></i><b>Worldwide</b><span>Shipping from India</span></p></section>
<section class="why"><h2>Why work with us</h2><div class="grid"><div><h3>Wide range</h3><p>Spices, grains, pulses, fresh produce and grocery from one supplier.</p></div><div><h3>Made to your order</h3><p>Tell us the quantity and packing you need, and we quote for it.</p></div><div><h3>Direct contact</h3><p>Reach us by form, phone, email or WhatsApp.</p></div></div></section>
<section class="catalog-home"><h2>What we export</h2><p class="lead-sub">Direct sourcing from Gujarat with export-ready packing across {len(C)} categories.</p>{cats()}</section>'''
)

os.makedirs(f"{O}/images/cofounder", exist_ok=True)
founder_data = [
    ("Ketan Chauhan", "Co-founder", "Oversees international buyer relations, export documentation, and end-to-end order coordination."),
    ("Vipul Kanzariya", "Co-founder", "Leads farm-level procurement, quality inspection, and custom export packaging in Gujarat."),
]
founders = "".join(
    f'<article class="founder">{img(n,"images/cofounder")}<h3>{n}</h3><span class="role">{r}</span><p class="bio">{b}</p></article>'
    for n, r, b in founder_data
)
steps = "".join(
    f'<li><span class="step-tag">Step 0{idx}</span><h3>{t}</h3><p>{d}</p></li>'
    for idx, (t, d) in enumerate([
        ("Enquiry", "Share your product list, required grade, quantity, and destination port."),
        ("Quotation", "Receive transparent FOB/CIF pricing with packing options and lead times."),
        ("Confirmation", "Approve the sample and packing specs to lock in your shipment schedule."),
        ("Shipment", "We handle grading, export packing, customs paperwork, and port dispatch."),
    ], 1)
)
page(
    "about.html",
    "About us",
    f'''<section class="about-top has-bg"><img class="banner-bg" src="images/banners/about.jpg" alt="" onerror="this.remove()"><span class="kicker">About Sky Exim · Halvad, Gujarat</span><h1>Rooted in Gujarat, shipping to the world</h1><p>Sky Exim connects international wholesalers, supermarkets, and food buyers directly with Indian agricultural harvests and FMCG essentials.</p><div class="about-pills"><span><i class="fa-solid fa-seedling"></i> Direct Gujarat Sourcing</span><span><i class="fa-solid fa-box-open"></i> Bulk &amp; Retail Packing</span><span><i class="fa-solid fa-ship"></i> Air &amp; Ocean Freight</span></div></section>
<section class="story"><div><h2>Who we are</h2><p>Based in Halvad, Gujarat—one of India’s key agricultural and spice-trading belts—Sky Exim was built to take the friction out of sourcing from India.</p><p>Whether you need full-container Basmati rice, graded whole spices, pulses, or air-freighted seasonal fruits and vegetables, you work with one dedicated team from first quote to final bill of lading.</p><div class="story-actions"><a class="btn" href="products.html">Explore products</a><a class="btn alt" href="certificates.html">View certificates</a></div></div><div class="story-side"><div class="badge"><img src="images/logo/logo-stacked.svg" alt="Sky Exim"></div><div class="facts"><div><b>Halvad, Gujarat</b><span>Headquarters</span></div><div><b>{len(C)} Categories</b><span>{total_products}+ export items</span></div><div><b>Mundra &amp; Air</b><span>Fast port access</span></div><div><b>Custom</b><span>Private &amp; bulk packing</span></div></div></div></section>
<section class="mv"><article><i class="fa-solid fa-bullseye mv-icon"></i><h2>Our mission</h2><p>To make sourcing from India simple, transparent, and dependable—delivering export-grade goods that match the approved sample every single time.</p></article><article><i class="fa-solid fa-earth-asia mv-icon"></i><h2>Our vision</h2><p>To be the preferred long-term Indian export partner for food importers, distributors, and retail chains across global markets.</p></article></section>
<section class="team"><h2>Meet our co-founders</h2><p class="lead-sub center">Direct leadership involvement on every shipment—no middlemen, no communication gaps.</p><div>{founders}</div></section>
<section class="why"><h2>What we stand for</h2><div class="grid"><div><i class="fa-solid fa-comments why-icon"></i><h3>Clear communication</h3><p>Straight answers on crop availability, pricing, packing specs, and vessel schedules.</p></div><div><i class="fa-solid fa-award why-icon"></i><h3>Consistent quality</h3><p>Strict sorting, moisture checks, and export-ready packaging matched to your approved sample.</p></div><div><i class="fa-solid fa-handshake why-icon"></i><h3>Long-term partnerships</h3><p>Built for repeat orders through reliable timelines and honest trade practices.</p></div></div></section>
<section><h2>How an order works</h2><p class="lead-sub">A straightforward four-step export process from enquiry to port delivery.</p><ol class="steps">{steps}</ol></section>'''
)

def find(t, total, label):
    return f'<div class="search-bar"><div class="search-wrap"><i class="fa-solid fa-magnifying-glass"></i><input class="search" type="search" placeholder="{t}" aria-label="{t}"></div><p class="res-count" data-total="{total}" data-label="{label}">Showing {total} {label}</p></div>'

def banner(t, d, kicker="", bg=""):
    k = f'<span class="kicker">{e(kicker)}</span>' if kicker else ""
    b = f'<img class="banner-bg" src="{bg}" alt="" onerror="this.remove()">' if bg else ""
    cls = "about-top has-bg" if bg else "about-top"
    return f'<section class="{cls}">{b}{k}<h1>{e(t)}</h1><p>{e(d)}</p></section>'

tiles = "".join(
    f'<a class="card" data-k="{e((n+" "+p).lower())}" href="{slug(n)}.html">{catimg(n, p)}<h3>{e(n)}</h3><p>{e(d)}</p><div class="card-foot"><span class="count">{len(p.split("|"))} products</span><span class="go">Explore <i class="fa-solid fa-arrow-right"></i></span></div></a>'
    for n, d, p in C
)
page(
    "products.html",
    "Products",
    banner("Our products", "Choose a category, or search for any spice, grain, pulse, or fresh produce item.", f"Export Catalogue · {len(C)} Categories · {total_products}+ Products", "images/banners/products.jpg")
    + f'<section>{find("Search products, e.g. cumin, basmati, mango...", len(C), "categories")}<div class="grid">{tiles}</div><div class="none" hidden><p>No match found for your search.</p><a class="btn" href="contact.html">Request a custom product</a></div></section>'
)

for n, d, p in C:
    prods = p.split("|")
    chips = "".join(f'<a href="{slug(m)}.html"{" class=on" if m == n else ""}>{e(m)}</a>' for m, _, _ in C)
    items_html = "".join(
        f'<article class="card prod-card" data-k="{e(x.lower())}">{img(x)}<h3>{e(x)}</h3><div class="prod-actions"><a class="q-link" href="contact.html?product={e(x).replace(" ","%20")}">Get quote <i class="fa-solid fa-arrow-right"></i></a><a class="wa-mini" href="https://wa.me/919725595025?text=Hello%20Sky%20Exim,%20I%20would%20like%20a%20quote%20for%20{e(x).replace(" ","%20")}" target="_blank" rel="noopener" aria-label="WhatsApp quote for {e(x)}"><i class="fa-brands fa-whatsapp"></i></a></div></article>'
        for x in prods
    )
    note = '<p class="note">Brand names belong to their respective owners.</p>' if n.startswith("FMCG") else ""
    crumb = f'<nav class="crumb" aria-label="Breadcrumb"><a href="index.html">Home</a><span>/</span><a href="products.html">Products</a><span>/</span><b>{e(n)}</b></nav>'
    page(
        f"{slug(n)}.html",
        n,
        banner(n, d, f"{len(prods)} Export Products", f"images/banners/{slug(n)}.jpg")
        + f'<section>{crumb}<nav class="chips" aria-label="Categories">{chips}</nav>{find(f"Search in {n}...", len(prods), "products")}<div class="grid">{items_html}</div><div class="none" hidden><p>No match found in {e(n)}.</p><a class="btn" href="contact.html">Ask us to source it</a></div>{note}</section>'
    )

with open(f"{O}/js/products.js", "w", encoding="utf-8") as fp:
    fp.write("""const q=document.querySelector(".search"),rc=document.querySelector(".res-count");
if(q)q.oninput=()=>{
  const v=q.value.trim().toLowerCase();let found=0;
  document.querySelectorAll("[data-k]").forEach(c=>{c.hidden=!c.dataset.k.includes(v);if(!c.hidden)found++});
  document.querySelector(".none").hidden=found>0;
  if(rc)rc.textContent=v?`Showing ${found} of ${rc.dataset.total} ${rc.dataset.label}`:`Showing ${rc.dataset.total} ${rc.dataset.label}`;
};
""")

cert_cards = "".join(
    f'<figure class="cert-card"><img class="cert" src="images/certificates/{i}.jpg" alt="Export Certificate {i}" loading="lazy" onerror="this.closest(\'.cert-card\').remove()"><figcaption><span>Certificate #{i:02d}</span><i class="fa-solid fa-magnifying-glass-plus" aria-hidden="true"></i></figcaption></figure>'
    for i in range(1, 11)
)
page(
    "certificates.html",
    "Certificates",
    banner("Certifications & Compliance", "Verified Indian export registrations and quality documentation for smooth customs clearance.", "Trusted Export Standards", "images/banners/certificates.jpg")
    + f'''<section class="cert-pillars"><div class="grid">
<div><i class="fa-solid fa-file-shield why-icon"></i><h3>Registered Exporter</h3><p>Compliant with Indian foreign trade and agricultural export regulations.</p></div>
<div><i class="fa-solid fa-microscope why-icon"></i><h3>Quality &amp; Phytosanitary</h3><p>Lab testing, fumigation, and phytosanitary certificates arranged per destination.</p></div>
<div><i class="fa-solid fa-stamp why-icon"></i><h3>Customs Ready</h3><p>Certificate of Origin, packing lists, and commercial invoices prepared accurately.</p></div>
</div></section>
<section class="cert-gallery"><h2>Our official documents</h2><p class="lead-sub">Click any certificate below to view it in full size. Need attested PDF copies for your import permit? <a href="contact.html">Contact us</a>.</p><div class="grid cert-grid">{cert_cards}</div></section>
<div id="lb" class="lb" hidden><button type="button" class="lb-close" aria-label="Close">&times;</button><img alt="Certificate preview"></div>'''
)

F = ''.join(
    f'<label>{l}<input name="{k}" type="{t}" placeholder="{ph}" {r}></label>'
    for l, k, t, ph, r in [
        ("Your name *", "name", "text", "Full name", "required"),
        ("Company", "company", "text", "Company / Importer name", ""),
        ("Email *", "email", "email", "you@company.com", "required"),
        ("Phone / WhatsApp *", "phone", "tel", "+971 / +44 / +1 ...", "required"),
        ("Country / Port *", "country", "text", "e.g. UAE, Jebel Ali Port", "required"),
        ("Product *", "product", "text", "e.g. 1121 Basmati Rice, Cumin", "required"),
        ("Quantity", "quantity", "text", "e.g. 1 x 20ft container / 500 kg", ""),
        ("Packing preference", "packing", "text", "e.g. 25 kg PP bags / Retail", ""),
    ]
)
page(
    "contact.html",
    "Contact us",
    banner("Contact Us", "Share your product list, quantity, and destination port for a fast export quotation.", "Get in Touch · Quick Response", "images/banners/contact.jpg")
    + f'''<section class="contact-cards"><div class="grid">
<div class="c-box"><i class="fa-solid fa-phone why-icon"></i><h3>Call or WhatsApp</h3><p><a href="tel:+919725595025">+91 97255 95025</a></p><p><a href="tel:+919328279733">+91 93282 79733</a></p></div>
<div class="c-box"><i class="fa-solid fa-envelope why-icon"></i><h3>Email Us</h3><p><a href="mailto:info@skyexim.com">info@skyexim.com</a></p><span>We reply within 24 business hours</span></div>
<div class="c-box"><i class="fa-solid fa-location-dot why-icon"></i><h3>Head Office</h3><p>Halvad, Gujarat, India - 363351</p><span>Mon – Sat · 9:00 AM – 7:00 PM IST</span></div>
</div></section>
<section class="contact">
<div class="contact-card"><h2>Send an enquiry</h2><p class="lead-sub">Fill in your order details below and our export team will send you FOB / CIF pricing.</p><form id="f">{F}<label class="full">Message<textarea name="message" rows="4" placeholder="Any specific grade, certification, or delivery timeline..."></textarea></label><input type="checkbox" name="botcheck" hidden><button class="btn">Send enquiry <i class="fa-solid fa-paper-plane"></i></button><p id="st" role="status"></p></form></div>
<div class="map contact-card"><h2>Find us in Gujarat, India</h2><iframe title="Sky Exim location" src="https://maps.google.com/maps?q=23.008833,71.113222&z=15&output=embed" loading="lazy"></iframe><a class="btn alt map-btn" href="https://www.google.com/maps?q=23.008833,71.113222" target="_blank" rel="noopener"><i class="fa-solid fa-map-location-dot"></i> Open in Google Maps</a></div>
</section>'''
)

with open(f"{O}/css/style.css", "w", encoding="utf-8") as fp:
    fp.write('''
:root{--navy:#0F4D38;--sky:#A87F22;--sun:#C99A2E;--bg:#F8FAF8}
*{box-sizing:border-box}
html{scroll-behavior:smooth}
body{margin:0;background:#F8FAF8;color:#08291E;font:17px/1.6 Archivo,sans-serif}
h1,h2,h3,.logo,.marquee,.stats b{font-family:'Poppins',sans-serif;font-weight:800;text-transform:none;letter-spacing:-.02em;color:var(--navy);line-height:1.12}
h1{font-size:clamp(2.2rem,4.6vw,4rem);max-width:15ch;margin:.3em 0}
h2{font-size:clamp(1.7rem,3vw,2.5rem);margin-top:0}
h2::after{content:"";display:block;width:90px;height:4px;margin-top:12px;background:linear-gradient(90deg,#C99A2E,#E6C36A,transparent)}
a{color:var(--navy)}
header,section{padding:24px 6vw}
section{padding:56px 6vw}

.topbar{display:flex;justify-content:space-between;flex-wrap:wrap;gap:8px;padding:8px 6vw;background:#08291E;color:#F8FAF8;font-size:.88rem}
.topbar a{color:#F8FAF8;text-decoration:none;margin-left:22px}
.topbar a:hover{color:var(--sun)}
.topbar i{color:var(--sun);margin-right:5px}

header{display:flex;justify-content:space-between;align-items:center;flex-wrap:wrap;gap:16px;position:sticky;top:0;z-index:5;padding:10px 6vw;background:#F8FAF8f2;backdrop-filter:blur(12px);border-bottom:3px solid var(--sun);transition:padding .3s}
header.small{padding-top:2px;padding-bottom:2px}
.logo{font-size:1.7rem;font-weight:800;text-decoration:none}
.logo b{color:var(--sky)}
.logo img{height:74px;vertical-align:middle;display:block;transition:height .3s}
header.small .logo img{height:56px}
.logo.has{font-size:0}

nav{display:flex;gap:4px;background:#fff;border:1px solid #D3E1DA;border-radius:40px;padding:6px;box-shadow:0 6px 18px #0F4D3814}
nav a{margin:0;padding:8px 18px;border-radius:30px;font-weight:600;text-decoration:none;color:#0F4D38;transition:background .25s,color .25s}
nav a:hover{background:#EAF1ED;color:#A87F22}
nav a[aria-current]{border:0;background:#0F4D38;color:#F8FAF8}
header .quote{margin:0;background:transparent;border:2px solid #0F4D38;color:#0F4D38}
header .quote:hover{background:#0F4D38;border-color:#0F4D38;color:#F8FAF8}
#menu{display:none}

.btn{position:relative;overflow:hidden;display:inline-block;background:#0F4D38;color:#F8FAF8;border:2px solid #0F4D38;border-radius:40px;padding:12px 26px;font:600 1rem Archivo,sans-serif;text-decoration:none;cursor:pointer;margin:6px 8px 0 0;transition:transform .2s,background .2s,border-color .2s,color .2s}
.btn:hover{transform:translateY(-2px);background:#C99A2E;border-color:#C99A2E;color:#08291E}
.btn.alt,.btn.line{background:transparent;border-color:#A87F22;color:#0F4D38}
.btn.line{padding:11px 26px}

.fx{position:relative;background:#F8FAF8;font-family:Archivo,sans-serif}
.scene{--edge:52%;--line:88%;position:sticky;overflow:hidden;isolation:isolate;background:linear-gradient(#F8FAF8 var(--line),#08291E var(--line))}
.scene video{position:absolute;max-width:none;mix-blend-mode:multiply}
.giant{position:absolute;top:var(--edge);left:0;font:800 calc(270*var(--u))/.8 Poppins,sans-serif;color:#E6EDE9;white-space:nowrap;mix-blend-mode:darken;pointer-events:none}
.tone{position:absolute;inset:0;background:#08291E;mix-blend-mode:lighten;pointer-events:none}
.spd{position:absolute;left:calc(26*var(--u));top:calc(52*var(--u));font:400 calc(10.5*var(--u)) 'JetBrains Mono',monospace;color:#0F4D38;opacity:0}
.settled .spd{opacity:1}
.band{position:absolute;top:var(--edge);bottom:0;left:0;right:0;color:#F8FAF8}
.strip{position:absolute;top:calc(76*var(--u));left:0;display:flex;gap:calc(120*var(--u));width:max-content}
.lead{display:flex;gap:calc(64*var(--u))}
.head{font:800 calc(58*var(--u))/1.02 'Poppins',sans-serif;white-space:nowrap}
.head em{font-style:normal;color:#A87F22}
.intro{width:calc(250*var(--u));font-size:calc(12*var(--u));color:#F8FAF8a6}
.intro p{margin:0 0 1em}
.svc{width:calc(270*var(--u));margin-left:calc(-120*var(--u));padding:0 calc(30*var(--u));border-left:1px solid #A87F2255}
.lead+.svc{margin:0;border:0}
.svc svg{width:calc(38*var(--u));height:calc(38*var(--u));fill:none;stroke:#A87F22;stroke-width:1.4;stroke-linejoin:round;stroke-linecap:round}
.svc b,.svc p{display:block;background-image:linear-gradient(90deg,#F8FAF8 calc(var(--s,0%) - 34%),#C99A2E calc(var(--s,0%) - 18%),#A87F22 calc(var(--s,0%) - 6%),transparent calc(var(--s,0%) + 26%));-webkit-background-clip:text;background-clip:text;color:transparent}
.svc b{font:800 calc(24*var(--u))/1.15 'Poppins',sans-serif;margin-top:calc(20*var(--u))}
.svc p{font-size:calc(12.4*var(--u))}
.pill{position:absolute;left:50%;bottom:calc(36*var(--u));transform:translate(-50%,24px);opacity:0;transition:.4s;border:1px solid #A87F22;border-radius:40px;padding:.9em 2em;color:#F8FAF8;text-decoration:none;text-transform:uppercase;letter-spacing:.1em;font-size:max(11px,calc(10*var(--u)));white-space:nowrap}
.pill:hover{background:#C99A2E;border-color:#C99A2E;color:#08291E}
.settled .pill{opacity:1;transform:translate(-50%,0)}
.phone .giant{font-size:calc(180*var(--u))}.phone .spd{font-size:11px;left:20px;top:22px}.phone .strip{top:calc(44*var(--u));gap:calc(56*var(--u));padding-left:22px}.phone .lead{flex-direction:column;gap:12px}.phone .head{font-size:calc(46*var(--u))}.phone .intro{width:calc(300*var(--u));font-size:calc(13*var(--u))}.phone .svc{width:calc(250*var(--u));margin-left:calc(-56*var(--u))}.phone .lead+.svc{margin:0}.phone .svc p{font-size:calc(13*var(--u))}

.hero{display:grid;grid-template-columns:1.1fr 1fr;gap:48px;align-items:center;min-height:calc(100vh - 120px);padding-top:44px;scroll-margin-top:120px;color:#EEF5F1;background:radial-gradient(circle at 90% 10%,#C99A2E55,transparent 42%),radial-gradient(circle at 0 100%,#2A7A5D66,transparent 45%),linear-gradient(135deg,#08291E,#0F4D38 55%,#17654B)}
.hero h1{color:#fff;margin-top:0}
.hero h1::after{content:"";display:block;width:120px;height:5px;margin-top:18px;border-radius:4px;background:linear-gradient(90deg,#C99A2E,#E6C36A)}
.kicker{display:inline-block;margin-bottom:18px;padding:6px 18px;border:1px solid #C99A2E88;border-radius:30px;color:#E6C36A;font-weight:600;background:#ffffff0d}
.hero .btn{background:linear-gradient(120deg,#C99A2E,#E6C36A);color:#08291E;border-color:#A87F22}
.hero .btn.alt{background:transparent;color:#F8FAF8;border:2px solid #C99A2E;padding:11px 26px}
.sea{position:relative;height:420px;margin:0;overflow:hidden;border:6px solid #C99A2E;border-radius:200px 200px 24px 24px;background:linear-gradient(#EAF1ED,#F8FAF8);box-shadow:0 20px 50px #0F4D3822}
.sea:has(video){height:auto;background:none;border-radius:16px}
.sea:has(video)>i,.sea:has(video)>div{display:none}
.sea video{position:static;display:block;width:100%;height:auto;object-fit:contain}
.sun{position:absolute;right:12%;top:40px;width:80px;height:80px;border-radius:50%;background:var(--sun);animation:glow 4s ease-in-out infinite}
@keyframes glow{50%{box-shadow:0 0 0 22px #C99A2E33;transform:translateY(-10px)}}
.ship{position:absolute;bottom:80px;width:240px;height:45px;background:var(--navy);border-radius:4px 4px 60px 20px;animation:sail 22s linear infinite}
.ship i{position:absolute;bottom:45px;width:48px;height:34px;background:#A87F22;left:20px}
.ship i:nth-child(2){left:72px;background:#C99A2E}.ship i:nth-child(3){left:124px;background:#A87F22}.ship i:nth-child(4){left:72px;bottom:81px;background:#C99A2E}
.wave{position:absolute;bottom:0;left:0;right:0;height:110px;background:transparent}
.wave::before,.wave::after{content:"";position:absolute;bottom:0;left:0;width:200%;height:100%;background:url("data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 400 100' preserveAspectRatio='none'%3E%3Cpath d='M0 30Q100 0 200 30T400 30V100H0Z' fill='%2317654B'/%3E%3C/svg%3E") 0 0/50% 100% repeat-x;animation:flow 7s linear infinite}
.wave::after{opacity:.5;height:118%;animation-duration:11s;animation-direction:reverse}
@keyframes sail{from{left:-260px}to{left:100%}}
@keyframes flow{to{transform:translateX(-50%)}}

.stats{display:grid;grid-template-columns:repeat(3,1fr);gap:0;margin:40px 6vw 0;padding:0;background:#fff;color:#08291E;border:1px solid #A87F2255;border-radius:20px;box-shadow:0 18px 40px #08291E14}
.stats p{display:grid;grid-template-columns:auto 1fr;column-gap:18px;align-items:center;text-align:left;margin:0;padding:28px 30px;border-left:1px solid #A87F2233}
.stats p:first-child{border:0}
.stats i{grid-row:span 2;width:58px;height:58px;display:grid;place-items:center;border-radius:50%;background:#0F4D38;color:#C99A2E;font-size:1.4rem}
.stats b{color:#0F4D38;font-size:clamp(1.6rem,2.6vw,2.6rem);line-height:1.2}
.stats span{color:#7A5C12;font-weight:500}

.why{background:linear-gradient(135deg,#08291E,#17654B)}
.why h2{color:#fff}
.why .grid>div{background:#ffffff0f;color:#EEF5F1;padding:26px;border-radius:16px;border:1px solid #C99A2E55;border-top:4px solid #C99A2E;transition:transform .25s,border-color .25s}
.why .grid>div:hover{transform:translateY(-4px);border-color:#C99A2E}
.why .grid h3{color:#E6C36A;margin-top:0}

.lead-sub{max-width:60ch;margin:-8px 0 28px;color:#47584F}
.grid{display:grid;grid-template-columns:repeat(auto-fill,minmax(230px,1fr));gap:28px}
.grid .card{display:flex;flex-direction:column;text-decoration:none;color:inherit;background:linear-gradient(#fff,#F8FAF8);border:1px solid #D3E1DA;border-radius:18px;padding:12px 12px 18px;box-shadow:0 10px 26px #08291E14;transition:transform .25s,box-shadow .25s,border-color .25s}
.grid .card:hover{transform:translateY(-6px);border-color:#C99A2E;box-shadow:0 22px 42px #08291E30}
.card h3{margin:12px 0 4px;font-size:1.15rem}
.card p{margin:0;color:#47584F;font-size:.95rem}
.catalog-home .card p{margin-top:auto;padding-top:8px}
.count{display:inline-block;margin-top:10px;padding:3px 14px;border-radius:20px;background:#EAF1ED;color:#7A5C12;font-weight:600;font-size:.85rem;align-self:flex-start}
article.card a{display:inline-block;margin-top:6px;font-weight:600;color:#7A5C12}

.ph{position:relative;aspect-ratio:4/3;border-radius:16px;overflow:hidden;background:linear-gradient(135deg,#EAF1ED,#D3E1DA);display:grid;place-items:center;text-align:center;padding:12px}
.ph img{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;transition:transform .4s}
.card:hover img{transform:scale(1.06)}

.cert{width:100%}.narrow{max-width:850px}.note{font-size:.85rem}.none{text-align:center}
.search{display:block;max-width:520px;margin:0 auto 32px;padding:14px 24px;border-radius:40px;border:1px solid #D3E1DA;box-shadow:0 8px 22px #0F4D3814}
nav.chips,nav.chips.open{display:flex;flex-wrap:wrap;justify-content:center;width:auto;background:none;border:0;box-shadow:none;margin-bottom:24px;gap:8px}
nav.chips a{background:#fff;border:1px solid #D3E1DA;font-size:.95rem}
nav.chips a.on{background:#0F4D38;color:#fff}

form{display:grid;grid-template-columns:1fr 1fr;gap:16px}
label{display:grid;font-weight:600}
input,textarea{font:inherit;padding:11px;border:1px solid #D3E1DA;border-radius:8px;width:100%}
.full,form .btn,#st{grid-column:1/-1}
.contact{display:grid;grid-template-columns:1.2fr 1fr;gap:40px}
.contact h1{margin-top:0}
.map{display:flex;flex-direction:column;gap:10px}
.map iframe{flex:1;width:100%;min-height:420px;border:1px solid #D3E1DA;border-radius:18px}

.cta{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:24px;margin:56px 6vw;padding:44px 48px;border-radius:24px;color:#fff;border:1px solid #C99A2E;background:radial-gradient(circle at 100% 0,#C99A2E66,transparent 45%),linear-gradient(120deg,#08291E,#17654B);box-shadow:0 20px 44px #0F4D3833}
.cta h2{color:#fff;margin:0}.cta p{margin:10px 0 0}.cta .btn{color:#F8FAF8;border-color:#A87F22}

footer{display:grid;grid-template-columns:1.4fr 1fr 1.2fr 1fr;gap:36px;padding:44px 6vw 90px;background:linear-gradient(160deg,#0F4D38,#08291E);color:#EEF5F1;border-top:4px solid #C99A2E}
footer h3{color:var(--sun);margin-top:0;font-size:1.2rem}
footer a{display:flex;align-items:center;gap:10px;color:#fff;text-decoration:none;margin-bottom:10px;transition:color .2s}
footer a:hover{color:var(--sun)}
footer i{color:var(--sun);width:20px;text-align:center}
.social a:hover i{transform:scale(1.15)}
.social i{width:38px;height:38px;line-height:38px;border-radius:50%;background:#ffffff18;font-size:1.1rem}

.wa{position:fixed;right:18px;bottom:18px;background:#128c4a;color:#fff;padding:12px 20px;border-radius:40px;text-decoration:none;z-index:10}

.about-top{padding:110px 6vw;color:#fff;text-align:center;background:radial-gradient(circle at 85% 15%,#C99A2E55,transparent 40%),radial-gradient(circle at 10% 90%,#C99A2E33,transparent 35%),linear-gradient(120deg,#0F4D38,#17654B)}
.about-top h1{color:#fff;margin:0 auto 16px;max-width:18ch}.about-top p{max-width:60ch;margin:auto;font-size:1.15rem}
.about-top.has-bg{position:relative;overflow:hidden}
.about-top .banner-bg{position:absolute;inset:0;width:100%;height:100%;object-fit:cover;z-index:0}
.about-top:has(.banner-bg)::before{content:"";position:absolute;inset:0;background:rgba(0,0,0,.58);z-index:1}
.about-top.has-bg>*:not(.banner-bg){position:relative;z-index:2}
.team{text-align:center}.team h2::after,.about-top+section h2::after{margin-inline:auto}.team>div{display:flex;flex-wrap:wrap;justify-content:center;gap:40px;margin-top:32px}
.founder{width:320px;background:#fff;border:1px solid #D3E1DA;border-radius:18px;padding:14px 14px 22px;box-shadow:0 14px 34px #0F4D3818;transition:transform .25s}
.founder:hover{transform:translateY(-8px)}
.founder .ph{width:100%;height:auto;aspect-ratio:4/5;padding:0;border:3px solid var(--sun);border-radius:10px}
.founder .ph img{object-position:top}
.founder h3{margin:18px 0 2px}.founder p{margin:0;color:#7A5C12;font-weight:600}
.steps{list-style:none;padding:0;display:grid;grid-template-columns:repeat(auto-fit,minmax(210px,1fr));gap:22px;counter-reset:s}
.steps li{counter-increment:s;position:relative;background:#fff;border-radius:18px;padding:24px;border:1px solid #D3E1DA;border-top:5px solid var(--sun)}
.steps li::before{content:counter(s);display:grid;place-items:center;width:46px;height:46px;border-radius:50%;background:var(--sun);font-weight:700;color:#0F4D38}
.steps h3{margin-bottom:6px}
.story{display:grid;grid-template-columns:1.2fr 1fr;gap:56px;align-items:center}.story p{font-size:1.1rem}
.badge{background:#fff;border-radius:24px;padding:48px;border:1px solid #D3E1DA;box-shadow:18px 18px 0 #EAF1ED}.badge img{width:100%;display:block}
.mv{display:grid;grid-template-columns:1fr 1fr;gap:24px}.mv article{background:#08291E;color:#EEF5F1;border-radius:22px;padding:36px;border-bottom:6px solid var(--sun)}.mv h2{color:#fff}.mv p{font-size:1.15rem;margin-bottom:0}

.hero>div>*{animation:up .8s ease backwards}.hero>div>p{animation-delay:.18s}.hero>div>a{animation-delay:.34s}.about-top>*{animation:up .9s ease backwards}.about-top p{animation-delay:.2s}
@keyframes up{from{opacity:0;transform:translateY(40px)}}
.pre{opacity:0}.in{animation:up .8s cubic-bezier(.2,.7,.2,1) backwards}

.about-pills{display:flex;flex-wrap:wrap;justify-content:center;gap:12px;margin-top:28px}
.about-pills span{display:inline-flex;align-items:center;gap:8px;padding:8px 18px;border-radius:30px;background:#ffffff14;border:1px solid #C99A2E66;color:#E6C36A;font-size:.92rem;font-weight:500}
.story-actions{margin-top:20px}
.story-side{display:grid;gap:20px}
.facts{display:grid;grid-template-columns:1fr 1fr;gap:14px}
.facts div{background:#fff;border:1px solid #D3E1DA;border-radius:16px;padding:16px 18px;box-shadow:0 8px 20px #08291E0d}
.facts b{display:block;font-family:'Poppins',sans-serif;font-weight:800;font-size:1.15rem;color:#0F4D38;letter-spacing:-.01em}
.facts span{font-size:.88rem;color:#7A5C12}
.mv-icon,.why-icon{display:grid;place-items:center;width:52px;height:52px;border-radius:14px;background:#C99A2E22;color:#C99A2E;font-size:1.35rem;margin-bottom:18px;border:1px solid #C99A2E55}
.lead-sub.center{margin-inline:auto;text-align:center}
.founder .role{display:inline-block;margin:4px 0 10px;padding:3px 12px;border-radius:20px;background:#EAF1ED;color:#7A5C12;font-size:.82rem;font-weight:600;text-transform:uppercase;letter-spacing:.04em}
.founder .bio{font-size:.94rem;color:#47584F;font-weight:400;line-height:1.5}
.steps li::before{display:none}
.step-tag{display:inline-block;margin-bottom:12px;padding:4px 12px;border-radius:20px;background:#0F4D38;color:#C99A2E;font:600 .8rem 'JetBrains Mono',monospace;text-transform:uppercase}

.search-bar{display:flex;flex-wrap:wrap;justify-content:space-between;align-items:center;gap:16px;margin-bottom:28px}
.search-wrap{position:relative;flex:1;min-width:260px;max-width:520px}
.search-wrap i{position:absolute;left:20px;top:50%;transform:translateY(-50%);color:#7A5C12}
.search-wrap .search{margin:0;max-width:none;padding-left:48px}
.res-count{margin:0;color:#7A5C12;font-size:.95rem;font-weight:600}
.card-foot{display:flex;justify-content:space-between;align-items:center;margin-top:auto;padding-top:14px}
.card-foot .count{margin:0}
.card-foot .go{font-weight:600;font-size:.9rem;color:#0F4D38;transition:transform .2s,color .2s}
.card:hover .go{color:#A87F22;transform:translateX(4px)}
.crumb{display:flex;align-items:center;gap:8px;margin-bottom:20px;font-size:.92rem;color:#7A5C12;background:none;border:0;box-shadow:none;padding:0}
.crumb a{padding:0;color:#7A5C12;font-weight:500}.crumb a:hover{color:#0F4D38;background:none}.crumb b{color:#0F4D38}
.prod-card h3{margin-bottom:14px}
.prod-actions{display:flex;align-items:center;gap:8px;margin-top:auto;padding-top:12px;border-top:1px solid #D3E1DA}
.prod-actions .q-link{flex:1;margin:0;padding:8px 14px;border-radius:30px;background:#EAF1ED;color:#0F4D38;text-decoration:none;text-align:center;font-size:.9rem;font-weight:600;transition:background .2s,color .2s}
.prod-actions .q-link:hover{background:#0F4D38;color:#F8FAF8}
.prod-actions .wa-mini{width:38px;height:38px;margin:0;display:grid;place-items:center;border-radius:50%;background:#128c4a1a;color:#128c4a;text-decoration:none;font-size:1.15rem;transition:background .2s,color .2s}
.prod-actions .wa-mini:hover{background:#128c4a;color:#fff}
.none{padding:40px 20px;background:#fff;border:1px dashed #A87F2288;border-radius:18px;margin-top:20px}
.none p{margin:0 0 14px;font-weight:600;color:#0F4D38}

.cert-pillars{padding-bottom:12px}
.cert-pillars .grid>div{background:#fff;border:1px solid #D3E1DA;border-top:4px solid var(--sun);border-radius:18px;padding:24px;box-shadow:0 10px 24px #08291E10}
.cert-pillars h3{margin:0 0 8px}.cert-pillars p{margin:0;color:#47584F;font-size:.95rem}
.cert-grid{grid-template-columns:repeat(auto-fill,minmax(260px,1fr))}
.cert-card{margin:0;background:#fff;border:1px solid #D3E1DA;border-radius:18px;padding:12px;cursor:pointer;box-shadow:0 10px 26px #08291E14;transition:transform .25s,border-color .25s,box-shadow .25s}
.cert-card:hover{transform:translateY(-6px);border-color:var(--sun);box-shadow:0 20px 38px #08291E26}
.cert-card .cert{display:block;width:100%;aspect-ratio:3/4;object-fit:cover;border-radius:12px;background:#EAF1ED}
.cert-card figcaption{display:flex;justify-content:space-between;align-items:center;padding:12px 4px 4px;font-weight:600;color:#0F4D38;font-size:.92rem}
.cert-card figcaption i{color:#A87F22}
.lb{position:fixed;inset:0;z-index:50;background:rgba(15,24,16,.88);backdrop-filter:blur(6px);display:grid;place-items:center;padding:24px}
.lb[hidden]{display:none}
.lb img{max-width:92vw;max-height:88vh;border-radius:12px;box-shadow:0 24px 60px #00000080}
.lb-close{position:absolute;top:18px;right:24px;width:44px;height:44px;border-radius:50%;border:1px solid #ffffff44;background:#08291Ecc;color:#fff;font-size:1.8rem;line-height:1;cursor:pointer}

.contact-cards{padding-bottom:0}
.contact-cards .grid{grid-template-columns:repeat(auto-fit,minmax(240px,1fr))}
.c-box{background:#fff;border:1px solid #D3E1DA;border-top:4px solid var(--sun);border-radius:18px;padding:24px;box-shadow:0 10px 24px #08291E10}
.c-box h3{margin:0 0 8px}.c-box p{margin:4px 0;font-weight:600;color:#0F4D38}.c-box a{text-decoration:none}.c-box a:hover{color:#A87F22}.c-box span{display:block;margin-top:6px;font-size:.88rem;color:#7A5C12}
.contact-card{background:#fff;border:1px solid #D3E1DA;border-radius:22px;padding:32px;box-shadow:0 14px 32px #08291E12}
.contact-card h2{font-size:1.8rem;margin-bottom:14px}
input:focus,textarea:focus{outline:none;border-color:#0F4D38;box-shadow:0 0 0 3px #0F4D3818}
.map-btn{text-align:center;margin-top:12px}

@media(max-width:1100px){header .quote{display:none}}
@media(max-width:900px){
  .hero{grid-template-columns:1fr;min-height:0}
  .sea{height:260px;border-radius:24px}
  .stats{grid-template-columns:1fr}
  .stats p{border-left:0;border-top:1px solid #A87F2233}
  .contact{grid-template-columns:1fr}.map iframe{min-height:300px}
  footer{grid-template-columns:1fr 1fr}
}
@media(max-width:800px){.story,.mv{grid-template-columns:1fr}.about-top{padding:60px 6vw}}
@media(max-width:760px){
  section{padding:36px 5vw}.logo img{height:58px}
  .topbar{justify-content:center}.topbar>span:first-child{display:none}.topbar a{margin:0 8px}
  #menu{display:block;background:#0F4D38;color:#fff;border:0;border-radius:30px;padding:9px 20px;font:600 1rem Archivo,sans-serif}
  nav{display:none;width:100%;border-radius:18px}nav.open{display:grid}nav a{margin:8px 0}
  form{grid-template-columns:1fr}
}
@media(max-width:600px){.cta{padding:30px 22px;margin:32px 5vw}footer{grid-template-columns:1fr}}
@media(prefers-reduced-motion:reduce){*{animation:none!important;transition:none!important}.ship{left:30%}}

header .logo img{height:46px}header.small .logo img{height:38px}.flogo{display:block;width:220px;max-width:100%}
@media(max-width:760px){header .logo img,header.small .logo img{height:34px}}

/* glass effect */
body{background:radial-gradient(circle at 8% 20%,#C99A2E26,transparent 32%),radial-gradient(circle at 92% 55%,#0F4D3826,transparent 36%),radial-gradient(circle at 30% 90%,#C99A2E1f,transparent 34%),#F8FAF8 fixed}
header{background:#ffffff99;backdrop-filter:blur(18px) saturate(160%);border-bottom:1px solid #C99A2E55;box-shadow:0 8px 30px #08291E12}
nav{background:#ffffff66;border:1px solid #ffffffaa}
.topbar{background:linear-gradient(90deg,#08291E,#0F4D38,#08291E)}

.grid .card,.founder,.steps li,.facts div,.c-box,.contact-card,.cert-card,.badge,.stats{background:#ffffff8c;border:1px solid #ffffffd9;box-shadow:0 12px 34px #08291E14,inset 0 0 0 1px #C99A2E26}
.founder,.c-box,.contact-card,.badge,.stats{backdrop-filter:blur(14px)}
.grid .card:hover,.founder:hover,.steps li:hover,.c-box:hover{background:#ffffffd9;box-shadow:0 24px 48px #08291E26,inset 0 0 0 1px #C99A2E}
.steps li,.c-box,.facts div{transition:transform .25s,box-shadow .25s,background .25s}
.steps li:hover,.c-box:hover,.facts div:hover{transform:translateY(-5px)}

.why .grid>div{background:linear-gradient(145deg,#ffffff1f,#ffffff08);backdrop-filter:blur(12px);border:1px solid #ffffff2e;border-top:3px solid #C99A2E}
.hero>div:first-child{padding:36px;border-radius:28px;background:#ffffff0d;backdrop-filter:blur(12px);border:1px solid #ffffff24;box-shadow:0 24px 50px #0004}
.mv article{background:linear-gradient(145deg,#0F4D38ee,#08291Eee);box-shadow:inset 0 0 0 1px #ffffff1f,0 18px 40px #08291E33}
.cta{box-shadow:0 26px 60px #08291E40,inset 0 0 0 1px #ffffff1f}
.about-pills span{backdrop-filter:blur(10px)}
.wa{background:#128c4ad9;backdrop-filter:blur(10px);box-shadow:0 10px 26px #128c4a55}
input,textarea{background:#ffffffb3}
@media(max-width:760px){.hero>div:first-child{padding:22px}nav.open{background:#fffffff2}}
@media(min-width:901px){
  .hero{grid-template-columns:1fr 1fr;align-items:stretch;align-content:center}
  .hero .sea{height:auto;min-height:0;margin:0;border-radius:28px}
  .hero .sea video{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}
}
''')

if not os.path.exists(f"{O}/js/main.js"):
    with open(f"{O}/js/main.js", "w", encoding="utf-8") as fp:
        fp.write('''// Get a free key at web3forms.com using info@skyexim.com and paste it here
const ACCESS_KEY = "YOUR_ACCESS_KEY";
const m=document.getElementById("menu");
m.onclick=()=>m.setAttribute("aria-expanded",document.querySelector("nav").classList.toggle("open"));
const f=document.getElementById("f");
if(f){
  f.product.value=new URLSearchParams(location.search).get("product")||"";
  f.onsubmit=async ev=>{
    ev.preventDefault();
    const st=document.getElementById("st"),data=new FormData(f);
    data.append("access_key",ACCESS_KEY);data.append("subject","New enquiry from Sky Exim website");
    st.textContent="Sending...";
    try{
      const r=await fetch("https://api.web3forms.com/submit",{method:"POST",body:data});
      if(!(await r.json()).success)throw 0;
      st.textContent="Enquiry sent. We will reply soon.";f.reset();
    }catch{st.textContent="Could not send. Please email info@skyexim.com or WhatsApp +91 97255 95025.";}
  };
}''')

with open(f"{O}/IMAGE-NAMES.txt", "w", encoding="utf-8") as fp:
    fp.write("\n".join(slug(x) + ".jpg" for c in C for x in c[2].split("|")))

with open(f"{O}/images/certificates/README.txt", "w", encoding="utf-8") as fp:
    fp.write("Save certificates as 1.jpg, 2.jpg ... up to 10.jpg")