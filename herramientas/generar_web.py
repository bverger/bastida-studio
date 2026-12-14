"""Genera las páginas de la web de Bastida Studio.

Uso:  python herramientas/generar_web.py
Cambia CORREO cuando tengas el correo de contacto público y vuelve a ejecutarlo.
Escribe las páginas en la carpeta web/, que es lo único que publica GitHub Pages.
"""
from pathlib import Path

CORREO = ""  # p. ej. "hola@bastidastudio.com"; vacío = se muestra como pendiente
ITCH = "https://bastida.itch.io/aerodromo"
ANIO = 2026
FECHA_PRIVACIDAD = {"es": "14 de diciembre de 2026", "en": "14 December 2026"}

RAIZ = Path(__file__).resolve().parent.parent / "web"

LOGO_SVG = (
    '<svg viewBox="0 0 260 170" role="img" aria-label="Bastida Studio">'
    '<path d="M0 160 C 50 150, 70 118, 130 112 C 190 118, 210 150, 260 160 Z" fill="#26221E"/>'
    '<path d="M70 118 L70 58 L86 58 L86 44 L104 44 L104 58 L121 58 L121 44 L139 44 L139 58 L156 58 '
    'L156 44 L174 44 L174 58 L190 58 L190 118 Z" fill="#26221E"/>'
    '<rect x="119" y="78" width="22" height="34" rx="11" fill="#A9472A"/></svg>'
)

T = {
    "es": {
        "lang": "es",
        "titulo": "Bastida Studio — juegos independientes",
        "desc": "Bastida Studio es un pequeño estudio independiente de videojuegos: Aeródromo (control aéreo), Aquae (ciudades romanas y agua) y Aggro (mazmorras de extracción).",
        "nav_juegos": "Juegos",
        "nav_contacto": "Contacto",
        "otro_idioma": "EN",
        "otro_idioma_titulo": "English",
        "h1": "Un estudio pequeño, tres mundos distintos.",
        "intro": "Bastida Studio es un estudio independiente de una sola persona. Hago juegos con sistemas que se entienden de un vistazo: desde partidas cortas en el móvil hasta ciudades romanas que crecen durante horas.",
        "seccion_juegos": "Ya disponible",
        "seccion_desarrollo": "En desarrollo",
        "juego_sub": "Control aéreo · gestión",
        "juego_p1": "Haz de controlador aéreo de un aeródromo pequeño que quiere crecer. Arrastra cada avión hasta la pista para darle permiso de aterrizaje, llévalo a una puerta, atiéndelo y mándalo de vuelta a despegar.",
        "juego_p2": "Cuanto más puntual seas, más reputación e ingresos para ampliar el aeropuerto.",
        "lista": [
            "3 aeropuertos con su propio clima: Costa Clara, Duna Dorada y Fiordo Blanco.",
            "7 tipos de aeronave, de avionetas a jumbos, helicópteros e hidroaviones.",
            "15 obras y mejoras: segunda pista, radar, ILS, torre automática…",
            "Emergencias MAYDAY, vuelos VIP, metas diarias y 17 logros.",
        ],
        "jugar": "Jugar gratis en el navegador",
        "play_pronto": "Google Play · próximamente",
        "datos": ["Gratis", "Sin anuncios", "Móvil y ordenador", "Español e inglés"],
        "gif_alt": "Aviones aterrizando, yendo a puerta y despegando en Aeródromo",
        "capturas": [("costa_clara", "Costa Clara"), ("duna_dorada", "Duna Dorada con tormenta de arena"),
                     ("fiordo_blanco", "Fiordo Blanco nevado"), ("build", "Panel de obras y mejoras")],
        "proyectos": [
            {"id": "aquae", "titulo": "Aquae", "genero": "Constructor de ciudades romanas",
             "estado": "En desarrollo · PC", "portada": ("aquae-ciudad", "Una colonia romana con casas de tejas rojas junto a un canal"),
             "texto": "Funda una colonia romana y hazla crecer trayendo agua desde manantiales cada vez más lejanos. El agua baja por la pendiente, se embalsa y se pierde: canales, túneles, arcos y sifones, como hicieron los ingenieros de Roma.",
             "lista": ["Ciudadanos que se ven vivir y trabajar, uno a uno.",
                       "Trigo, olivo y vid: pan, aceite y vino.",
                       "Acueductos, castellum, termas y basílica, fieles a la Roma real."],
             "miniaturas": [("aquae-acueducto", "Acueducto y castellum"), ("aquae-atardecer", "La ciudad al atardecer"), ("aquae-vista-aerea", "Vista aérea del valle y el río")]},
            {"id": "aggro", "titulo": "Aggro", "genero": "Mazmorras de extracción",
             "estado": "En desarrollo · PC", "portada": ("aggro-portada", "Un mago se enfrenta a un minero gigante en una cueva"),
             "texto": "Entra en las minas, llena la mochila y sal vivo por un portal para quedarte con el botín. Si caes, lo pierdes todo, también lo que llevabas puesto.",
             "lista": ["Combate táctico por grupos: elige bien a quién atacas primero.",
                       "Talentos por niveles y una barra de cinco hechizos a tu medida.",
                       "Magos rivales que buscan el mismo botín, y una mina que se derrumba."],
             "miniaturas": [("aggro-mina", "Una veta de cobre en la mina"), ("aggro-combate", "Combate con hechizos de escarcha"), ("aggro-campamento", "El campamento de la hoguera")]},
        ],
        "contacto_h": "¿Hablamos?",
        "contacto_p": "Si has encontrado un fallo, tienes una idea o simplemente quieres comentar algo del juego, escríbeme.",
        "correo_pendiente": "Correo de contacto: próximamente",
        "privacidad_link": "Privacidad de Aeródromo",
    },
    "en": {
        "lang": "en",
        "titulo": "Bastida Studio — independent games",
        "desc": "Bastida Studio is a small independent game studio: Aeródromo (air traffic control), Aquae (Roman cities and water) and Aggro (extraction dungeon crawler).",
        "nav_juegos": "Games",
        "nav_contacto": "Contact",
        "otro_idioma": "ES",
        "otro_idioma_titulo": "Español",
        "h1": "One small studio, three different worlds.",
        "intro": "Bastida Studio is a one-person independent studio. I make games with systems you can read at a glance: from short sessions on your phone to Roman cities that grow for hours.",
        "seccion_juegos": "Out now",
        "seccion_desarrollo": "In development",
        "juego_sub": "Air traffic control · management",
        "juego_p1": "Be the air traffic controller of a small airfield that wants to grow. Drag each plane to the runway to clear it to land, take it to a gate, service it and send it off again.",
        "juego_p2": "The more punctual you are, the more reputation and income you get to expand the airport.",
        "lista": [
            "3 airports with their own weather: Costa Clara, Duna Dorada and Fiordo Blanco.",
            "7 kinds of aircraft, from light planes to jumbos, helicopters and seaplanes.",
            "15 buildings and upgrades: second runway, radar, ILS, automatic tower…",
            "MAYDAY emergencies, VIP flights, daily goals and 17 achievements.",
        ],
        "jugar": "Play free in your browser",
        "play_pronto": "Google Play · coming soon",
        "datos": ["Free", "No ads", "Phone and desktop", "English and Spanish"],
        "gif_alt": "Planes landing, taxiing to gates and taking off in Aeródromo",
        "capturas": [("costa_clara", "Costa Clara"), ("duna_dorada", "Duna Dorada during a sandstorm"),
                     ("fiordo_blanco", "Snowy Fiordo Blanco"), ("build", "Build and upgrades panel")],
        "proyectos": [
            {"id": "aquae", "titulo": "Aquae", "genero": "Roman city builder",
             "estado": "In development · PC", "portada": ("aquae-ciudad", "A Roman colony with red-tiled houses next to a canal"),
             "texto": "Found a Roman colony and make it grow by bringing water from springs further and further away. Water runs downhill, pools and gets lost: canals, tunnels, arches and siphons, just like Rome's engineers built them.",
             "lista": ["Citizens you can watch living and working, one by one.",
                       "Wheat, olives and vines: bread, oil and wine.",
                       "Aqueducts, castellum, baths and basilica, true to real Rome."],
             "miniaturas": [("aquae-acueducto", "Aqueduct and castellum"), ("aquae-atardecer", "The city at sunset"), ("aquae-vista-aerea", "Aerial view of the valley and river")]},
            {"id": "aggro", "titulo": "Aggro", "genero": "Extraction dungeon crawler",
             "estado": "In development · PC", "portada": ("aggro-portada", "A mage faces a giant miner in a cave"),
             "texto": "Go down into the mines, fill your backpack and get out alive through a portal to keep the loot. If you fall, you lose everything, including what you were wearing.",
             "lista": ["Tactical group combat: choose carefully who you pull first.",
                       "Tiered talents and a five-spell action bar of your own.",
                       "Rival mages after the same loot, and a mine that collapses."],
             "miniaturas": [("aggro-mina", "A copper vein in the mine"), ("aggro-combate", "Combat with frost spells"), ("aggro-campamento", "The campfire camp")]},
        ],
        "contacto_h": "Get in touch",
        "contacto_p": "Found a bug, have an idea or just want to say something about the game? Write to me.",
        "correo_pendiente": "Contact email: coming soon",
        "privacidad_link": "Aeródromo privacy policy",
    },
}


def cabecera(t, base, enlace_otro):
    return f"""<header class="cabecera">
  <div class="contenedor">
    <a class="marca" href="{base}{'en/' if t['lang'] == 'en' else ''}">
      {LOGO_SVG}
      <span class="marca-texto"><b>BASTIDA</b><span>STUDIO</span></span>
    </a>
    <nav class="menu">
      <a class="ocultar-movil" href="{base}{'en/' if t['lang'] == 'en' else ''}#juegos">{t['nav_juegos']}</a>
      <a class="ocultar-movil" href="{base}{'en/' if t['lang'] == 'en' else ''}#contacto">{t['nav_contacto']}</a>
      <a class="idioma" href="{enlace_otro}" hreflang="{'es' if t['lang'] == 'en' else 'en'}" title="{t['otro_idioma_titulo']}">{t['otro_idioma']}</a>
    </nav>
  </div>
</header>"""


def pie(t, base):
    return f"""<footer class="pie">
  <div class="contenedor">
    <span>© {ANIO} Bastida Studio</span>
    <a href="{base}aerodromo/privacidad.html">{t['privacidad_link']}</a>
  </div>
</footer>"""


def head(t, base, titulo, desc, canonico=""):
    return f"""<!DOCTYPE html>
<html lang="{t['lang']}">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{titulo}</title>
<meta name="description" content="{desc}">
<meta property="og:title" content="{titulo}">
<meta property="og:description" content="{desc}">
<meta property="og:type" content="website">
<meta name="theme-color" content="#F2ECE1">
<link rel="icon" href="{base}img/favicon.svg" type="image/svg+xml">
<link rel="stylesheet" href="{base}estilos.css">
</head>
<body>"""


def correo_html(t):
    if CORREO:
        return f'<a class="correo" href="mailto:{CORREO}">{CORREO}</a>'
    return f'<span class="correo">{t["correo_pendiente"]}</span>'


def tarjeta(pr, base):
    img, alt = pr["portada"]
    lista = "".join(f"<li>{x}</li>" for x in pr["lista"])
    minis = "".join(
        f'<a href="{base}img/{n}.webp"><img src="{base}img/{n}.webp" alt="{a}" loading="lazy" width="1200" height="675"></a>'
        for n, a in pr["miniaturas"])
    return f"""      <article class="proyecto" id="{pr['id']}">
        <a class="proyecto-imagen" href="{base}img/{img}.webp"><img src="{base}img/{img}.webp" alt="{alt}" loading="lazy" width="1200" height="675"></a>
        <div class="proyecto-cuerpo">
          <span class="estado">{pr['estado']}</span>
          <h3>{pr['titulo']} <small>{pr['genero']}</small></h3>
          <p>{pr['texto']}</p>
          <ul class="lista">{lista}</ul>
          <div class="miniaturas">{minis}</div>
        </div>
      </article>"""


def portada(code):
    t = T[code]
    base = "../" if code == "en" else ""
    otro = "../" if code == "en" else "en/"
    lista = "\n".join(f"          <li>{x}</li>" for x in t["lista"])
    datos = "".join(f"<span>{x}</span>" for x in t["datos"])
    capturas = "\n".join(
        f'      <a href="{base}img/{code}-{n}.webp"><img src="{base}img/{code}-{n}.webp" alt="{alt}" loading="lazy" width="1200" height="540"></a>'
        for n, alt in t["capturas"])
    proyectos = "\n".join(tarjeta(pr, base) for pr in t["proyectos"])
    return f"""{head(t, base, t['titulo'], t['desc'])}
{cabecera(t, base, otro)}
<main>
  <section class="presentacion contenedor">
    <h1>{t['h1']}</h1>
    <p>{t['intro']}</p>
  </section>

  <section class="contenedor" id="juegos">
    <h2 class="seccion-titulo">{t['seccion_juegos']}</h2>
    <article class="juego" id="aerodromo">
      <div class="juego-video">
        <img src="{base}img/aerodromo.gif" alt="{t['gif_alt']}" width="800" height="360">
      </div>
      <div class="juego-cuerpo">
        <div>
          <div class="juego-titulo">
            <img src="{base}img/aerodromo-icono.png" alt="" width="64" height="64">
            <h2>Aeródromo <small>{t['juego_sub']}</small></h2>
          </div>
          <p>{t['juego_p1']}</p>
          <p>{t['juego_p2']}</p>
          <div class="botones">
            <a class="boton boton-principal" href="{ITCH}">{t['jugar']} →</a>
            <span class="boton boton-pronto">{t['play_pronto']}</span>
          </div>
          <div class="datos">{datos}</div>
        </div>
        <ul class="lista">
{lista}
        </ul>
      </div>
      <div class="capturas">
{capturas}
      </div>
    </article>
  </section>

  <section class="contenedor desarrollo" id="en-desarrollo">
    <h2 class="seccion-titulo">{t['seccion_desarrollo']}</h2>
    <div class="proyectos">
{proyectos}
    </div>
  </section>

  <section class="contacto contenedor" id="contacto">
    <h2>{t['contacto_h']}</h2>
    <p>{t['contacto_p']}</p>
    {correo_html(t)}
  </section>
</main>
{pie(t, base)}
</body>
</html>
"""


def privacidad():
    t = T["en"]
    base = "../"
    contacto_en = f'<a href="mailto:{CORREO}">{CORREO}</a>' if CORREO else "see the contact section of this website"
    contacto_es = f'<a href="mailto:{CORREO}">{CORREO}</a>' if CORREO else "consulta la sección de contacto de esta web"
    cuerpo = f"""<main class="contenedor legal">
  <h1>Privacy Policy — Aeródromo</h1>
  <p class="fecha">Last updated: {FECHA_PRIVACIDAD['en']} · <a href="#es">Leer en español</a></p>
  <p>Aeródromo (“the game”) is published by Bastida Studio.</p>
  <p class="destacado">The game does not collect, store on any server, or share any personal data.</p>
  <ul>
    <li>The game does not require an account and does not ask for your name, email or any other personal information.</li>
    <li>The game does not connect to the internet, contains no advertising and uses no analytics or tracking tools.</li>
    <li>The game requests no device permissions.</li>
    <li>Your progress and settings (such as language and sound) are saved only on your own device. Uninstalling the game, or clearing your browser data in the web version, deletes them.</li>
  </ul>
  <h2>Web version</h2>
  <p>The web version is hosted on itch.io. When you visit that page, itch.io may process data under <a href="https://itch.io/docs/legal/privacy-policy">its own privacy policy</a>; the game itself sends nothing.</p>
  <h2>Children</h2>
  <p>Since the game collects no data, it collects none from children.</p>
  <h2>Changes</h2>
  <p>If a future version changes any of the above, this policy will be updated before that version is released.</p>
  <h2>Contact</h2>
  <p>{contacto_en}.</p>

  <hr class="separador" id="es">

  <h1 lang="es">Política de privacidad — Aeródromo</h1>
  <div lang="es">
  <p class="fecha">Última actualización: {FECHA_PRIVACIDAD['es']}</p>
  <p>Aeródromo («el juego») está publicado por Bastida Studio.</p>
  <p class="destacado">El juego no recoge, no almacena en ningún servidor y no comparte ningún dato personal.</p>
  <ul>
    <li>No requiere cuenta ni pide tu nombre, correo ni ningún otro dato personal.</li>
    <li>No se conecta a internet, no contiene publicidad y no usa herramientas de analítica ni de seguimiento.</li>
    <li>No solicita ningún permiso del dispositivo.</li>
    <li>Tu progreso y tus ajustes (idioma, sonido) se guardan solo en tu dispositivo. Al desinstalar el juego, o al borrar los datos del navegador en la versión web, se eliminan.</li>
  </ul>
  <h2>Versión web</h2>
  <p>La versión web está alojada en itch.io. Al visitar esa página, itch.io puede tratar datos según <a href="https://itch.io/docs/legal/privacy-policy">su propia política de privacidad</a>; el juego en sí no envía nada.</p>
  <h2>Menores</h2>
  <p>Como el juego no recoge datos, tampoco los recoge de menores.</p>
  <h2>Cambios</h2>
  <p>Si una versión futura cambiara algo de lo anterior, esta política se actualizará antes de publicar esa versión.</p>
  <h2>Contacto</h2>
  <p>{contacto_es}.</p>
  </div>
</main>"""
    return f"""{head(t, base, 'Privacy Policy — Aeródromo · Bastida Studio', 'Privacy policy of the game Aeródromo by Bastida Studio: the game collects no personal data.')}
{cabecera(t, base, '../')}
{cuerpo}
{pie(t, base)}
</body>
</html>
"""


def main():
    (RAIZ / "en").mkdir(exist_ok=True)
    (RAIZ / "aerodromo").mkdir(exist_ok=True)
    (RAIZ / "index.html").write_text(portada("es"), encoding="utf-8")
    (RAIZ / "en" / "index.html").write_text(portada("en"), encoding="utf-8")
    (RAIZ / "aerodromo" / "privacidad.html").write_text(privacidad(), encoding="utf-8")
    print("Web generada en", RAIZ)


if __name__ == "__main__":
    main()
