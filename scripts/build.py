#!/usr/bin/env python3
"""Compile editable Markdown content into GitHub Pages HTML and a standalone review copy."""
from pathlib import Path
from html import escape
import base64
import re
import subprocess
import sys

ROOT=Path(__file__).resolve().parents[1]
DOCS=ROOT
CONTENT=ROOT/'contenido'
NAV=[('inicio','Inicio','index.html'),('docencia','Docencia','docencia.html'),('investigacion','Investigación','investigacion.html'),('ludoteca','Ludoteca','ludoteca.html'),('diseno','Diseño de juegos','diseno.html'),('ensayos','Ensayos','ensayos.html'),('cuaderno','Cuaderno','cuaderno.html'),('acerca','Sobre mí','acerca.html')]
NOTES=[
 ('fisica-de-los-juegos','Física de los juegos','sistemas','Física','Borrador','¿Podemos estudiar un juego de mesa como sistema dinámico y relacionar sus propiedades con el interés que nos despierta?'),
 ('comportamiento-antagonista','Comportamiento antagonista','decisiones','Toma de decisiones','Borrador','Situaciones en las que un jugador está dispuesto a perjudicarse con tal de que otro pierda.'),
 ('laboratorios-sociales','Los juegos como laboratorios sociales','decisiones','Toma de decisiones','Borrador','Sobre la posibilidad de diseñar experimentos sociales a partir de los juegos de mesa.'),
 ('pedagogia-adaptativa','Juegos de mesa, motivación y aprendizaje','aprendizaje','Educación','Borrador','Una propuesta pedagógica a partir del estudio de lo que nos motiva al jugar, sin recurrir a la gamificación.'),
]
PAGE_INFO={
 'docencia':'Docencia',
 'investigacion':'Investigación',
 'ludoteca':'Ludoteca Universitaria UNTDF',
 'diseno':'Diseño de juegos',
 'ensayos':'Ensayos y tentativas',
 'acerca':'Sobre mí',
}
def md(slug):
    source=(CONTENT/f'{slug}.md').read_text()
    lines=source.splitlines()
    title=lines[0].removeprefix('# ').strip()
    body='\n'.join(lines[1:]).strip()
    meta=''
    if body.startswith('**'):
        first,*remaining=body.splitlines()
        meta=first.strip('*')
        body='\n'.join(remaining).strip()
    html=subprocess.run(['pandoc','--from=markdown','--to=html5','--wrap=none'],input=body,text=True,capture_output=True,check=True).stdout
    return title,meta,html
def header(active):
    links=''.join(f'<a href="{file}"'+(' aria-current="page"' if key==active else '')+f'>{label}</a>' for key,label,file in NAV)
    return f'<a class="skip" href="#main">Saltar al contenido</a><header class="site-header"><div class="wrap"><div class="masthead"><a class="brand" href="index.html">Lucas Ferreyra</a><div class="site-label">Profesor investigador<br>IDEI - UNTDF</div></div><nav class="nav" aria-label="Navegación principal">{links}</nav></div></header>'
def footer():
    return '<footer class="wrap site-footer"><div><strong>Lucas Ferreyra</strong>Ushuaia, Tierra del Fuego.</div><div><a href="acerca.html">Sobre mí</a> · <a href="https://www.untdf.edu.ar/">UNTDF</a></div></footer>'
def card(n):
    slug,title,key,label,status,desc=n
    return f'<article class="note-card" data-note="{key}"><p class="meta">{label}</p><h3><a href="{slug}.html">{title}</a></h3><p>{desc}</p><a class="text-link" href="{slug}.html" aria-label="Leer: {escape(title)}">Leer nota</a></article>'
def card_grid():
    return '<div class="grid">'+''.join(card(n) for n in NOTES)+'</div>'
def home():
    hero_img=('<img src="assets/mesa-de-trabajo.jpg" alt="Cuaderno con diagramas, dados y fichas de madera sobre una mesa, junto a una ventana que da a montañas." width="1000" height="667"><figcaption>Imagen ilustrativa generada por IA.</figcaption>' if (DOCS/'assets/mesa-de-trabajo.jpg').exists() else '')
    return f'''<div class="wrap">
<section class="hero"><div><h1>Lucas Ferreyra</h1><p>Soy físico y docente investigador de la Universidad Nacional de Tierra del Fuego. En esta página voy a reunir los materiales de mis materias, los proyectos en los que estoy trabajando y algunos escritos sobre temas que me interesan, dentro y fuera de la universidad.</p><div class="actions"><a class="primary" href="cuaderno.html">Cuaderno de investigación</a><a class="text-link" href="docencia.html">Material de clase</a></div></div><figure class="hero-art">{hero_img}</figure></section>
<section class="section"><div class="section-head"><h2>Cuaderno de investigación</h2><a class="text-link" href="cuaderno.html">Todas las notas</a></div>{card_grid()}</section>
<section class="section"><div class="section-head"><h2>Otros contenidos</h2></div><div class="area-grid">
<article class="area"><h3><a href="docencia.html">Docencia</a></h3><p>Apuntes y guías de Física I, Matemática I y II, y material de modelado y simulación numérica.</p></article>
<article class="area"><h3><a href="investigacion.html">Investigación</a></h3><p>Modelado hidrodinámico del Canal Beagle y desarrollo de boyas derivantes.</p></article>
<article class="area"><h3><a href="ludoteca.html">Ludoteca Universitaria</a></h3><p>Juegos de mesa, préstamos y actividades de extensión de la UNTDF.</p></article>
<article class="area"><h3><a href="diseno.html">Diseño de juegos</a></h3><p>Proyectos personales, prototipos y registros de pruebas.</p></article>
<article class="area"><h3><a href="ensayos.html">Ensayos y tentativas</a></h3><p>Escritos sobre libros, música, juegos y otros temas.</p></article>
</div></section></div>'''
def notebook():
    return f'''<div class="wrap"><div class="page-top"><h1>Cuaderno de investigación</h1><p>Voy a ir anotando acá las ideas y las preguntas sobre las que estoy trabajando. Algunos textos son todavía bastante tentativos y otros quizás den lugar, más adelante, a trabajos de investigación. Los dejo fechados para poder seguir la evolución de las ideas.</p></div><section class="index-section" data-note-index><label for="buscar" class="search-label">Buscar en las notas</label><input type="search" class="search" id="buscar" placeholder="Buscar…" autocomplete="off"><div class="filters" role="group" aria-label="Filtrar por tema"><button class="filter" type="button" data-filter="todos" aria-pressed="true">Todos</button><button class="filter" type="button" data-filter="sistemas" aria-pressed="false">Física</button><button class="filter" type="button" data-filter="decisiones" aria-pressed="false">Toma de decisiones</button><button class="filter" type="button" data-filter="aprendizaje" aria-pressed="false">Educación</button></div>{card_grid()}<p class="empty" role="status" hidden>No se encontraron notas.</p></section></div>'''
def content_page(slug):
    title,meta,body=md(slug)
    aside = '<h2>Otras secciones</h2>'+''.join(f'<a href="{file}">{label}</a>' for key,label,file in NAV if key not in ('inicio',slug))
    return f'<div class="wrap"><header class="page-top"><h1>{title}</h1></header><div class="article-layout"><article class="prose">{body}</article><aside class="aside">{aside}</aside></div></div>'
def note_page(n):
    slug,title,key,label,status,desc=n
    _,meta,body=md(slug)
    aside = '<h2>Otras notas</h2>'+''.join(f'<a href="{k}.html">{t}</a>' for k,t,*_ in NOTES if k!=slug)
    return f'<div class="wrap"><header class="page-top"><a class="back" href="cuaderno.html">← Cuaderno de investigación</a><h1 style="margin-top:18px">{title}</h1><p>{meta}</p></header><div class="article-layout"><article class="prose">{body}</article><aside class="aside">{aside}</aside></div></div>'
pages={'inicio':('Inicio','inicio',home()),'cuaderno':('Cuaderno de investigación','cuaderno',notebook())}
for slug,title in PAGE_INFO.items(): pages[slug]=(title,slug,content_page(slug))
for n in NOTES: pages[n[0]]=(n[1],'cuaderno',note_page(n))
def wrapper(title,active,body,css='<link rel="stylesheet" href="assets/style.css">',js='<script defer src="assets/main.js"></script>',custom_header=None,custom_footer=None):
    return f'''<!doctype html>
<html lang="es"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1"><meta name="theme-color" content="#f6f1e7"><meta name="description" content="Lucas Ferreyra, físico y profesor investigador UNTDF. Página personal: docencia, proyectos, juegos de mesa y escritos."><title>{escape(title)} · Lucas Ferreyra</title>{css}</head><body>{custom_header or header(active)}<main id="main" tabindex="-1">{body}</main>{custom_footer or footer()}{js}</body></html>'''
DOCS.mkdir(exist_ok=True)
for slug,(title,active,body) in pages.items():
    fname='index.html' if slug=='inicio' else f'{slug}.html'
    (DOCS/fname).write_text(wrapper(title,active,body))
(DOCS/'.nojekyll').touch()
# A portable review copy, independent of any relative files or network access.
def relinks(html):
    def conv(m):
        key=m.group(1)
        return ('href="#'+('inicio' if key=='index' else key)+'"') if key=='index' or key in pages else m.group(0)
    return re.sub(r'href="([a-z-]+)\.html"',conv,html)
css='<style>'+ (DOCS/'assets/style.css').read_text()+'</style>'
js='<script>'+ (DOCS/'assets/main.js').read_text()+'''
document.querySelector('.skip')?.addEventListener('click',e=>{e.preventDefault();document.getElementById('main').focus();});
</script>'''
hero_file=DOCS/'assets/mesa-de-trabajo.jpg'
image_data='data:image/jpeg;base64,'+base64.b64encode(hero_file.read_bytes()).decode() if hero_file.exists() else ''
contents=''.join(f'<div class="preview-page" data-page="{slug}" data-group="{active}" data-title="{escape(title)}"'+('' if slug=='inicio' else ' hidden')+'>'+relinks(body).replace('assets/mesa-de-trabajo.jpg',image_data)+'</div>' for slug,(title,active,body) in pages.items())
preview=wrapper('Inicio','inicio',contents,css,js,relinks(header('inicio')),relinks(footer()))
if len(sys.argv)>1: Path(sys.argv[1]).write_text(preview)
print(f'Generadas {len(pages)} páginas estáticas.')
