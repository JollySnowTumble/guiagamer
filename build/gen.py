#!/usr/bin/env python3
"""Genera GuíaGamer (guiagamer-mx.netlify.app) en public/.
Uso: python3 build/gen.py   (Netlify lo ejecuta en cada deploy)."""
import html, json, os, re, shutil, sys, pathlib, urllib.request
from email.utils import format_datetime
from datetime import datetime, timezone

sys.path.insert(0, str(pathlib.Path(__file__).parent))
from content import CATS, ARTICULOS, MAIN

SITE = os.environ.get("URL", "https://guiagamer-mx.netlify.app").rstrip("/")
NOMBRE = "GuíaGamer"
SUB = "Juegos gratis explicados"
FECHA = "2026-12-15"
FECHA_ES = "15 de diciembre de 2026"
ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / "public"
e = html.escape
CATNOMBRE = {c["slug"]: c["nombre"] for c in CATS}
MESES = ["enero", "febrero", "marzo", "abril", "mayo", "junio", "julio", "agosto",
         "septiembre", "octubre", "noviembre", "diciembre"]


def fecha(a):
    """Fecha ISO del artículo (campo opcional 'fecha'; si falta, la del sitio)."""
    return a.get("fecha", FECHA)


def fecha_es(iso):
    y, m, d = (int(x) for x in iso.split("-"))
    return f"{d} de {MESES[m - 1]} de {y}"


ULTIMA = max([FECHA] + [a.get("fecha", FECHA) for a in ARTICULOS])
RED = [("JaJaGaming.com", MAIN + "/es/")]


def fetch(url, dest):
    dest.parent.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(url, headers={"User-Agent": "GuiaGamer-build"})
    with urllib.request.urlopen(req, timeout=30) as r:
        dest.write_bytes(r.read())


def minutos(a):
    palabras = len(re.sub(r"<[^>]+>", " ", a["cuerpo"]).split())
    return max(2, round(palabras / 200))


def indice(cuerpo):
    return re.findall(r'<h2 id="([^"]+)">(.*?)</h2>', cuerpo)


def chips(a):
    c = f'<span class="chip c-{a["cat"]}">{e(CATNOMBRE[a["cat"]])}</span>'
    if a.get("tendencia"):
        c += '<span class="chip c-trend">Tendencia</span>'
    return c


def img(a):
    """Ruta de la portada: campo opcional 'imagen' (archivo propio en static/img) o la miniatura de JaJaGaming."""
    return a.get("imagen") or f"/img/{a['juego']}.webp"


def portada(a, cls="pic", lazy=True):
    lz = ' loading="lazy"' if lazy else ""
    return (f'<span class="{cls} t-{a["juego"]}"><img src="{img(a)}" alt="{e(a["corto"])}" '
            f'width="512" height="512"{lz}></span>')


def page(path, title, desc, body, nav="", ld=None, noindex=False, og=None):
    canon = SITE + path
    lds = "".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in (ld or []))
    items = [("/", "Inicio"), ("/articulos/", "Artículos"), ("/tendencias/", "Tendencias"),
             ("/categoria/", "Categorías"), ("/buscar/", "Buscar"), ("/nosotros/", "Nosotros")]
    menu = "".join(f'<a href="{h}"{" class=on" if nav == h else ""}>{t}</a>' for h, t in items)
    og = SITE + (og or "/img/minesweeper.webp")
    foot_cats = "".join(f'<li><a href="/categoria/{c["slug"]}/">{e(c["nombre"])}</a></li>' for c in CATS)
    foot_red = "".join(f'<li><a href="{u}">{e(n)}</a></li>' for n, u in RED)
    doc = f'''<!doctype html>
<html lang="es">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<meta name="google-site-verification" content="-JyXyZjWs-YRNwjS3K1kxHBBuSD-Rz-8KpZtuqVB9gc">
<title>{e(title)}</title>
<meta name="description" content="{e(desc)}">
{'<meta name="robots" content="noindex">' if noindex else ''}
<link rel="canonical" href="{canon}">
<meta property="og:type" content="{'article' if path.startswith('/articulo/') else 'website'}">
<meta property="og:locale" content="es_MX">
<meta property="og:site_name" content="{NOMBRE}">
<meta property="og:title" content="{e(title)}">
<meta property="og:description" content="{e(desc)}">
<meta property="og:url" content="{canon}">
<meta property="og:image" content="{og}">
<meta name="twitter:card" content="summary">
<meta name="theme-color" content="#1d1442">
<link rel="icon" href="/img/logo.svg" type="image/svg+xml">
<link rel="alternate" type="application/rss+xml" title="{NOMBRE}" href="/rss.xml">
<link rel="stylesheet" href="/css/style.css?v=1">
<link rel="stylesheet" href="/css/tints.css?v=1">
{lds}
</head>
<body>
<a class="skip" href="#contenido">Ir al contenido</a>
<header class="top"><div class="wrap topin">
<a class="brand" href="/"><img src="/img/logo.svg" alt="" width="34" height="34"><span><b>{NOMBRE}</b><small>{SUB}</small></span></a>
<button class="burger" type="button" aria-label="Menú" aria-expanded="false" aria-controls="menu">Menú</button>
<nav class="menu" id="menu" aria-label="Menú principal">{menu}</nav>
</div></header>
<main id="contenido">
{body}
</main>
<footer class="foot"><div class="wrap">
<div class="fgrid">
<div><h2>{NOMBRE}</h2><p>{NOMBRE} explica juegos gratis que se juegan en el navegador: cómo funcionan, de dónde vienen y dónde jugarlos. Primero revisamos los datos y al final de cada artículo ponemos nuestras fuentes.</p></div>
<div><h2>Categorías</h2><ul>{foot_cats}</ul></div>
<div><h2>Información</h2><ul><li><a href="/nosotros/">Nosotros</a></li><li><a href="/contacto/">Contacto</a></li><li><a href="/privacidad/">Privacidad</a></li><li><a href="/sitemap.xml">Mapa del sitio</a></li><li><a href="/rss.xml">RSS</a></li></ul></div>
<div><h2>Red</h2><ul>{foot_red}</ul></div>
</div>
<p class="copy">© 2026 {NOMBRE}. Todas las marcas y nombres de juegos pertenecen a sus respectivos dueños.</p>
</div></footer>
<script src="/js/main.js?v=1" defer></script>
</body>
</html>
'''
    f = OUT / path.lstrip("/") / "index.html" if path.endswith("/") else OUT / path.lstrip("/")
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text(doc, encoding="utf-8")


def card(a):
    return (f'<a class="card" href="/articulo/{a["slug"]}/">{portada(a)}'
            f'<div class="cbody"><div class="chips">{chips(a)}<span class="date">{fecha_es(fecha(a))}</span></div>'
            f'<h3>{e(a["titulo"])}</h3><p>{e(a["desc"])}</p></div></a>')


def lista_tendencias(limit=None):
    fila = sorted(ARTICULOS, key=lambda a: a["tendencia"])[:limit]
    return '<ol class="trend">' + "".join(
        f'<li><a href="/articulo/{a["slug"]}/"><span class="n">{a["tendencia"]}</span><span><b>{e(a["corto"])}</b><small>{e(a["plataforma"])}</small></span></a></li>'
        for a in fila) + "</ol>"


CTA = f'''<aside class="cta" aria-label="Juegos gratis">
<a class="cta-logo" href="{MAIN}/es/"><img src="/img/jajagaming.svg" alt="" width="40" height="40"><span>JaJaGaming</span></a>
<span class="pill">JUEGOS ONLINE GRATIS</span>
<p class="cta-h">¡Clic, juega y listo!</p>
<p>Juega al instante en el navegador, sin descargas.</p>
<a class="btn sun" href="{MAIN}/es/">Jugar gratis ahora <span aria-hidden="true">→</span></a>
<a class="ulink" href="{MAIN}/es/todos/">Ver todos los juegos en JaJaGaming <span aria-hidden="true">↗</span></a>
</aside>'''


def build():
    if OUT.exists():
        shutil.rmtree(OUT)
    shutil.copytree(ROOT / "static", OUT)
    # imágenes de JaJaGaming (sitio propio)
    for a in ARTICULOS:
        if a.get("imagen"):
            continue
        fetch(f"{MAIN}/assets/thumbs/{a['juego']}.webp", OUT / "img" / f"{a['juego']}.webp")
    fetch(f"{MAIN}/assets/brand/icon.svg", OUT / "img" / "jajagaming.svg")
    (OUT / "css" / "tints.css").write_text("".join(f".t-{a['juego']}{{--t:{a['tint']}}}\n" for a in ARTICULOS) +
        "".join(f".c-{c['slug']}{{background:{c['chip'][0]};color:{c['chip'][1]}}}\n" for c in CATS if c.get("chip")) +
        ".play .btns{display:flex;flex-wrap:wrap;gap:8px;flex-shrink:0}\n", encoding="utf-8")

    org = {"@type": "Organization", "name": NOMBRE, "url": SITE + "/", "logo": SITE + "/img/logo.svg"}
    catcards = "".join(f'<a class="cat" href="/categoria/{c["slug"]}/"><b>{e(c["nombre"])}</b><span>{e(c["intro"])}</span></a>' for c in CATS)

    # inicio
    chiprow = "".join(f'<a class="chip big" href="/categoria/{c["slug"]}/">{e(c["nombre"])}</a>' for c in CATS)
    top = sorted(ARTICULOS, key=lambda a: a["tendencia"])[0]
    inicio = f'''<section class="hero"><div class="wrap hgrid">
<div><h1>Juegos gratis explicados, del buscaminas al dominó</h1>
<p>Primero revisamos los datos y las fuentes; después escribimos. Explicaciones claras, trucos que sirven y una lista de fuentes que puedes revisar tú mismo.</p>
<form class="search" action="/buscar/" role="search"><label class="sr" for="q">Busca un juego</label><input id="q" name="q" type="search" placeholder="Busca un juego, por ejemplo: dominó"><button class="btn">Buscar</button></form>
<div class="chiprow">{chiprow}</div></div>
{CTA}
</div></section>
<div class="wrap">
<section class="sec"><h2>Destacado de la semana</h2>
<a class="feat" href="/articulo/{top["slug"]}/">{portada(top, "pic big", False)}
<div><div class="chips">{chips(top)}<span class="date">{fecha_es(fecha(top))}</span></div><h3>{e(top["titulo"])}</h3><p>{e(top["desc"])}</p></div></a></section>
<section class="sec"><div class="sh"><h2>Artículos recientes</h2><a href="/articulos/">Ver todos →</a></div>
<div class="grid">{"".join(card(a) for a in ARTICULOS if a is not top)}</div></section>
<section class="sec"><div class="sh"><h2>Juegos en tendencia</h2><a href="/tendencias/">Ver más →</a></div>{lista_tendencias(5)}</section>
<section class="sec"><h2>Explora por categoría</h2><div class="cgrid">{catcards}</div></section>
</div>'''
    page("/", f"{NOMBRE}: juegos gratis explicados, con fuentes",
         "GuíaGamer explica juegos gratis para el navegador: buscaminas, dominó, solitario, parchís, gato y sudoku. Reglas, historia, trucos y fuentes verificadas.",
         inicio, "/", [{"@context": "https://schema.org", "@type": "WebSite", "name": NOMBRE, "url": SITE + "/",
                        "inLanguage": "es-MX", "publisher": org,
                        "potentialAction": {"@type": "SearchAction", "target": SITE + "/buscar/?q={q}", "query-input": "required name=q"}}])

    page("/articulos/", f"Todos los artículos | {NOMBRE}", "Todos los artículos de GuíaGamer sobre juegos gratis: reglas, historia y trucos, cada uno con sus fuentes.",
         f'<div class="wrap"><nav class="crumb"><a href="/">Inicio</a> › Artículos</nav><h1>Todos los artículos</h1><p class="lead">Explicaciones de juegos gratis que se juegan al instante en el navegador. Cada artículo trae su lista de fuentes.</p><div class="grid">{"".join(card(a) for a in ARTICULOS)}</div></div>', "/articulos/")

    page("/tendencias/", f"Juegos en tendencia | {NOMBRE}", "Los juegos más leídos en GuíaGamer: buscaminas, dominó, solitario, parchís, gato y sudoku.",
         f'<div class="wrap narrow"><nav class="crumb"><a href="/">Inicio</a> › Tendencias</nav><h1>Juegos en tendencia</h1><p class="lead">Los juegos que más se leen ahora en {NOMBRE}.</p>{lista_tendencias()}</div>', "/tendencias/")

    page("/categoria/", f"Categorías | {NOMBRE}", "Explora las categorías de GuíaGamer: rompecabezas, juegos de mesa y cartas.",
         f'<div class="wrap"><nav class="crumb"><a href="/">Inicio</a> › Categorías</nav><h1>Categorías</h1><div class="cgrid">{catcards}</div></div>', "/categoria/")
    for c in CATS:
        lista = [a for a in ARTICULOS if a["cat"] == c["slug"]]
        page(f"/categoria/{c['slug']}/", f"{c['nombre']}: reglas y trucos | {NOMBRE}",
             f"Artículos de {c['nombre'].lower()} en GuíaGamer. {c['intro']}",
             f'<div class="wrap"><nav class="crumb"><a href="/">Inicio</a> › <a href="/categoria/">Categorías</a> › {e(c["nombre"])}</nav><h1>{e(c["nombre"])}</h1><p class="lead">{e(c["intro"])}</p><div class="grid">{"".join(card(a) for a in lista)}</div></div>',
             "/categoria/")

    for a in ARTICULOS:
        t = "".join(f'<li><a href="#{h}">{re.sub("<[^>]+>", "", n)}</a></li>' for h, n in indice(a["cuerpo"]))
        jugar = "".join(f'<li><a href="{u}">{e(n)}</a></li>' for n, u in a["jugar"])
        fuentes = "".join(f'<li><a href="{u}" rel="nofollow noopener">{e(n)}</a></li>' for n, u in a["fuentes"])
        fa = fecha_es(fecha(a))
        facts = a.get("facts") or [("Juego", a["corto"]), ("Plataforma", a["plataforma"]), ("Creador", a["creador"])]
        facts_html = "".join(f'<div><dt>{e(k)}</dt><dd>{e(v)}</dd></div>' for k, v in facts)
        antojo = a.get("antojo") or f'<b>¿Se te antojó una partida de {e(a["corto"].lower())}?</b> Juégalo gratis en JaJaGaming, al instante en el navegador y sin descargas.'
        donde = a.get("donde") or f'¿Dónde jugar {a["corto"].lower()} gratis?'
        botones = a.get("botones") or [("▶ Jugar ahora", a["jugar"][0][1])]
        botones_html = '<span class="btns">' + "".join(f'<a class="btn" href="{u}">{e(n)}</a>' for n, u in botones) + "</span>"
        rel = [x for x in ARTICULOS if x is not a and x["cat"] == a["cat"]] + [x for x in ARTICULOS if x is not a and x["cat"] != a["cat"]]
        body = f'''<article class="wrap narrow art">
<nav class="crumb"><a href="/">Inicio</a> › <a href="/categoria/{a["cat"]}/">{e(CATNOMBRE[a["cat"]])}</a> › {e(a["corto"])}</nav>
<div class="chips">{chips(a)}</div>
<h1>{e(a["titulo"])}</h1>
<p class="lead">{e(a["desc"])}</p>
<p class="meta">Por la redacción de {NOMBRE} · Publicado el {fa} · {minutos(a)} min de lectura</p>
{portada(a, "pic cover", False)}
<dl class="facts">{facts_html}<div><dt>Datos revisados</dt><dd>{fa}</dd></div></dl>
<aside class="play"><p>{antojo}</p>{botones_html}</aside>
<details class="toc" open><summary>Contenido</summary><ol>{t}<li><a href="#donde-jugar">{e(donde)}</a></li><li><a href="#fuentes">Fuentes</a></li></ol></details>
<div class="prose">{a["cuerpo"]}
<h2 id="donde-jugar">{e(donde)}</h2><ul>{jugar}</ul>
<h2 id="fuentes">Fuentes</h2><p class="small">Revisadas el {fa}. ¿Algo no está bien? <a href="/contacto/">Avísanos</a>.</p><ol class="fuentes">{fuentes}</ol>
</div>
<section class="sec"><h2>Sigue leyendo</h2><div class="grid three">{"".join(card(x) for x in rel[:3])}</div></section>
</article>'''
        ld = [{"@context": "https://schema.org", "@type": "Article", "headline": a["titulo"], "description": a["desc"],
               "image": SITE + img(a), "datePublished": fecha(a), "dateModified": fecha(a), "inLanguage": "es-MX",
               "author": {"@type": "Organization", "name": f"Redacción {NOMBRE}", "url": SITE + "/nosotros/"}, "publisher": org,
               "mainEntityOfPage": SITE + f"/articulo/{a['slug']}/", "citation": [u for _, u in a["fuentes"]]},
              {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
                  {"@type": "ListItem", "position": 1, "name": "Inicio", "item": SITE + "/"},
                  {"@type": "ListItem", "position": 2, "name": CATNOMBRE[a["cat"]], "item": SITE + f"/categoria/{a['cat']}/"},
                  {"@type": "ListItem", "position": 3, "name": a["corto"], "item": SITE + f"/articulo/{a['slug']}/"}]}]
        page(f"/articulo/{a['slug']}/", a.get("seo_title") or a["titulo"], a["desc"], body, "/articulos/", ld, og=img(a))

    idx = [{"t": a["titulo"], "k": a["corto"], "d": a["desc"], "c": CATNOMBRE[a["cat"]], "u": f"/articulo/{a['slug']}/",
            "x": re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", a["cuerpo"]))[:1500]} for a in ARTICULOS]
    (OUT / "indice.json").write_text(json.dumps(idx, ensure_ascii=False), encoding="utf-8")
    page("/buscar/", f"Buscar | {NOMBRE}", "Busca en los artículos de GuíaGamer.",
         '<div class="wrap narrow"><nav class="crumb"><a href="/">Inicio</a> › Buscar</nav><h1>Buscar</h1><form class="search" action="/buscar/" role="search"><label class="sr" for="q2">Qué buscas</label><input id="q2" name="q" type="search" placeholder="Por ejemplo: parchís" autofocus><button class="btn">Buscar</button></form><p id="zstatus" class="small" aria-live="polite"></p><div id="zres" class="grid"></div></div>',
         "/buscar/", noindex=True)

    page("/nosotros/", f"Nosotros | {NOMBRE}", "Quiénes somos en GuíaGamer y cómo revisamos nuestros artículos sobre juegos gratis.",
         f'''<div class="wrap narrow prose"><nav class="crumb"><a href="/">Inicio</a> › Nosotros</nav><h1>Sobre {NOMBRE}</h1>
<p>{NOMBRE} escribe sobre juegos gratis que se juegan directo en el navegador: rompecabezas, juegos de mesa y cartas. Explicamos cómo funciona cada juego, de dónde viene y cómo mejorar.</p>
<h2>Cómo trabajamos</h2><ol><li>Primero buscamos los datos en fuentes confiables: reglamentos, enciclopedias y los propios creadores.</li><li>Después escribimos el artículo con palabras sencillas.</li><li>Al final de cada artículo va la lista de fuentes, para que puedas revisarlo todo.</li><li>Si encontramos un error, corregimos el artículo.</li></ol>
<h2>¿Dónde jugar?</h2><p>{NOMBRE} forma parte de la red de <a href="{MAIN}/es/">JaJaGaming</a>, donde puedes jugar gratis los juegos de los que hablamos. Siempre lo indicamos en el artículo para que sepas a dónde te lleva cada enlace.</p></div>''', "/nosotros/")
    page("/contacto/", f"Contacto | {NOMBRE}", "Escríbenos sobre un artículo, un error o un juego que quieras ver en GuíaGamer.",
         f'''<div class="wrap narrow prose"><nav class="crumb"><a href="/">Inicio</a> › Contacto</nav><h1>Contacto</h1>
<p>¿Tienes una pregunta, quieres sugerir un juego o encontraste un error? Escríbenos a <a href="mailto:infojajagaming@gmail.com">infojajagaming@gmail.com</a>.</p>
<p>Si es un error, dinos el título del artículo y, si la tienes, la fuente que muestra el dato correcto.</p></div>''', "/contacto/")
    page("/privacidad/", f"Privacidad | {NOMBRE}", "Cómo trata GuíaGamer tus datos: sin cookies y sin rastreo.",
         f'''<div class="wrap narrow prose"><nav class="crumb"><a href="/">Inicio</a> › Privacidad</nav><h1>Privacidad</h1>
<p>Actualizado el {FECHA_ES}.</p>
<h2>Sin cookies ni rastreo</h2><p>{NOMBRE} no usa cookies, publicidad ni herramientas de analítica. Las fuentes de letra son las del sistema de tu dispositivo.</p>
<h2>Alojamiento</h2><p>El sitio está alojado en Netlify. Como cualquier servidor web, Netlify procesa datos técnicos, como tu dirección IP, para mostrar las páginas y evitar abusos.</p>
<h2>Búsqueda</h2><p>La búsqueda funciona completamente en tu navegador. Lo que escribes no se nos envía.</p>
<h2>Enlaces a otros sitios</h2><p>Si entras a un juego o a una fuente, aplica la política de privacidad de ese sitio.</p></div>''', "/privacidad/")

    page("/404.html", f"Página no encontrada | {NOMBRE}", "Esta página no existe.",
         '<div class="wrap narrow prose center"><h1>Esta página no existe</h1><p>Quizá cambió de lugar. Busca el juego que querías o vuelve al inicio.</p><p><a class="btn" href="/">Ir al inicio</a> <a class="btn ghost" href="/buscar/">Buscar</a></p></div>', "", noindex=True)

    paths = ["/", "/articulos/", "/tendencias/", "/categoria/"] + [f"/categoria/{c['slug']}/" for c in CATS] + \
            [f"/articulo/{a['slug']}/" for a in ARTICULOS] + ["/nosotros/", "/contacto/", "/privacidad/"]
    LASTMOD = {f"/articulo/{a['slug']}/": fecha(a) for a in ARTICULOS}
    LASTMOD.update({p: FECHA for p in ("/nosotros/", "/contacto/", "/privacidad/")})
    (OUT / "sitemap.xml").write_text('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n' +
        "".join(f"  <url><loc>{SITE}{p}</loc><lastmod>{LASTMOD.get(p, ULTIMA)}</lastmod></url>\n" for p in paths) + "</urlset>\n", encoding="utf-8")
    def pub(a):
        y, m, d = (int(x) for x in fecha(a).split("-"))
        return format_datetime(datetime(y, m, d, 9, 0, tzinfo=timezone.utc))
    items = "".join(f"<item><title>{e(a['titulo'])}</title><link>{SITE}/articulo/{a['slug']}/</link><guid>{SITE}/articulo/{a['slug']}/</guid><pubDate>{pub(a)}</pubDate><description>{e(a['desc'])}</description></item>" for a in ARTICULOS)
    (OUT / "rss.xml").write_text(f'<?xml version="1.0" encoding="UTF-8"?>\n<rss version="2.0"><channel><title>{NOMBRE}</title><link>{SITE}/</link><description>{SUB}</description><language>es-mx</language>{items}</channel></rss>\n', encoding="utf-8")
    (OUT / "robots.txt").write_text(f"User-agent: *\nAllow: /\nDisallow: /buscar/?\n\nSitemap: {SITE}/sitemap.xml\n", encoding="utf-8")
    print("OK:", len(paths), "páginas en el sitemap,", len(ARTICULOS), "artículos")


if __name__ == "__main__":
    build()
