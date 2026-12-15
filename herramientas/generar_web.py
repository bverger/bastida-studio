"""Genera las páginas de la web de Bastida Studio.

Uso:  python herramientas/generar_web.py
Cambia CORREO cuando tengas el correo de contacto público y vuelve a ejecutarlo.
Escribe las páginas en la carpeta web/, que es lo único que publica GitHub Pages.
"""
from pathlib import Path

CORREO = "hola.bastidastudio@gmail.com"  # vacío = se muestra como pendiente
ITCH = "https://bastida.itch.io/aerodromo"
ANIO = 2026
FECHA_PRIVACIDAD = {"es": "15 de diciembre de 2026", "en": "15 December 2026"}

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
        "h1": "Juegos hechos pieza a pieza.",
        "intro": "Bastida Studio es un estudio independiente de videojuegos. Hacemos juegos con sistemas que se entienden de un vistazo y que dan ganas de volver a jugar.",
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
        "contacto_p": "Si has encontrado un fallo, tienes una idea o simplemente quieres comentar algo de nuestros juegos, escríbenos.",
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
        "h1": "Games built piece by piece.",
        "intro": "Bastida Studio is an independent video game studio. We make games with systems you can read at a glance and that keep you coming back.",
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
        "contacto_p": "Found a bug, have an idea or just want to say something about our games? Write to us.",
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
  <p class="destacado">The game collects no personal data. From version 0.6 it sends anonymous gameplay statistics, which you can switch off.</p>
  <ul>
    <li>The game does not require an account and does not ask for your name, email or any other personal information.</li>
    <li>It contains no advertising, uses no third-party tracking and requests no device permissions.</li>
    <li>Your progress and settings (such as language and sound) are saved only on your own device. Uninstalling the game, or clearing your browser data in the web version, deletes them.</li>
  </ul>
  <h2>Anonymous gameplay statistics</h2>
  <p>To find out where players get stuck and how to improve the game, it sends short anonymous events: for example, when a game session starts, when the tutorial is finished or skipped, the result of each in-game day (flights, punctuality, money), airports reached and achievements unlocked. Each event also includes the game version, the platform (for example Android or web), the language, the screen size and whether it is a touch screen.</p>
  <ul>
    <li>The game creates a <strong>random identifier</strong> on your device so that events from the same installation can be counted together. It is not linked to you, your account or your device’s own identifiers.</li>
    <li>The events are stored in a database run by Supabase in the European Union (Frankfurt), on behalf of Bastida Studio. The game can only add events: it cannot read them back. As with any internet connection, the server can see your IP address while receiving the data, but it is not stored with the events.</li>
    <li>They are used only to improve the game. They are not sold, not shared with anyone else and not used for advertising. They are kept for at most two years.</li>
    <li><strong>You can switch them off at any time</strong> in the main menu (“Anonymous stats: ON/OFF”). When switched off, nothing more is sent.</li>
  </ul>
  <h2 id="delete">Deleting your data</h2>
  <p>You can ask us to delete the statistics sent from your game at any time, without giving any reason. Because they are anonymous, we need a few details to find them: write to {contacto_en} with the subject “Delete my data”, and tell us the platform (Android or web), the game language and the approximate dates and times you played. We will delete the events that match within 30 days and confirm it by email. If we cannot tell them apart from other players’ events with certainty, we will let you know.</p>
  <p>To stop sending statistics, switch them off in the main menu. Uninstalling the game also deletes its random identifier, so a new installation is not linked to the old one.</p>
  <h2>Web version</h2>
  <p>The web version is hosted on itch.io. When you visit that page, itch.io may process data under <a href="https://itch.io/docs/legal/privacy-policy">its own privacy policy</a>.</p>
  <h2>Children</h2>
  <p>The game collects no personal data from anyone, including children.</p>
  <h2>Changes</h2>
  <p>If a future version changes any of the above, this policy will be updated before that version is released.</p>
  <h2>Contact</h2>
  <p>{contacto_en}.</p>

  <hr class="separador" id="es">

  <h1 lang="es">Política de privacidad — Aeródromo</h1>
  <div lang="es">
  <p class="fecha">Última actualización: {FECHA_PRIVACIDAD['es']}</p>
  <p>Aeródromo («el juego») está publicado por Bastida Studio.</p>
  <p class="destacado">El juego no recoge datos personales. Desde la versión 0.6 envía estadísticas de juego anónimas, que puedes desactivar.</p>
  <ul>
    <li>No requiere cuenta ni pide tu nombre, correo ni ningún otro dato personal.</li>
    <li>No contiene publicidad, no usa seguimiento de terceros y no solicita ningún permiso del dispositivo.</li>
    <li>Tu progreso y tus ajustes (idioma, sonido) se guardan solo en tu dispositivo. Al desinstalar el juego, o al borrar los datos del navegador en la versión web, se eliminan.</li>
  </ul>
  <h2>Estadísticas de juego anónimas</h2>
  <p>Para saber dónde se atascan los jugadores y cómo mejorar el juego, este envía eventos breves y anónimos: por ejemplo, cuándo empieza una sesión, si se termina o se salta el tutorial, el resultado de cada día de juego (vuelos, puntualidad, dinero), los aeropuertos alcanzados y los logros desbloqueados. Cada evento incluye también la versión del juego, la plataforma (por ejemplo Android o web), el idioma, el tamaño de pantalla y si es táctil.</p>
  <ul>
    <li>El juego crea en tu dispositivo un <strong>identificador aleatorio</strong> para poder contar juntos los eventos de una misma instalación. No está vinculado a ti, a ninguna cuenta ni a los identificadores del dispositivo.</li>
    <li>Los eventos se guardan en una base de datos de Supabase en la Unión Europea (Fráncfort), por encargo de Bastida Studio. El juego solo puede añadir eventos, no leerlos. Como en cualquier conexión a internet, el servidor ve tu dirección IP al recibir los datos, pero no se guarda junto a los eventos.</li>
    <li>Se usan solo para mejorar el juego. No se venden, no se comparten con nadie y no se usan para publicidad. Se conservan como máximo dos años.</li>
    <li><strong>Puedes desactivarlas cuando quieras</strong> en el menú principal («Estadísticas anónimas: SÍ/NO»). Desactivadas, no se envía nada más.</li>
  </ul>
  <h2 id="borrar">Borrar tus datos</h2>
  <p>Puedes pedirnos que borremos las estadísticas enviadas desde tu juego cuando quieras, sin dar ningún motivo. Como son anónimas, necesitamos algunos datos para encontrarlas: escribe a {contacto_es} con el asunto «Borrar mis datos» e indica la plataforma (Android o web), el idioma del juego y las fechas y horas aproximadas en que jugaste. Borraremos los eventos que coincidan en un plazo de 30 días y te lo confirmaremos por correo. Si no pudiéramos distinguirlos con seguridad de los de otros jugadores, te lo diremos.</p>
  <p>Para dejar de enviar estadísticas, desactívalas en el menú principal. Al desinstalar el juego también se borra su identificador aleatorio, así que una instalación nueva no queda vinculada a la anterior.</p>
  <h2>Versión web</h2>
  <p>La versión web está alojada en itch.io. Al visitar esa página, itch.io puede tratar datos según <a href="https://itch.io/docs/legal/privacy-policy">su propia política de privacidad</a>.</p>
  <h2>Menores</h2>
  <p>El juego no recoge datos personales de nadie, tampoco de menores.</p>
  <h2>Cambios</h2>
  <p>Si una versión futura cambiara algo de lo anterior, esta política se actualizará antes de publicar esa versión.</p>
  <h2>Contacto</h2>
  <p>{contacto_es}.</p>
  </div>
</main>"""
    return f"""{head(t, base, 'Privacy Policy — Aeródromo · Bastida Studio', 'Privacy policy of the game Aeródromo by Bastida Studio: no personal data, anonymous gameplay statistics that you can switch off.')}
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
