"""Génère le site statique Nette Guinée (design 1 Tricolore Pro, logo 3 Signal).
Usage : python3 build.py <dossier_sortie>
"""
import os, sys, shutil, json, html

OUT = sys.argv[1]
SRC = os.path.dirname(os.path.abspath(__file__))
SITE_URL = "https://netteguinee.com"
TEL1, TEL2 = "+224 621 37 89 85", "+224 622 26 55 53"
TEL1_RAW, TEL2_RAW = "+224621378985", "+224622265553"
WHATSAPP = "224621378985"
EMAIL = "obakayoko69@gmail.com"

# Liens réseaux sociaux du client : à compléter (laisser "#" tant qu'ils ne sont pas connus)
SOCIAL = [
    ("facebook", "Facebook", "#"),
    ("x", "X (Twitter)", "#"),
    ("tiktok", "TikTok", "#"),
    ("instagram", "Instagram", "#"),
    ("youtube", "YouTube", "#"),
]

ICONS = {
 "facebook": '<path d="M14 8h3V4h-3c-2.8 0-4 1.8-4 4.3V10H7v4h3v8h4v-8h3l1-4h-4V8.6c0-.4.3-.6.6-.6z"/>',
 "x": '<path d="M4 4l7.2 9.4L4.3 20h2l5.8-5.4L16.4 20H20l-7.6-9.9L18.9 4h-2l-5.3 4.9L8 4z"/>',
 "tiktok": '<path d="M15 3c.4 2.4 1.9 4 4.5 4.3v3.2c-1.7 0-3.2-.5-4.5-1.4v6.4c0 3.3-2.6 5.5-5.6 5.5-3.1 0-5.4-2.4-5.4-5.4 0-3.3 2.8-5.8 6.3-5.3v3.3c-1.4-.4-3 .5-3 2 0 1.2.9 2.1 2.1 2.1 1.3 0 2.3-.9 2.3-2.6V3z"/>',
 "instagram": '<path d="M8 3h8a5 5 0 015 5v8a5 5 0 01-5 5H8a5 5 0 01-5-5V8a5 5 0 015-5zm0 2a3 3 0 00-3 3v8a3 3 0 003 3h8a3 3 0 003-3V8a3 3 0 00-3-3zm4 3.5a3.5 3.5 0 110 7 3.5 3.5 0 010-7zm0 2a1.5 1.5 0 100 3 1.5 1.5 0 000-3zM17 6a1 1 0 110 2 1 1 0 010-2z"/>',
 "youtube": '<path d="M21.6 7.2c-.2-.9-.9-1.6-1.8-1.8C18.2 5 12 5 12 5s-6.2 0-7.8.4c-.9.2-1.6.9-1.8 1.8C2 8.8 2 12 2 12s0 3.2.4 4.8c.2.9.9 1.6 1.8 1.8C5.8 19 12 19 12 19s6.2 0 7.8-.4c.9-.2 1.6-.9 1.8-1.8.4-1.6.4-4.8.4-4.8s0-3.2-.4-4.8zM10 15V9l5.2 3z"/>',
 "whatsapp": '<path d="M12 2a10 10 0 00-8.6 15.1L2 22l5-1.3A10 10 0 1012 2zm0 18.2c-1.5 0-3-.4-4.2-1.2l-.3-.2-3 .8.8-2.9-.2-.3A8.2 8.2 0 1112 20.2zm4.5-6.1c-.2-.1-1.5-.7-1.7-.8-.2-.1-.4-.1-.6.1l-.8 1c-.1.2-.3.2-.5.1-.7-.3-1.4-.7-2-1.3-.6-.5-1-1.1-1.3-1.7-.1-.2 0-.4.1-.5l.4-.5.3-.4v-.5l-.8-1.9c-.2-.5-.4-.4-.6-.4h-.5c-.2 0-.5.1-.7.3-.6.6-.9 1.4-.9 2.2 0 .9.4 1.8 1 2.6 1.1 1.6 2.5 2.8 4.2 3.5 1.6.6 2.2.6 3 .5.5-.1 1.5-.6 1.7-1.2.2-.6.2-1.1.2-1.2-.1-.1-.3-.2-.5-.3z"/>',
 "link": '<path d="M10 14a4 4 0 005.7 0l3-3a4 4 0 00-5.7-5.7l-1 1 1.4 1.4 1-1a2 2 0 012.9 2.9l-3 3a2 2 0 01-2.9 0zm4-4a4 4 0 00-5.7 0l-3 3a4 4 0 005.7 5.7l1-1-1.4-1.4-1 1a2 2 0 01-2.9-2.9l3-3a2 2 0 012.9 0z"/>',
}

def icon(name, size=18):
    return f'<svg viewBox="0 0 24 24" width="{size}" height="{size}" fill="currentColor" aria-hidden="true">{ICONS[name]}</svg>'

NAV = [
    ("index.html", "Accueil"),
    ("a-propos.html", "À propos"),
    ("services.html", "Services"),
    ("realisations.html", "Réalisations"),
    ("evenements.html", "Événements"),
    ("publicite.html", "Publicité"),
    ("actualites.html", "Actualités"),
    ("contact.html", "Contact"),
]

SERVICES = [
 ("communication", "Communication", "01-service-communication", "Stratégie, identité visuelle, relations presse et supports imprimés.",
  ["Stratégie de communication et plan média", "Identité visuelle, charte graphique et logo", "Relations presse et communiqués", "Supports imprimés : affiches, flyers, kakémonos"]),
 ("audiovisuel", "Audiovisuel", "photos/cadreur-evenement", "Spots TV et radio, films institutionnels, captation et montage.",
  ["Spots publicitaires TV et radio", "Films institutionnels et documentaires", "Captation multicaméra d'événements", "Montage, étalonnage et motion design"]),
 ("marketing", "Marketing", "03-service-marketing", "Campagnes digitales, réseaux sociaux et activations terrain.",
  ["Gestion des réseaux sociaux", "Campagnes publicitaires en ligne", "Activations et animations terrain", "Études et suivi des résultats"]),
 ("evenementiel", "Événementiel", "04-service-evenementiel-gala", "Lancements, conférences, galas et concerts, de la logistique à la scène.",
  ["Conception et scénographie", "Son, lumière, écrans LED et scène", "Accueil, logistique et protocole", "Couverture photo et vidéo"]),
 ("regie-publicitaire", "Régie publicitaire", "05-service-regie-publicitaire", "Vente d'espaces : affichage, médias partenaires, écrans et digital.",
  ["Affichage urbain et grands formats", "Écrans LED et affichage digital", "Espaces radio, TV et presse partenaires", "Bilan de campagne"]),
 ("spectacles", "Diffusion de spectacles", "06-service-spectacles-live", "Production et diffusion de concerts et de spectacles vivants.",
  ["Production de concerts et tournées", "Billetterie et promotion", "Diffusion et captation live", "Accompagnement des artistes"]),
]

WORKS = [
 ("Audiovisuel", "Tournage d'un spot TV", "photos/cadreur-evenement"),
 ("Événementiel", "Lancement de produit", "07-realisation-lancement-produit"),
 ("Spectacle", "Concert live", "06-service-spectacles-live"),
 ("Événementiel", "Gala d'entreprise", "04-service-evenementiel-gala"),
 ("Audiovisuel", "Post-production vidéo", "photos/operateur"),
 ("Spectacle", "Festival culturel", "09-realisation-festival"),
]

EVENTS = [
 ("12", "DÉC", "Grand concert de fin d'année", "Conakry, 20 h"),
 ("31", "DÉC", "Réveillon live", "Kaloum, 22 h"),
 ("20", "JAN", "Forum des annonceurs", "Conakry, 9 h"),
]

ARTICLES = [
 ("gala-des-entrepreneurs-retour-en-images", "Retour en images sur le gala des entrepreneurs", "Événement", "2026-11-24", "24 novembre 2026", "04-service-evenementiel-gala",
  "Retour sur une soirée de gala organisée par Nette Guinée : scénographie, son et lumière, captation vidéo."),
 ("coulisses-tournage-spot-tv", "Les coulisses du tournage d'un spot TV", "Audiovisuel", "2026-11-15", "15 novembre 2026", "photos/cadreur-evenement",
  "De l'écriture au montage, découvrez les étapes de production d'un spot publicitaire en Guinée."),
 ("annoncer-sur-les-ecrans-urbains", "Cinq raisons d'annoncer sur les écrans urbains", "Conseil", "2026-11-02", "2 novembre 2026", "05-service-regie-publicitaire",
  "Visibilité, ciblage, souplesse : pourquoi l'affichage digital est un atout pour les annonceurs à Conakry."),
]

# Partenaires : (nom, site, chemin du logo ou None)
PARTNERS = [
    ("ConforDev", "https://confordev.com", "images/partenaires/confordev.png"),
    ("Broadlio", "https://broadlio.com", "images/partenaires/broadlio.png"),
    ("West Africa TV", "#", "assets/partenaires/west-africa-tv.jpg"),  # lien à fournir
    ("Africasport TV", "#", "assets/partenaires/africasport-tv.jpg"),  # lien à fournir
    ("Irigo", "#", None),  # logo et lien à fournir
]

def partners_block(title="Nos partenaires"):
    cards = ""
    for n, u, logo in PARTNERS:
        pic = f'<img src="{logo}" alt="Logo {n}" loading="lazy">' if logo else f'<span class="p-mono" aria-hidden="true">{n}</span>'
        ext = ' target="_blank" rel="noopener"' if u != "#" else ""
        cards += f'<a class="partner" href="{u}"{ext}><span class="p-logo">{pic}</span><span class="p-name">{n}</span></a>'
    return f'''<section class="sec partners-sec" id="partenaires"><div class="wrap">
<div class="sec-head"><h2>{title}</h2></div>
<div class="partners">{cards}</div></div></section>'''

def src(name):
    # photos réelles du client dans photos/, visuels Higgsfield dans images/
    return f"{name}.jpg" if name.startswith("photos/") else f"images/{name}.jpg"

def img(name, alt, cls="", eager=False):
    load = 'eager" fetchpriority="high' if eager else "lazy"
    return f'<img src="{src(name)}" alt="{html.escape(alt)}" class="{cls}" loading="{load}" decoding="async">'

def social_links(cls):
    return "".join(f'<a class="{cls}" href="{u}" aria-label="{n}" target="_blank" rel="noopener" data-social="{k}">{icon(k)}</a>' for k, n, u in SOCIAL)

ORG_LD = {
 "@context": "https://schema.org", "@type": ["Organization", "LocalBusiness"],
 "name": "Nette Guinée", "url": SITE_URL + "/", "logo": SITE_URL + "/assets/logo/logo3-icone-app-192px.png",
 "image": SITE_URL + "/images/00-accueil-scene-concert.jpg",
 "description": "Agence de communication, audiovisuel, marketing, événementiel, régie publicitaire et diffusion de spectacles en Guinée.",
 "telephone": TEL1, "email": EMAIL,
 "address": {"@type": "PostalAddress", "addressLocality": "Conakry", "addressCountry": "GN"},
 "areaServed": "GN",
 "sameAs": [u for _, _, u in SOCIAL if u != "#"],
}

def page(fname, title, desc, body, og_image="00-accueil-scene-concert", extra_ld=None, og_type="website", crumb=None):
    url = SITE_URL + "/" + ("" if fname == "index.html" else fname)
    nav = "".join(f'<a href="{h}"{" aria-current=\"page\"" if h == fname else ""}>{t}</a>' for h, t in NAV)
    lds = [ORG_LD] + ([extra_ld] if extra_ld else [])
    if crumb:
        lds.append({"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Accueil", "item": SITE_URL + "/"},
            {"@type": "ListItem", "position": 2, "name": crumb, "item": url}]})
    ld = "\n".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in lds)
    full_title = title if fname == "index.html" else f"{title} | Nette Guinée"
    return f'''<!doctype html>
<html lang="fr">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{html.escape(full_title)}</title>
<meta name="description" content="{html.escape(desc)}">
<link rel="canonical" href="{url}">
<meta name="robots" content="index, follow">
<meta name="theme-color" content="#0A5BB5">
<meta property="og:site_name" content="Nette Guinée">
<meta property="og:locale" content="fr_FR">
<meta property="og:type" content="{og_type}">
<meta property="og:title" content="{html.escape(full_title)}">
<meta property="og:description" content="{html.escape(desc)}">
<meta property="og:url" content="{url}">
<meta property="og:image" content="{SITE_URL}/{src(og_image)}">
<meta name="twitter:card" content="summary_large_image">
<meta name="twitter:title" content="{html.escape(full_title)}">
<meta name="twitter:description" content="{html.escape(desc)}">
<meta name="twitter:image" content="{SITE_URL}/{src(og_image)}">
<link rel="icon" href="favicon.ico" sizes="any">
<link rel="icon" type="image/svg+xml" href="assets/logo/logo3-icone-petit.svg">
<link rel="apple-touch-icon" href="assets/logo/logo3-icone-app-180px.png">
<link rel="manifest" href="site.webmanifest">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Archivo+Black&family=Archivo:wght@400;500;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="assets/css/style.css">
{ld}
<!-- ============================================================
     EMPLACEMENT CODES D'EN-TÊTE (à compléter par ConforDev / le client)
     Google Analytics (gtag.js), Google AdSense (script auto ads),
     Meta Pixel, Search Console, etc. : coller les codes ici.
     ============================================================ -->
</head>
<body>
<a class="skip" href="#contenu">Aller au contenu</a>
<div class="topbar"><div class="wrap topbar-in">
<span class="topbar-contact"><a href="tel:{TEL1_RAW}">{TEL1}</a> · <a href="tel:{TEL2_RAW}">{TEL2}</a> · <a href="mailto:{EMAIL}">{EMAIL}</a></span>
<span class="social">{social_links("soc")}</span>
</div></div>
<header class="header"><div class="wrap header-in">
<a class="brand" href="index.html" aria-label="Nette Guinée, accueil"><img src="assets/logo/logo3-horizontal.svg" alt="Nette Guinée" width="230" height="40"></a>
<nav class="nav" id="nav" aria-label="Menu principal">{nav}<a class="btn btn-red nav-cta" href="contact.html#devis">Demander un devis</a></nav>
<a class="btn btn-red header-cta" href="contact.html#devis">Demander un devis</a>
<button class="burger" aria-label="Ouvrir le menu" aria-expanded="false" aria-controls="nav"><span></span><span></span><span></span></button>
</div></header>
<main id="contenu">
{body}
</main>
<section class="cta-band"><div class="wrap cta-in">
<p class="cta-title">Un projet ? Parlons-en aujourd'hui.</p>
<div class="btns"><a class="btn btn-white-red" href="contact.html#devis">Demander un devis</a><a class="btn btn-outline-white" href="https://wa.me/{WHATSAPP}" target="_blank" rel="noopener">{icon("whatsapp")} WhatsApp</a></div>
</div></section>
<footer class="footer"><div class="wrap">
<div class="foot-grid">
<div><img src="assets/logo/logo3-horizontal-fond-sombre.svg" alt="Nette Guinée" width="210" height="37" loading="lazy"><p>Communication, audiovisuel, marketing, événementiel, régie publicitaire et diffusion de spectacles en Guinée.</p></div>
<div><p class="foot-h">Services</p>{"".join(f'<a href="services.html#{s[0]}">{s[1]}</a>' for s in SERVICES)}</div>
<div><p class="foot-h">Contact</p><a href="tel:{TEL1_RAW}">{TEL1}</a><a href="tel:{TEL2_RAW}">{TEL2}</a><a href="mailto:{EMAIL}">{EMAIL}</a><span>Conakry, Guinée</span></div>
<div><p class="foot-h">Suivez-nous</p><div class="social social-foot">{social_links("soc soc-sq")}</div></div>
</div>
<div class="foot-bottom"><span>© 2026 Nette Guinée · <a href="mentions-legales.html">Mentions légales</a> · <a href="confidentialite.html">Confidentialité</a></span><span class="credit">Site réalisé par <a href="https://confordev.com" target="_blank" rel="noopener">ConforDev</a></span></div>
</div></footer>
<a class="wa-float" href="https://wa.me/{WHATSAPP}" target="_blank" rel="noopener" aria-label="Écrire sur WhatsApp">{icon("whatsapp", 28)}</a>
<script src="assets/js/main.js" defer></script>
</body>
</html>
'''

def ad_slot(fmt, label):
    return f'''<div class="ad-slot ad-{fmt}" data-ad-slot="{fmt}">
<!-- EMPLACEMENT PUBLICITAIRE « {label} » : coller ici le bloc AdSense (ins.adsbygoogle) -->
<span>Espace publicitaire</span></div>'''

def head_block(h1, intro, image=None):
    pic = f'<div class="ph-img">{img(image, h1, eager=True)}</div>' if image else ""
    return f'<section class="page-head{" has-img" if image else ""}"><div class="wrap ph-in"><div><h1>{h1}</h1><p>{intro}</p></div>{pic}</div></section><div class="redline"></div>'

def service_cards():
    return "".join(f'''<a class="card svc" href="services.html#{k}"><div class="card-img">{img(im, t)}</div><div class="card-body"><h3>{t}</h3><p>{d}</p></div></a>''' for k, t, im, d, _ in SERVICES)

def works_cards(n=3):
    return "".join(f'''<article class="work" data-cat="{c}"><div class="card-img">{img(im, t)}</div><div class="card-body"><p class="tag">{c}</p><h3>{t}</h3></div></article>''' for c, t, im in WORKS[:n])

def events_list():
    return "".join(f'''<div class="event"><div class="ev-date"><b>{d}</b><span>{m}</span></div><div><p class="ev-t">{t}</p><p class="ev-p">{p}</p></div></div>''' for d, m, t, p in EVENTS)

def article_cards():
    return "".join(f'''<article class="card"><a href="article-{s}.html"><div class="card-img">{img(im, t)}</div><div class="card-body"><p class="tag">{c} · <time datetime="{iso}">{dt}</time></p><h3>{t}</h3><p>{ex}</p></div></a></article>''' for s, t, c, iso, dt, im, ex in ARTICLES)

PAGES = {}

PAGES["index.html"] = ("Nette Guinée : communication, audiovisuel et événementiel en Guinée",
 "Nette Guinée, agence de communication, audiovisuel, marketing, événementiel, régie publicitaire et diffusion de spectacles à Conakry.",
 f'''<section class="hero"><div class="hero-text wrap-l">
<h1>Votre image, portée partout en Guinée</h1>
<p>Communication, audiovisuel, marketing, événementiel, régie publicitaire et diffusion de spectacles : une seule équipe pour faire connaître votre marque.</p>
<div class="btns"><a class="btn btn-blue" href="services.html">Nos services</a><a class="btn btn-outline-blue" href="realisations.html">Voir nos réalisations</a></div>
</div><div class="hero-img">{img("00-accueil-scene-concert", "Concert sous des projecteurs bleus et rouges, organisé par Nette Guinée", eager=True)}</div></section>
<div class="redline"></div>
<section class="sec"><div class="wrap">
<div class="sec-head"><h2>Six métiers, un seul interlocuteur</h2><a href="services.html">Tous les services</a></div>
<div class="grid3">{service_cards()}</div></div></section>
<section class="sec sec-tint"><div class="wrap">
<div class="sec-head"><h2>Réalisations récentes</h2><a href="realisations.html">Toutes les réalisations</a></div>
<div class="grid3">{works_cards(3)}</div></div></section>
<div class="wrap">{ad_slot("leaderboard", "Accueil, bandeau")}</div>
<section class="split">
<div class="split-blue"><h2>Régie publicitaire</h2><p>Affichage urbain, médias partenaires, écrans et réseaux sociaux : touchez votre public au bon endroit.</p><div class="btns"><a class="btn btn-white" href="publicite.html">Voir les offres</a><a class="btn btn-outline-white" href="publicite.html#kit">Kit média</a></div></div>
<div class="split-white"><h2>Agenda</h2>{events_list()}<a class="more" href="evenements.html">Tout l'agenda</a></div>
</section>
<section class="sec"><div class="wrap">
<div class="sec-head"><h2>Actualités</h2><a href="actualites.html">Toutes les actualités</a></div>
<div class="grid3">{article_cards()}</div></div></section>
{partners_block()}''')

PAGES["a-propos.html"] = ("À propos", "Découvrez Nette Guinée, agence guinéenne de communication, d'audiovisuel et d'événementiel basée à Conakry.",
 head_block("À propos de Nette Guinée", "Une agence guinéenne qui réunit communication, image, événements et médias pour faire rayonner les marques, les institutions et les artistes.", "photos/equipe-regie") + f'''
<section class="sec"><div class="wrap two-col">
<div><h2>Notre mission</h2><p>Nette Guinée accompagne ses clients de l'idée à la diffusion. Nous concevons les messages, produisons les images, organisons les événements et achetons les espaces publicitaires qui permettent de toucher le bon public, partout en Guinée.</p><p>Notre force est de réunir six métiers dans une même équipe : un seul interlocuteur, un seul calendrier et une image cohérente sur tous les supports.</p></div>
<div><h2>Nos valeurs</h2><ul class="checks"><li>Créativité au service des résultats</li><li>Fiabilité et respect des délais</li><li>Fierté de la culture guinéenne</li><li>Transparence avec nos clients et partenaires</li></ul></div>
</div></section>
<section class="sec founder-sec" id="fondateur"><div class="wrap founder">
<div class="founder-img">{img("photos/pdg-fondateur", "Le PDG fondateur de Nette Guinée")}</div>
<div class="founder-txt"><p class="kicker">Le mot du fondateur</p>
<blockquote>« Nous avons créé Nette Guinée avec une conviction : les entreprises, les institutions et les artistes guinéens méritent une communication à la hauteur de leurs ambitions. Chaque projet que nous menons porte cette exigence, de la première idée jusqu'à la diffusion. »</blockquote>
<p class="founder-name"><strong>PDG fondateur</strong><span>Nette Guinée</span></p></div>
</div></section>
<section class="sec sec-tint"><div class="wrap two-col img-col"><div class="card-img tall">{img("photos/regie-video", "Réalisatrice de Nette Guinée au mélangeur vidéo en régie")}</div><div><h2>Des moyens de production</h2><p>Matériel de tournage, de son et de lumière, studio de montage et réseau de médias partenaires : nous maîtrisons chaque étape de la production.</p><a class="btn btn-blue" href="contact.html#devis">Travailler avec nous</a></div></div></section>
<section class="sec"><div class="wrap"><div class="sec-head"><h2>Notre équipe en action</h2></div>
<div class="gallery">{img("photos/regie-fondateur", "Le fondateur de Nette Guinée aux commandes de la régie lors d'une retransmission", "wide")}{img("photos/cadreur-evenement", "Cadreur de Nette Guinée lors d'un événement")}{img("photos/cadreur-drapeaux", "Captation vidéo d'une cérémonie officielle")}{img("photos/equipe-regie", "Équipe de Nette Guinée en régie")}{img("photos/operateur", "Opérateur de Nette Guinée en régie")}{img("photos/regie-video", "Mélangeur vidéo en régie de direct")}{img("photos/operateurs-studio", "Opérateurs de Nette Guinée en studio")}</div></div></section>
''' + partners_block("Ils nous font confiance") + '''''', "photos/equipe-regie", None, "website", "À propos")

svc_body = head_block("Nos services", "Six métiers complémentaires pour concevoir, produire et diffuser votre communication.")
for i, (k, t, im, d, items) in enumerate(SERVICES):
    svc_body += f'''<section class="sec svc-row{" sec-tint" if i % 2 else ""}" id="{k}"><div class="wrap two-col img-col{" rev" if i % 2 else ""}">
<div class="card-img tall">{img(im, t)}</div>
<div><h2>{t}</h2><p>{d}</p><ul class="checks">{"".join(f"<li>{x}</li>" for x in items)}</ul><a class="btn btn-red" href="contact.html?service={k}#devis">Demander un devis</a></div>
</div></section>'''
PAGES["services.html"] = ("Nos services", "Communication, audiovisuel, marketing, événementiel, régie publicitaire et diffusion de spectacles : les services de Nette Guinée.",
 svc_body, "photos/cadreur-evenement", {"@context": "https://schema.org", "@type": "ItemList", "itemListElement": [{"@type": "ListItem", "position": i + 1, "item": {"@type": "Service", "name": s[1], "description": s[3], "provider": {"@type": "Organization", "name": "Nette Guinée"}}} for i, s in enumerate(SERVICES)]}, "website", "Services")

PAGES["realisations.html"] = ("Réalisations", "Spots, événements, concerts et campagnes réalisés par Nette Guinée.",
 head_block("Nos réalisations", "Une sélection de projets en audiovisuel, événementiel et spectacles.") + f'''
<section class="sec"><div class="wrap">
<div class="filters" role="group" aria-label="Filtrer les réalisations"><button class="filter is-on" data-filter="all">Tout</button><button class="filter" data-filter="Audiovisuel">Audiovisuel</button><button class="filter" data-filter="Événementiel">Événementiel</button><button class="filter" data-filter="Spectacle">Spectacles</button></div>
<div class="grid3 works">{works_cards(6)}</div>
<p class="note">Projets présentés à titre d'exemple, à remplacer par les réalisations du client.</p>
</div></section>''', "07-realisation-lancement-produit", None, "website", "Réalisations")

PAGES["evenements.html"] = ("Événements et spectacles", "Agenda des concerts, spectacles et événements organisés ou diffusés par Nette Guinée.",
 head_block("Événements et spectacles", "Concerts, galas, forums : retrouvez nos prochains rendez-vous.", "09-realisation-festival") + f'''
<section class="sec"><div class="wrap narrow"><div class="events-big">{events_list()}</div><p class="note">Dates données à titre d'exemple.</p></div></section>''',
 "09-realisation-festival", None, "website", "Événements")

PAGES["publicite.html"] = ("Publicité et régie publicitaire", "Annoncez avec Nette Guinée : affichage urbain, écrans LED, radio, TV, presse et réseaux sociaux en Guinée.",
 head_block("Régie publicitaire", "Affichage, écrans, médias partenaires et digital : nous plaçons votre message devant le bon public.", "05-service-regie-publicitaire") + f'''
<section class="sec"><div class="wrap">
<div class="grid3 formats">
<div class="format"><h3>Affichage urbain</h3><p>Panneaux 4×3 et grands formats sur les axes les plus fréquentés de Conakry.</p></div>
<div class="format"><h3>Écrans et digital</h3><p>Écrans LED, sites partenaires et réseaux sociaux, avec rapport de diffusion.</p></div>
<div class="format"><h3>Radio, TV et presse</h3><p>Achat d'espaces dans nos médias partenaires et création des messages.</p></div>
</div>
{ad_slot("leaderboard", "Publicité, bandeau")}
</div></section>
<section class="split" id="kit">
<div class="split-blue"><h2>Kit média</h2><p>Audiences, emplacements et tarifs : demandez notre kit média et une proposition adaptée à votre budget.</p><div class="btns"><a class="btn btn-white" href="contact.html?service=regie-publicitaire#devis">Demander les tarifs</a></div></div>
<div class="split-white"><h2>Comment ça marche</h2><ol class="steps"><li>Vous nous présentez votre objectif et votre budget.</li><li>Nous proposons un plan média et les visuels.</li><li>Nous diffusons et vous recevons un bilan.</li></ol></div>
</section>''', "05-service-regie-publicitaire", {"@context": "https://schema.org", "@type": "Service", "name": "Régie publicitaire", "provider": {"@type": "Organization", "name": "Nette Guinée"}, "areaServed": "GN"}, "website", "Publicité")

PAGES["actualites.html"] = ("Actualités", "Actualités, coulisses et conseils de Nette Guinée en communication, audiovisuel et événementiel.",
 head_block("Actualités", "Coulisses, retours en images et conseils pour les annonceurs.") + f'''
<section class="sec"><div class="wrap"><div class="grid3">{article_cards()}</div></div></section>''', "00-accueil-scene-concert", None, "website", "Actualités")

def share_buttons(url, title):
    from urllib.parse import quote
    u, t = quote(url, safe=""), quote(title, safe="")
    return f'''<div class="share"><span>Partager :</span>
<a href="https://www.facebook.com/sharer/sharer.php?u={u}" target="_blank" rel="noopener" aria-label="Partager sur Facebook">{icon("facebook")}</a>
<a href="https://twitter.com/intent/tweet?url={u}&amp;text={t}" target="_blank" rel="noopener" aria-label="Partager sur X">{icon("x")}</a>
<a href="https://wa.me/?text={t}%20{u}" target="_blank" rel="noopener" aria-label="Partager sur WhatsApp">{icon("whatsapp")}</a>
<a href="https://www.linkedin.com/sharing/share-offsite/?url={u}" target="_blank" rel="noopener" aria-label="Partager sur LinkedIn"><b>in</b></a>
<button class="copy-link" data-url="{url}" aria-label="Copier le lien">{icon("link")}</button></div>'''

for s, t, c, iso, dt, im, ex in ARTICLES:
    url = f"{SITE_URL}/article-{s}.html"
    others = [a for a in ARTICLES if a[0] != s]
    body = f'''<article class="article"><div class="wrap narrow">
<p class="crumbs"><a href="index.html">Accueil</a> › <a href="actualites.html">Actualités</a> › {c}</p>
<p class="tag">{c} · <time datetime="{iso}">{dt}</time></p>
<h1>{t}</h1>
<p class="lead">{ex}</p>
{share_buttons(url, t)}
<figure class="art-fig">{img(im, t, eager=True)}<figcaption>{t}</figcaption></figure>
<p>Texte de l'article à rédiger avec le client. Cette page modèle montre la mise en forme : titre, chapô, image principale avec texte alternatif, intertitres, liens internes et boutons de partage.</p>
<h2>Un intertitre clair</h2>
<p>Pour en savoir plus sur nos prestations, consultez la page <a href="services.html">Nos services</a> ou découvrez nos <a href="realisations.html">réalisations</a>.</p>
{ad_slot("in-article", "Article, dans le texte")}
<h2>Et ensuite ?</h2>
<p>Vous avez un projet ? <a href="contact.html#devis">Demandez un devis</a>, notre équipe vous répond rapidement.</p>
{share_buttons(url, t)}
<aside class="related"><h2>À lire aussi</h2><ul>{"".join(f'<li><a href="article-{o[0]}.html">{o[1]}</a></li>' for o in others)}</ul></aside>
</div></article>'''
    ld = {"@context": "https://schema.org", "@type": "Article", "headline": t, "description": ex, "datePublished": iso,
          "image": f"{SITE_URL}/{src(im)}", "author": {"@type": "Organization", "name": "Nette Guinée"},
          "publisher": {"@type": "Organization", "name": "Nette Guinée", "logo": {"@type": "ImageObject", "url": SITE_URL + "/assets/logo/logo3-icone-app-192px.png"}},
          "mainEntityOfPage": url}
    PAGES[f"article-{s}.html"] = (t, ex, body, im, ld, "article", None)

PAGES["contact.html"] = ("Contact et devis", "Contactez Nette Guinée à Conakry : téléphone, WhatsApp, e-mail et demande de devis en ligne.",
 head_block("Contact et devis", "Parlez-nous de votre projet : nous vous répondons rapidement.") + f'''
<section class="sec"><div class="wrap two-col">
<div><h2>Nous joindre</h2>
<p class="big-contact"><a href="tel:{TEL1_RAW}">{TEL1}</a><br><a href="tel:{TEL2_RAW}">{TEL2}</a></p>
<p><a href="mailto:{EMAIL}">{EMAIL}</a></p><p>Conakry, Guinée</p>
<p><a class="btn btn-wa" href="https://wa.me/{WHATSAPP}" target="_blank" rel="noopener">{icon("whatsapp")} Écrire sur WhatsApp</a></p>
<div class="social social-contact">{social_links("soc soc-sq soc-blue")}</div>
</div>
<form id="devis" class="form" action="mailto:{EMAIL}" method="post" enctype="text/plain">
<h2>Demande de devis</h2>
<label for="f-nom">Nom et prénom</label><input id="f-nom" name="nom" required autocomplete="name">
<label for="f-tel">Téléphone</label><input id="f-tel" name="telephone" type="tel" required autocomplete="tel">
<label for="f-mail">E-mail</label><input id="f-mail" name="email" type="email" autocomplete="email">
<label for="f-service">Service</label><select id="f-service" name="service">{"".join(f'<option value="{k}">{t}</option>' for k, t, *_ in SERVICES)}</select>
<label for="f-date">Date souhaitée</label><input id="f-date" name="date" type="date">
<label for="f-msg">Votre projet</label><textarea id="f-msg" name="message" rows="5" required></textarea>
<button class="btn btn-red" type="submit">Envoyer la demande</button>
<p class="note">Le formulaire sera relié à l'outil d'envoi de l'hébergement (WordPress ou script) lors de la mise en ligne.</p>
</form>
</div></section>''', "00-accueil-scene-concert", None, "website", "Contact")

PAGES["mentions-legales.html"] = ("Mentions légales", "Mentions légales du site Nette Guinée.",
 head_block("Mentions légales", "Informations sur l'éditeur et l'hébergeur du site.") + f'''
<section class="sec"><div class="wrap narrow prose"><h2>Éditeur</h2><p>Nette Guinée, Conakry, Guinée. Téléphone : {TEL1}. E-mail : {EMAIL}. Forme juridique, RCCM et responsable de la publication : à compléter.</p>
<h2>Hébergement</h2><p>À compléter lors de la mise en ligne.</p>
<h2>Conception</h2><p>Site réalisé par <a href="https://confordev.com" target="_blank" rel="noopener">ConforDev</a>.</p></div></section>''', "00-accueil-scene-concert", None, "website", "Mentions légales")

PAGES["confidentialite.html"] = ("Politique de confidentialité", "Politique de confidentialité et de gestion des données du site Nette Guinée.",
 head_block("Confidentialité", "Comment nous utilisons les informations que vous nous transmettez.") + '''
<section class="sec"><div class="wrap narrow prose"><h2>Données collectées</h2><p>Les informations envoyées par le formulaire de devis (nom, téléphone, e-mail, message) servent uniquement à répondre à votre demande.</p>
<h2>Mesure d'audience et publicité</h2><p>Le site peut utiliser des outils de mesure d'audience et de publicité (Google Analytics, Google AdSense). Cette section sera complétée lorsqu'ils seront activés.</p>
<h2>Vos droits</h2><p>Vous pouvez demander l'accès, la rectification ou la suppression de vos données en nous écrivant.</p></div></section>''', "00-accueil-scene-concert", None, "website", "Confidentialité")

# ---------- écriture ----------
os.makedirs(OUT, exist_ok=True)
for fname, spec in PAGES.items():
    title, desc, body = spec[0], spec[1], spec[2]
    og = spec[3] if len(spec) > 3 else "00-accueil-scene-concert"
    ld = spec[4] if len(spec) > 4 else None
    typ = spec[5] if len(spec) > 5 else "website"
    crumb = spec[6] if len(spec) > 6 else None
    with open(os.path.join(OUT, fname), "w", encoding="utf-8") as f:
        f.write(page(fname, title, desc, body, og, ld, typ, crumb))

for d in ("assets", "photos"):
    if os.path.exists(os.path.join(OUT, d)):
        shutil.rmtree(os.path.join(OUT, d))
    shutil.copytree(os.path.join(SRC, d), os.path.join(OUT, d))
shutil.copy(os.path.join(SRC, "assets/logo/favicon.ico"), os.path.join(OUT, "favicon.ico"))
os.makedirs(os.path.join(OUT, "images"), exist_ok=True)

with open(os.path.join(OUT, "sitemap.xml"), "w") as f:
    f.write('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n')
    for fname in PAGES:
        loc = SITE_URL + "/" + ("" if fname == "index.html" else fname)
        f.write(f"  <url><loc>{loc}</loc><lastmod>2026-11-29</lastmod></url>\n")
    f.write("</urlset>\n")
with open(os.path.join(OUT, "robots.txt"), "w") as f:
    f.write(f"User-agent: *\nAllow: /\n\nSitemap: {SITE_URL}/sitemap.xml\n")
with open(os.path.join(OUT, "ads.txt"), "w") as f:
    f.write("# Fichier ads.txt de Nette Guinée\n# EMPLACEMENT : ajouter ici la ligne fournie par Google AdSense, par exemple :\n# google.com, pub-XXXXXXXXXXXXXXXX, DIRECT, f08c47fec0942fa0\n")
with open(os.path.join(OUT, "site.webmanifest"), "w") as f:
    json.dump({"name": "Nette Guinée", "short_name": "Nette Guinée", "icons": [
        {"src": "assets/logo/logo3-icone-app-192px.png", "sizes": "192x192", "type": "image/png"},
        {"src": "assets/logo/logo3-icone-app.svg", "sizes": "any", "type": "image/svg+xml"}],
        "theme_color": "#0A5BB5", "background_color": "#ffffff", "display": "standalone", "start_url": "/"}, f, ensure_ascii=False, indent=1)
print("pages :", len(PAGES))
