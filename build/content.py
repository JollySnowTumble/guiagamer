# -*- coding: utf-8 -*-
"""Contenido de GuíaGamer: categorías y artículos (español de México).
Cada artículo: datos comprobados con las fuentes de 'fuentes'.
Campos opcionales: 'fecha' (AAAA-MM-DD, fecha de publicación; si falta se usa la del sitio),
'seo_title' (<title> distinto del H1), 'facts' (lista de (dato, valor) para la ficha),
'antojo' (texto del recuadro "Jugar"), 'botones' (lista de (texto, url)) y 'donde'
(título de la sección de enlaces para jugar).
El primer elemento de ARTICULOS es el más reciente; 'tendencia': 1 sale como destacado."""

MAIN = "https://jajagaming.com"

CATS = [
    {"slug": "rompecabezas", "nombre": "Rompecabezas",
     "intro": "Buscaminas, sudoku y otros juegos para pensar con calma, sin prisas."},
    {"slug": "juegos-de-mesa", "nombre": "Juegos de mesa",
     "intro": "Dominó, parchís, gato y los clásicos de toda la vida, ahora en la pantalla."},
    {"slug": "cartas", "nombre": "Cartas",
     "intro": "Solitarios y juegos de cartas que se juegan en un ratito."},
    {"slug": "navidad", "nombre": "Juegos de Navidad", "chip": ("#fde4e1", "#a3221a"),
     "intro": "Juegos navideños gratis con Santa, renos y nieve para jugar en el navegador."},
    {"slug": "relajantes", "nombre": "Juegos relajantes", "chip": ("#e8e1fb", "#4a2f8f"),
     "intro": "Juegos cozy para bajar el ritmo: lluvia, música tranquila y cero presión."},
    {"slug": "habilidad", "nombre": "Juegos de habilidad", "chip": ("#ffe3cc", "#a3400a"),
     "intro": "Saltos, reflejos y trampas para medir tu paciencia en juegos difíciles online."},
]

ARTICULOS = [
{
"slug": "troll-levels-juego-habilidad",
"fecha": "2026-12-21",
"cat": "habilidad", "tendencia": 3, "juego": "troll-levels", "tint": "#b3261e",
"seo_title": "Troll Levels: plataformas 2D llenas de trampas gratis",
"titulo": "Troll Levels: el reto de plataformas que se burla de tus reflejos",
"corto": "Troll Levels",
"desc": "¿Crees que puedes superar Troll Levels? Esquiva pisos falsos, botones trampa y picos sorpresa en este reto 2D gratis en navegador. ¡Pruébalo ya!",
"plataforma": "Navegador en celular, tableta y PC",
"creador": "JaJaGaming",
"facts": [
    ("Juego", "Troll Levels (Niveles Troll)"),
    ("Tipo", "Plataformas 2D con trampas"),
    ("Niveles", "5, abiertos desde el inicio"),
    ("Plataforma", "Navegador en celular, tableta y PC"),
    ("Precio", "Gratis, sin descargas (0,2 MB)"),
    ("Creador", "JaJaGaming"),
],
"antojo": "<b>¿Crees que no te van a trolear?</b> Juega Troll Levels gratis en JaJaGaming, al instante en el navegador y sin descargas.",
"botones": [
    ("▶ Jugar Troll Levels", MAIN + "/es/juegos/troll-levels/"),
    ("▶ Juegos de habilidad", MAIN + "/es/categoria/habilidad/"),
],
"donde": "¿Dónde jugar Troll Levels gratis?",
"jugar": [
    ("Troll Levels en JaJaGaming", MAIN + "/es/juegos/troll-levels/"),
    ("Más juegos de habilidad gratis en JaJaGaming", MAIN + "/es/categoria/habilidad/"),
],
"cuerpo": """
<p>Ves un piso firme frente a ti, das un paso confiado y, en un instante, desaparece bajo tus pies mientras unas nubes al fondo se ríen de tu caída. Si te ha pasado algo así, bienvenido a <strong>Troll Levels</strong>, un juego troll de plataformas 2D hecho para jugarte bromas en cada tramo. Aquí tu verdadero rival no es un reloj, sino tu propia confianza. ¿Crees que puedes llegar a la meta sin caer en sus engaños y sin perder la paciencia?</p>
<h2 id="que-es">¿Qué es Troll Levels?</h2>
<p>Conocido en español como <em>Niveles Troll</em>, es un título original de JaJaGaming pensado para un solo jugador y clasificado para mayores de 13 años dentro de las categorías de Habilidad y Arcade. Si disfrutas los juegos difíciles online, aquí encontrarás cinco niveles troll donde casi cualquier elemento busca hacerte caer con humor.</p>
<p>Corre directo en el navegador mediante tecnología HTML5 Canvas, pesa apenas 0,2 MB y no exige descargas. Funciona en celular (en vertical u horizontal), tableta y PC, es completamente gratis y ofrece interfaz en español e inglés con el botón <strong>ES/EN</strong>.</p>
<h2 id="como-jugar">Cómo jugar Troll Levels</h2>
<h3>Controles en celular y en PC</h3>
<p>Los controles son directos para que puedas reaccionar al instante:</p>
<table>
<thead><tr><th>Acción</th><th>Botón táctil</th><th>Teclas en PC</th></tr></thead>
<tbody>
<tr><td>Caminar</td><td>◀ ▶</td><td>A / D o ← →</td></tr>
<tr><td>Saltar</td><td><strong>SALTAR</strong></td><td>Espacio, W o ↑</td></tr>
<tr><td>Reintentar</td><td><strong>↻</strong></td><td>R</td></tr>
<tr><td>Elegir nivel</td><td>Barra superior (1–5)</td><td>1–5</td></tr>
<tr><td>Pausar</td><td>Botón de pausa</td><td>P o Esc</td></tr>
</tbody>
</table>
<p>Un detalle clave: un toque corto en <strong>SALTAR</strong> te da un brinco bajito, mientras que dejarlo presionado te permite saltar más alto. También puedes apagar o prender el sonido y elegir entre cinco colores para tu personaje (el rojo viene por defecto).</p>
<h3>El objetivo: encontrar la puerta de verdad</h3>
<p>La indicación inicial parece sencilla: caminar hacia la puerta con bandera y cruzarla. El problema es que el juego ama romper esa promesa apenas te acercas. Entre accesos falsos, salidas que cambian de lugar y puertas con candado, tu misión real es descubrir qué entrada es auténtica y cruzarla de una pieza.</p>
<h3>Caer, reintentar y el contador FALLOS</h3>
<p>Aquí no existen vidas limitadas ni pantallas largas de espera. Cada vez que caes en una trampa, el marcador <strong>FALLOS</strong> suma uno; luego tocas <strong>↻</strong> o presionas R y vuelves a intentarlo al instante. Además, al fallar aparece un mensaje burlón que explica qué te atrapó y suele servirte como pista para superarlo.</p>
<h3>Los 5 niveles</h3>
<p>Los cinco retos vienen abiertos desde el primer minuto, así que puedes cambiar entre ellos con la barra superior o las teclas 1–5. Cada etapa es más larga que la anterior y estos niveles troll suben la malicia poco a poco. El quinto, marcado como «5 %», mide casi el doble que el primero y concentra más sorpresas. Cada vez que superas un nivel aparece <strong>¡NIVEL COMPLETADO!</strong>, que te reta a seguir con trampas aún más pasadas de lanza.</p>
<h2 id="caracteristicas">Características destacadas</h2>
<ul>
<li><strong>Ultraligero y sin descargas:</strong> solo pesa 0,2 MB en HTML5 Canvas y carga directo en tu navegador.</li>
<li><strong>Multidispositivo real:</strong> juega gratis en PC, tableta o celular, tanto en posición vertical como horizontal.</li>
<li><strong>Cinco niveles abiertos de inicio:</strong> explora del 1 al 5 en el orden que quieras, sin esperar desbloqueos.</li>
<li><strong>Reinicio instantáneo:</strong> sin límite de vidas; presionas R o tocas ↻ y vuelves a intentarlo al momento.</li>
<li><strong>Humor con sabor mexicano:</strong> las trampas te gritan avisos como «¡Cantaste victoria muy pronto!» o «¡Aguas con el techo!» mientras las nubes se ríen al fondo.</li>
<li><strong>Toque personal:</strong> elige entre cinco colores para tu personaje y controla el sonido cuando quieras.</li>
<li><strong>Dos idiomas a un clic:</strong> cambia la interfaz entre español e inglés con el botón ES/EN.</li>
</ul>
<h2 id="trampas">Las trampas más famosas</h2>
<p>Parte del encanto de Troll Levels está en voltear lo que cualquier jugador da por hecho. Estas son algunas de las jugadas más traicioneras que te esperan:</p>
<ul>
<li><strong>Pisos, picos y techos sorpresa:</strong> suelos que se hunden al pisarlos, picos que corren hacia ti, bloques invisibles que te dan un coscorrón con un «¡Pum!» y avisos de peligro en el techo.</li>
<li><strong>Botones al revés:</strong> el botón verde ✓ deja caer una pesa de 10T, mientras que el rojo ✕ —el que parece peligroso— es el que realmente abre paso.</li>
<li><strong>El ojo gigante:</strong> avanza mientras duerme (Zzz) y quédate quieto en el piso si se pone rojo; el amarillo avisa antes, y recuerda que brincar también cuenta como moverte.</li>
<li><strong>Soles con maña:</strong> unos caen cuando saltas y otros te castigan si te detienes demasiado, con un «¡Deja de campear!».</li>
<li><strong>Cajas de madera engañosas:</strong> se ven iguales, pero según la etapa se hunden, aguantan tu peso o salen disparadas hacia los picos del techo.</li>
</ul>
<h2 id="consejos">Consejos y trucos</h2>
<ul>
<li><strong>Lee cada mensaje al caer:</strong> las frases tras un fallo no solo dan risa; casi siempre delatan la trampa y cómo librarla.</li>
<li><strong>Mide la altura de tus brincos:</strong> usa toques cortos en SALTAR para saltos bajos y deja presionado solo cuando necesites más altura.</li>
<li><strong>Ignora las estrellas brillantes:</strong> aunque parezcan premio extra, son un anzuelo; pasa de largo sin tocarlas.</li>
<li><strong>Adelanta el salto en las orillas:</strong> si topas con pegamento oculto en un borde, brinca un paso antes para no quedarte atorado.</li>
<li><strong>Desconfía de lo bonito:</strong> puertas y botones pueden mentirte; fíjate en el color de la bandera y prueba lo opuesto cuando algo se vea demasiado fácil.</li>
<li><strong>Aprovecha las teclas 1–5 y R:</strong> si un tramo se te atora, reinicia en seco con R o cambia de etapa para volver después con la mente fresca.</li>
</ul>
<h2 id="por-que-jugar">¿Por qué jugar Troll Levels?</h2>
<p>Dentro de los juegos difíciles online, este juego troll destaca por convertir cada error en una carcajada. Sus partidas son breves y directas, perfectas para despejarte unos minutos y medir tu paciencia en un juego de plataformas 2D donde el ingenio pesa más que la prisa.</p>
<p>Además, al ser uno de esos juegos de habilidad gratis que abres directo en el navegador, resulta ideal para retar a tus amigos a ver quién completa las cinco etapas con menos FALLOS.</p>
<h2 id="preguntas-frecuentes">Preguntas frecuentes sobre Troll Levels</h2>
<h3>¿Se puede jugar en el celular?</h3>
<p>Sí, funciona directo en el navegador de tu celular, ya sea en vertical u horizontal, además de en tableta y PC. Pesa apenas 0,2 MB en HTML5 Canvas, no pide descargas y trae botones táctiles claros como ◀ ▶, SALTAR y ↻ para reaccionar rápido.</p>
<h3>¿Troll Levels es gratis?</h3>
<p>Sí, es totalmente gratis y se juega en el navegador sin descargar nada. Es un título original de JaJaGaming para un solo jugador, pensado para mayores de 13 años, con los cinco niveles abiertos desde el inicio y cambio entre español e inglés con ES/EN.</p>
<h3>¿Cuántos niveles tiene y es imposible de pasar?</h3>
<p>Tiene cinco niveles abiertos desde el principio, y todos se pueden superar aunque parezcan injustos al primer intento. Cada etapa es más larga que la anterior y el quinto nivel, identificado como «5 %», dura casi el doble que el primero y concentra la mayor cantidad de trampas.</p>
<h3>¿Se guarda mi progreso o mi récord de FALLOS?</h3>
<p>No, el juego no guarda tu avance ni tus marcas personales. Si recargas la página, el contador de FALLOS regresa a cero. Lo único que se mantiene guardado entre visitas son tus preferencias básicas: el idioma seleccionado, el ajuste de sonido y el color de tu personaje.</p>
<h3>¿Por qué no puedo saltar en la orilla?</h3>
<p>Cuando intentas brincar al filo de una plataforma y tu personaje no responde, significa que pisaste una tira oculta de pegamento; el propio juego te avisa con un «¡Pegamento! ¡No puedes saltar!». La solución es muy sencilla: salta un paso antes de llegar al borde.</p>
<h3>¿Cómo distingo la puerta falsa y por qué me eliminó la estrella?</h3>
<p>La puerta falsa se reconoce porque tiene piedra y bandera rojas, mientras que en el cuarto nivel la puerta verdadera lleva candado y pide conseguir primero una llave dorada. En cuanto a la estrella brillante que ves flotando, no es un premio: es un señuelo que conviene esquivar.</p>
<h2 id="conclusion">¿Te animas al reto?</h2>
<p>Si te gustan los retos rápidos que ponen a prueba tus reflejos y tu buen humor, Troll Levels tiene todo para atraparte un buen rato. Cada trampa sorprende, cada caída arranca una risa y superar la etapa «5 %» se siente como toda una hazaña. ¿Te animas a comprobar con cuántos FALLOS llegas al final? Entra ahora, <a href="https://jajagaming.com/es/juegos/troll-levels/">juega Troll Levels gratis</a> y luego descubre <a href="https://jajagaming.com/es/categoria/habilidad/">más juegos de habilidad gratis en JaJaGaming</a>.</p>
""",
"fuentes": [
    ("Troll Levels – página del juego en JaJaGaming (cómo jugar, trucos, información y preguntas)", MAIN + "/es/juegos/troll-levels/"),
],
},
{
"slug": "van-santai-juego-cozy-camper-van",
"fecha": "2026-12-21",
"cat": "relajantes", "tendencia": 4, "juego": "van-santai", "tint": "#4a2f8f",
"imagen": "/img/van-santai.svg",
"seo_title": "Van Santai: juego cozy de una camper van bajo la lluvia",
"titulo": "Van Santai: tu refugio en camper van bajo la lluvia",
"corto": "Van Santai",
"desc": "Guía de Van Santai, el juego cozy en el navegador: cómo jugar, objetos que puedes tocar, clima, jugar con amigos, trucos y preguntas frecuentes.",
"plataforma": "Navegador en celular y PC",
"creador": "Van Santai",
"facts": [
    ("Juego", "Van Santai"),
    ("Tipo", "Juego cozy en 3D, sin ganar ni perder"),
    ("Plataforma", "Navegador en celular y PC"),
    ("Jugadores", "Solo o en sala privada con hasta 4 amigos"),
    ("Precio", "Entrar es gratis; algunas vistas del mapa son de pago"),
],
"antojo": "<b>¿Se te antojó un rato tranquilo bajo la lluvia?</b> Entra a Van Santai desde el navegador o descubre más juegos gratis en JaJaGaming.",
"botones": [
    ("▶ Jugar Van Santai", "https://vansantai.mtorique.com/"),
    ("▶ Más juegos en JaJaGaming", MAIN + "/es/"),
],
"donde": "¿Dónde jugar Van Santai?",
"jugar": [
    ("Van Santai – sitio oficial del juego", "https://vansantai.mtorique.com/"),
    ("Más juegos gratis en JaJaGaming", MAIN + "/es/"),
],
"cuerpo": """
<p>Afuera cae un aguacero, pero adentro la van está cálida, la cama ya está tendida y no tienes que ir a ningún lado. Así te recibe <strong>Van Santai</strong>, un juego cozy en 3D que se juega directo en el navegador en <a href="https://vansantai.mtorique.com/">vansantai.mtorique.com</a>. Su propuesta es sencilla: sentarte, tomar algo, mirar el paisaje y pasar el rato a tu propio ritmo. Ya sea que busques un momento tranquilo a solas o una reunión relajada con hasta cuatro amigos, esta camper van convierte la lluvia en un espacio acogedor.</p>
<h2 id="que-es">¿Qué es Van Santai?</h2>
<p>Este juego relajante en 3D te invita a descansar dentro de una camper van bajo el lema <em>“Sit, sip, watch and hang out”</em> (sentarte, beber algo, mirar y pasar el rato). Aquí no existen misiones, puntajes ni formas de ganar o perder. Todo consiste en explorar con calma y tocar los objetos a tu alrededor.</p>
<p>Los paisajes están ambientados en Malasia, desde el movimiento de Kuala Lumpur hasta un kampung (un pueblo tradicional malayo) o la carretera abierta. Puedes entrar por tu cuenta para despejarte o compartir tu van con otras personas.</p>
<h2 id="como-jugar">Cómo jugar Van Santai</h2>
<h3>Entrar a la van y moverte</h3>
<p>En la pantalla inicial verás <strong>Get in</strong> (entrar a la van) y <strong>Join a friend’s van</strong> (unirse a la van de un amigo); si tu navegador lo permite, también aparece <strong>Put it on your home screen</strong> (agregar a la pantalla de inicio). Ya dentro, toca <strong>Your look</strong> (tu apariencia) para personalizar tu personaje o prueba <strong>Surprise me</strong> (sorpréndeme) para elegir un estilo al azar.</p>
<p>Arrastra la pantalla para mirar a tu alrededor y muévete entre los tres asientos —<strong>Bed</strong> (cama), <strong>Table</strong> (mesa) y <strong>Front seat</strong> (asiento delantero)— con las flechas, que muestran el nombre del siguiente asiento. Todo lo que tiene tono latón (<em>brass</em>) o amarillo cempasúchil (<em>marigold</em>) se puede tocar, y el botón <strong>?</strong> (<em>Show what can be tapped</em>, mostrar qué se puede tocar) resalta cada objeto interactivo.</p>
<h3>Interactuar con los objetos</h3>
<p>El interior de esta camper van guarda decenas de gestos cotidianos. Puedes usar <strong>Pet the cat</strong> (acariciar al gato), encender la televisión principal, la del tablero o la TV junto a la cama, que se puede plegar o colgar, y pegar un enlace de YouTube para verlo en la TV. En la radio puedes encenderla, cambiar de estación, regular el volumen y escuchar <strong>Late night lo-fi</strong> (música lo-fi nocturna).</p>
<p>Si quieres variar la rutina, cocina con la estufa y el sartén, sirve el plato para comerlo, usa la tetera o abre la llave del agua. También encontrarás un ukelele, un kompang (un tambor de mano), una pelota de <a href="https://es.wikipedia.org/wiki/Sepak_takraw">takraw</a> (la pelota tejida del sepak takraw, un deporte muy popular en el sudeste asiático) para pasarla, dados para lanzar y burbujas para soplar.</p>
<p>Además, puedes ajustar la lámpara de mesa, la <strong>mood light</strong> (luz ambiental que cambia de color), el farol y las cortinas, una por una o todas juntas. Incluso puedes limpiar los vidrios, empañar las ventanas o el parabrisas para escribir, tocar el claxon, saludar con la mano y usar la cámara para cambiar el ángulo, hacer zoom, elegir el formato <strong>Post</strong> (publicación), <strong>Story</strong> (historia) o <strong>Square</strong> (cuadrado), añadir marco, guardar y compartir.</p>
<h3>Cambiar el clima, la hora y el lugar</h3>
<p>En la pantalla <strong>Where to?</strong> (¿a dónde?) del tablero eliges tres momentos del día: <strong>Morning</strong> (mañana), <strong>Afternoon</strong> (tarde) y <strong>Night</strong> (noche). También hay seis climas: <strong>Clear</strong> (despejado), <strong>Cloudy</strong> (nublado), <strong>Drizzle</strong> (llovizna), <strong>Rain</strong> (lluvia), <strong>Heavy</strong> (aguacero) y <strong>Storm</strong> (tormenta con truenos lejanos). Dentro del juego reciben además nombres en malayo, como <em>Hujan</em> (lluvia) o <em>Lebat</em> (aguacero), y hay un control para subir o bajar el sonido de lluvia y relajarte a tu gusto.</p>
<p>En esa misma pantalla eliges el destino: <strong>Kuala Lumpur</strong> (la capital de Malasia), <strong>Highway</strong> (carretera), <strong>Kampung</strong> (pueblo rural), <strong>Tea hills</strong> (las colinas de té de Cameron Highlands) y <strong>Tunnels</strong> (túneles). También puedes ajustar el tráfico, desde <strong>None</strong> (sin tráfico) hasta <strong>Standstill</strong> (embotellamiento), hacer una parada en el <strong>Café stop</strong> y alternar entre <strong>Drive or park</strong> (manejar o estacionarte). Algunas vistas del mapa son de pago: llevan un candado (🔒) y se abren con un <strong>unlock code</strong> (código de desbloqueo).</p>
<h3>Jugar con amigos</h3>
<p>En una sala privada, una persona crea el espacio y hasta cuatro amigos entran con un código de seis caracteres. Todos comparten la TV, la radio, las luces, el clima y los objetos, además de chat, micrófono, pantalla compartida y <strong>Present</strong> (presentar fotos o archivos PDF).</p>
<p>Por su parte, <strong>Open van</strong> (van pública) te conecta con personas desconocidas en el camino, así que conviene usar un apodo. Ahí solo se habilitan el chat y los saludos: no hay micrófono, enlaces, imágenes, pantalla compartida ni escritura en vidrios. El filtro de lenguaje ofensivo siempre está activo en Open van, y es opcional en salas privadas.</p>
<h2 id="caracteristicas">Características destacadas</h2>
<ul>
<li><strong>Clima y horarios flexibles:</strong> combina tres momentos del día con seis climas y regula el volumen de la lluvia a tu gusto.</li>
<li><strong>Objetos llenos de detalle:</strong> acaricia al gato, cocina, toca el ukelele o el kompang, pasa la pelota de takraw, sopla burbujas y escribe en los vidrios.</li>
<li><strong>TV y radio en tu van:</strong> pega un enlace de YouTube para verlo en la TV, o pon la estación Late night lo-fi de fondo.</li>
<li><strong>Modo cámara práctico:</strong> cambia ángulo y zoom, selecciona formato Post, Story o Square, añade un marco y guarda o comparte tus fotos.</li>
<li><strong>Dos formas de convivir:</strong> comparte todo en salas privadas con hasta cuatro amigos o entra a Open van con chat moderado.</li>
<li><strong>Gráficos adaptables:</strong> ajusta la calidad entre Auto (baja sola si el juego se traba), High (alta), Medium (media) o Low (baja).</li>
</ul>
<h2 id="consejos">Consejos y trucos</h2>
<ul>
<li><strong>Empieza con el botón ?:</strong> tócalo al entrar para ubicar rápido cada objeto interactivo y busca detalles en latón o cempasúchil.</li>
<li><strong>Arma tu rincón de concentración:</strong> combina Heavy con Night, enciende la radio en Late night lo-fi y ajusta el sonido de lluvia para relajarte mientras estudias o lees.</li>
<li><strong>Tenlo a la mano en tu celular:</strong> usa Put it on your home screen desde el inicio, si tu navegador lo permite, para abrir tu van con un toque.</li>
<li><strong>Escoge el encuadre adecuado:</strong> cambia la cámara a Story para fotos verticales, o a Square o Post, antes de añadir un marco y compartir.</li>
<li><strong>Abre sala privada con conocidos:</strong> si planeas usar micrófono, enlaces de YouTube, pantalla compartida o Present, evita Open van y crea una sala privada.</li>
<li><strong>Ajusta la calidad gráfica:</strong> deja Auto para que no se trabe, o baja a mano a Medium o Low si tu equipo necesita más fluidez.</li>
</ul>
<h2 id="por-que-jugar">¿Por qué jugar Van Santai?</h2>
<p>Abrir este juego cozy es una manera sencilla de bajar el ritmo cuando el día se siente pesado. Como no existen metas ni derrotas, puedes explorar a tu paso y quedarte cuanto quieras sin presión.</p>
<p>Al ser un juego en el navegador, entras en segundos sin instalar nada. Además, funciona igual de bien para despejarte a solas o para jugar con amigos a distancia dentro de un mismo espacio cálido. Todo eso lo convierte en un juego relajante muy fácil de disfrutar en cualquier pausa.</p>
<h2 id="preguntas-frecuentes">Preguntas frecuentes sobre Van Santai</h2>
<h3>¿Necesito descargar algo para jugar?</h3>
<p>No hace falta instalar nada, porque el juego corre directo en tu navegador web. Solo abres la página, tocas Get in (entrar a la van) y comienzas a explorar. Si entras desde tu celular y tu navegador lo permite, también puedes usar Put it on your home screen (agregar a la pantalla de inicio) para tener un acceso rápido.</p>
<h3>¿Van Santai es gratis?</h3>
<p>Puedes entrar y jugar sin pagar: los objetos, el clima, la radio y los modos para jugar con amigos están disponibles desde el inicio. Solo algunas vistas del mapa son de pago; se reconocen por el candado (🔒) y se abren con un unlock code (código de desbloqueo).</p>
<h3>¿Se puede jugar en el celular?</h3>
<p>Sí, puedes jugar desde el navegador de tu celular y, si tu navegador lo permite, guardar un acceso directo con Put it on your home screen (agregar a la pantalla de inicio). Si notas que se traba, deja la calidad gráfica en Auto (automática) o bájala a Medium (media) o Low (baja) para que corra fluido.</p>
<h3>¿Cuántos amigos pueden entrar?</h3>
<p>En una sala privada de Van Santai, una persona abre el cuarto y hasta cuatro amigos se unen (cinco personas en total) con un código de seis caracteres. Todos comparten la TV, la radio, las luces, el clima y cada objeto.</p>
<h3>¿Qué diferencia hay entre una sala privada y una Open van?</h3>
<p>La sala privada funciona con código e incluye chat, micrófono, pantalla compartida, enlaces y Present (presentar fotos o PDF). En cambio, Open van (van pública) te junta con desconocidos y solo permite chat y saludos, sin micrófono, enlaces, imágenes, pantalla compartida ni escritura en vidrios.</p>
<h3>¿Es seguro el chat dentro del juego?</h3>
<p>El chat incluye un filtro de lenguaje ofensivo que siempre está activo en Open van (van pública) y que puedes activar o desactivar en salas privadas. Además, en la van pública conviene usar un apodo, y ahí están desactivados el micrófono, los enlaces, las imágenes y la pantalla compartida.</p>
<h3>¿Se puede ver YouTube dentro del juego?</h3>
<p>Sí: pegas el enlace en el recuadro de YouTube, tocas Put it on (ponerlo) y el video aparece en la TV. En salas privadas todos comparten la misma TV; en Open van (van pública), los enlaces están desactivados.</p>
<h2 id="conclusion">Un refugio al alcance de un clic</h2>
<p>Van Santai demuestra que no hacen falta retos complicados para pasar un buen rato frente a la pantalla. Su mezcla de lluvia, luces cálidas, detalles de Malasia y convivencia sin prisas lo convierte en un pequeño refugio al alcance de un clic. Si te gustan las propuestas tranquilas, cozy y listas para abrir directo desde tu navegador, descubre <a href="https://jajagaming.com/es/">más juegos gratis en JaJaGaming</a> y encuentra tu próxima pausa favorita del día.</p>
""",
"fuentes": [
    ("Van Santai – sitio oficial del juego (revisado en el juego el 21 de diciembre de 2026)", "https://vansantai.mtorique.com/"),
    ("Sepak takraw – Wikipedia en español", "https://es.wikipedia.org/wiki/Sepak_takraw"),
],
},
{
"slug": "pinata-navidena-como-se-juega-posadas",
"fecha": "2026-12-16",
"cat": "navidad", "tendencia": 1, "juego": "jolly-snow-tumble", "tint": "#0f6a4f",
"seo_title": "Cómo se juega la piñata navideña en las posadas",
"titulo": "Cómo se juega la piñata navideña: reglas y origen",
"corto": "Piñata",
"desc": "Aprende cómo se juega la piñata en las posadas: turnos, reglas de seguridad para romperla sin accidentes, significado de los 7 picos y su origen.",
"plataforma": "En persona, en las posadas",
"creador": "Tradición mexicana (Acolman, siglo XVI)",
"facts": [
    ("Tradición", "Piñata navideña de las posadas"),
    ("Cuándo", "Posadas, del 16 al 24 de diciembre"),
    ("Jugadores", "En grupo, por turnos"),
    ("Origen en México", "Acolman, Estado de México (siglo XVI)"),
],
"antojo": "<b>¿Ya rompiste la piñata?</b> Sigue la fiesta en casa con juegos navideños gratis en JaJaGaming, al instante en el navegador.",
"botones": [
    ("▶ Santa War 3D", MAIN + "/es/juegos/santa-war/"),
    ("▶ Tropiezos en la Nieve", MAIN + "/es/juegos/jolly-snow-tumble/"),
],
"donde": "¿Dónde jugar juegos navideños en línea?",
"jugar": [
    ("Santa War 3D en JaJaGaming", MAIN + "/es/juegos/santa-war/"),
    ("Papá Noel: Tropiezos en la Nieve en JaJaGaming", MAIN + "/es/juegos/jolly-snow-tumble/"),
],
"cuerpo": """
<p>Saber <strong>cómo se juega la piñata</strong> ayuda a que el momento central de las posadas fluya con orden y sin golpes innecesarios. En México, romper la piñata es una actividad presencial y comunitaria que reúne a niños, jóvenes y adultos en patios, calles cerradas o jardines durante diciembre. En esta guía práctica de GuíaGamer reunimos el paso a paso para organizarla, las medidas básicas de seguridad, el simbolismo que la tradición atribuye a sus siete picos y el origen documentado de esta costumbre en las posadas mexicanas.</p>
<h2 id="que-es">¿Qué es la piñata navideña?</h2>
<p>La piñata navideña tradicional es una figura hueca —originalmente hecha sobre una olla de barro recubierta con papel de china de colores— que se cuelga de una cuerda para golpearla con un palo hasta quebrarla y liberar su relleno. Aunque existen diseños clásicos en forma de flores, barcos y todo tipo de figuras en las reuniones actuales, la silueta característica de las posadas es la <strong>estrella de siete picos</strong>.</p>
<p>En diciembre suele rellenarse con dulces, cacahuates y frutas de temporada propias del invierno en México: tejocotes, jícamas, limas, cañas de azúcar, mandarinas y naranjas. Cuando se rompe, quienes rodean el círculo se acercan a recoger lo que cae para compartirlo.</p>
<h2 id="paso-a-paso">Cómo se juega la piñata paso a paso</h2>
<p>Si te toca coordinar la dinámica en una reunión familiar o vecinal, tener claro cómo se juega la piñata permite que todos participen sin amontonarse:</p>
<ol>
<li><strong>Cuelga la piñata:</strong> pasa una cuerda resistente por un gancho, viga o rama firme y deja un extremo largo para subirla y bajarla desde una distancia segura.</li>
<li><strong>Organiza los turnos:</strong> arma una fila desde antes de empezar. Lo habitual es comenzar con los más chicos y seguir por edades para que nadie se quede sin pasar antes de que se quiebre.</li>
<li><strong>Coloca la venda y da las vueltas:</strong> cubre los ojos del participante con un pañuelo o paliacate y dale unas cuantas vueltas suaves para desorientarlo un poco. Con niños muy pequeños, muchas familias prefieren dejarlos sin venda.</li>
<li><strong>Entrega el palo e inicia el canto:</strong> pasa un palo de madera liso y manejable. Mientras intenta golpearla, el grupo entona el canto tradicional de “Dale, dale, dale”, que marca de forma natural la duración de cada turno.</li>
<li><strong>Mueve la cuerda según la edad:</strong> la persona a cargo de la cuerda jala y suelta para subir y bajar la piñata. Con niños pequeños conviene mantenerla baja y casi quieta; con jóvenes y adultos se mueve más para sumar reto.</li>
<li><strong>Recoge el relleno:</strong> al romperse la piñata, los invitados esperan a que el jugador baje el palo antes de acercarse por los dulces y las frutas.</li>
</ol>
<h2 id="seguridad">Reglas para romper la piñata sin accidentes</h2>
<p>Aplicar unas cuantas reglas para romper la piñata previene golpes con el palo y caídas, sobre todo cuando el espacio es reducido:</p>
<ul>
<li><strong>Respeta la distancia:</strong> marca un círculo amplio alrededor de quien tiene el turno. Todos —incluidos quienes graban con el celular— deben mantenerse fuera del alcance del palo.</li>
<li><strong>Despeja el espacio:</strong> cuelga la piñata lejos de ventanas, focos, cables, muebles, macetas o escalones con los que el jugador vendado pueda tropezar o chocar.</li>
<li><strong>Cuida a los niños pequeños:</strong> dales los primeros turnos, ajusta la altura sin tirones bruscos y vigila que no corran por un dulce suelto mientras otro participante sigue golpeando.</li>
<li><strong>Designa a un adulto a cargo:</strong> conviene que al menos un adulto coordine la fila, entregue y recoja el palo entre turnos y dé la señal antes de que el grupo se agache por el relleno. Si la piñata es de barro, revisa que no queden pedazos filosos entre la fruta y los dulces.</li>
</ul>
<h2 id="siete-picos">Piñata de 7 picos: significado según la tradición</h2>
<p>Aunque hoy las posadas son sobre todo una reunión de convivencia, la piñata navideña tradicional conserva una lectura simbólica muy extendida. Según la tradición, cada parte de la estrella y de la dinámica representa un valor o una enseñanza moral:</p>
<ul>
<li><strong>Los siete picos:</strong> se asocian con los siete pecados capitales.</li>
<li><strong>La olla de barro y el papel de china:</strong> el revestimiento colorido suele interpretarse como los placeres superfluos y llamativos.</li>
<li><strong>Los ojos vendados:</strong> aluden a que la fe es ciega frente a las tentaciones.</li>
<li><strong>El palo:</strong> simboliza la virtud con la que se combate y se destruye el mal.</li>
<li><strong>Los dulces y las frutas:</strong> lo que cae al quebrarla representa las bendiciones y las riquezas del reino de los cielos para quienes participan.</li>
</ul>
<h2 id="origen">¿De dónde viene la piñata en las posadas?</h2>
<p>De acuerdo con el Instituto Nacional de Antropología e Historia (INAH), la piñata tiene raíces en Asia y Europa, pero en México se popularizó hace más de cuatro siglos en <strong>Acolman, Estado de México</strong>, localidad reconocida como la cuna de las piñatas.</p>
<p>El origen de la piñata en las posadas se ubica en la segunda mitad del siglo XVI. Según el Servicio de Información Agroalimentaria y Pesquera (SIAP) de la Secretaría de Agricultura, en 1586 los frailes agustinos del ex convento de San Agustín Acolman —y se atribuye la gestión a Fray Diego de Soria, prior del convento— recibieron autorización del papa Sixto V para celebrar las misas de aguinaldo durante los nueve días previos a la Navidad. Esas ceremonias se hacían en los atrios con lecturas bíblicas, villancicos y representaciones al aire libre del nacimiento de Jesús, y al terminar se repartían frutas y dulces.</p>
<p>Con el tiempo, las misas de aguinaldo evolucionaron hacia las posadas, celebradas del 16 al 24 de diciembre para representar el peregrinaje de María y José antes del nacimiento de Jesús. Según especialistas citados por el SIAP, su arraigo en México se vinculó con la coincidencia de fechas con el Panquetzaliztli, festividad mexica del solsticio de invierno dedicada al nacimiento de Huitzilopochtli, que se festejaba en las casas. Progresivamente, las posadas pasaron de los atrios a los hogares particulares e integraron la piñata en la celebración.</p>
<h2 id="juegos-en-linea">Después de la posada: juegos navideños en línea</h2>
<p>Si después de la posada todavía tienes ganas de pasar un rato relajado en casa, también hay opciones de juegos online con temática navideña para abrir en el navegador. <a href="https://jajagaming.com/es/juegos/santa-war/">Santa War 3D</a> es un juego de acción arcade en 3D en el que guías a Santa por puentes. <a href="https://jajagaming.com/es/juegos/jolly-snow-tumble/">Papá Noel: Tropiezos en la Nieve</a> es un título de plataformas 2D donde repartes regalos y rescatas a los 9 renos, y puedes revisar sus controles y consejos en nuestra guía con <a href="/articulo/juegos-navidenos-gratis-santa/">más juegos navideños gratis</a>.</p>
""",
"fuentes": [
    ("INAH – Acolman: cuatro siglos de posadas y tradicionales piñatas", "https://www.inah.gob.mx/foto-del-dia/acolman-cuatro-siglos-de-posadas-y-tradicionales-pinatas"),
    ("Secretaría de Agricultura y Desarrollo Rural (Gobierno de México) – Las piñatas, colorida tradición", "https://www.gob.mx/agricultura/articulos/las-pinatas-colorida-tradicion-230040?idiom=es"),
    ("SIAP (Gobierno de México) – La piñata, símbolo de la cultura mexicana", "https://www.gob.mx/agricultura%7Cdgsiap/es/articulos/la-pinata-simbolo-de-la-cultura-mexicana"),
    ("SIAP (Gobierno de México) – Origen y tradición de las posadas en México", "https://www.gob.mx/agricultura%7Cdgsiap/articulos/dale-dale-dale-no-pierdas-el-tino"),
],
},
{
"slug": "juegos-navidenos-gratis-santa",
"fecha": "2026-12-16",
"cat": "navidad", "tendencia": 2, "juego": "santa-war", "tint": "#b3261e",
"seo_title": "Juegos navideños gratis para jugar en el navegador",
"titulo": "Juegos navideños gratis: 2 juegos de Santa para jugar en línea",
"corto": "Juegos navideños",
"desc": "Prueba 2 juegos navideños gratis en el navegador: acción 3D en Santa War 3D y acertijos 2D en Papá Noel: Tropiezos en la Nieve. Guía y controles.",
"plataforma": "Navegador en celular, tableta y PC",
"creador": "JaJaGaming",
"facts": [
    ("Juegos", "Santa War 3D y Papá Noel: Tropiezos en la Nieve"),
    ("Plataforma", "Navegador en celular, tableta y PC"),
    ("Desarrollador", "JaJaGaming"),
    ("Edad", "13+"),
],
"antojo": "<b>¿Se te antojó jugar con Santa?</b> Los dos juegos son gratis en JaJaGaming, al instante en el navegador y sin descargas.",
"botones": [
    ("▶ Santa War 3D", MAIN + "/es/juegos/santa-war/"),
    ("▶ Tropiezos en la Nieve", MAIN + "/es/juegos/jolly-snow-tumble/"),
],
"jugar": [
    ("Santa War 3D en JaJaGaming", MAIN + "/es/juegos/santa-war/"),
    ("Papá Noel: Tropiezos en la Nieve en JaJaGaming", MAIN + "/es/juegos/jolly-snow-tumble/"),
],
"cuerpo": """
<p>Si buscas <strong>juegos navideños gratis</strong> para abrir directo en el navegador, aquí tienes dos títulos con Santa como protagonista que no requieren descarga. Ambos son gratis, para un jugador y están clasificados 13+, aunque proponen estilos muy distintos: uno se enfoca en la acción arcade en 3D y el otro combina plataformas 2D estilo pixel con acertijos de física. En esta guía de GuíaGamer revisamos qué ofrece cada uno, sus controles en celular y PC, y qué conviene tomar en cuenta antes de probar estos juegos de Navidad para jugar en línea.</p>
<h2 id="cuales">¿Qué juegos navideños gratis puedes jugar en el navegador?</h2>
<p>Cuando buscas juegos de Santa Claus gratis sin descargar, ayuda ubicar de entrada el ritmo de cada título para elegir lo que prefieras:</p>
<ul>
<li><strong>Santa War 3D:</strong> acción arcade en 3D dentro del navegador, para un jugador y clasificado 13+. Guías a Santa por puentes largos, haces crecer un escuadrón que dispara solo y enfrentas a un jefe al final del tramo.</li>
<li><strong>Papá Noel: Tropiezos en la Nieve (Jolly Snow Tumble):</strong> plataformas 2D estilo pixel con acertijos de física, gratis, para un jugador y clasificado 13+. Funciona en celular, tableta o PC, está disponible en español o inglés y consiste en repartir regalos y rescatar a los 9 renos.</li>
</ul>
<h2 id="santa-war-3d">Santa War 3D: guía a Santa por puentes en 3D</h2>
<p>En Santa War 3D llevas a Santa a lo largo de un puente extenso mientras tu escuadrón dispara solo, así que no necesitas apuntar. Tu tarea principal es moverte con precisión y elegir las puertas adecuadas:</p>
<ul>
<li><strong>Puertas azules:</strong> suman Santas a tu escuadrón.</li>
<li><strong>Puertas rojas:</strong> restan Santas.</li>
<li><strong>Puerta x2:</strong> duplica el número actual de Santas.</li>
</ul>
<p>No pierdas de vista el contador: si el número llega a cero, pierdes la partida. El objetivo es llegar al final del puente, vencer al jefe y desbloquear el siguiente mapa. Hay <strong>6 mapas</strong> disponibles: Ártico, Ciudad, Volcán, Neón, Pantano y Vacío. Después del nivel 6, los mapas se repiten con un recorrido más largo.</p>
<p>Con el oro que juntas puedes subir cuatro mejoras: <strong>Cadencia, Daño, Oro/Baja y Clones</strong>. Si pierdes una partida, conservas el oro para seguir mejorando tu escuadrón en el siguiente intento.</p>
<p>Algunos consejos útiles antes de avanzar:</p>
<ul>
<li>Con un solo Santa, evita las puertas rojas para no quedarte en cero.</li>
<li>Dispara a las puertas al acercarte para que suban.</li>
<li>En el mapa Ciudad, aprovecha los barriles explosivos: derrotan monstruos y te dan oro.</li>
<li>Guarda el salto para esquivar los ataques del jefe.</li>
</ul>
<p>Puedes entrar al juego aquí: <a href="https://jajagaming.com/es/juegos/santa-war/">Jugar Santa War 3D</a>.</p>
<h2 id="tropiezos-en-la-nieve">Papá Noel: Tropiezos en la Nieve, rescata a los 9 renos</h2>
<p>Si te llama más la atención un juego de los renos de Santa con acertijos y plataformas, Papá Noel: Tropiezos en la Nieve (Jolly Snow Tumble) apuesta por plataformas 2D estilo pixel con acertijos de física. Es gratis, para un jugador, clasificado 13+ y se puede jugar en español o inglés desde celular, tableta o PC.</p>
<p>Aquí acompañas a Papá Noel a través de <strong>9 niveles nevados</strong> para repartir regalos y rescatar a sus 9 renos, de Dasher a Rudolph, con la meta de volver a casa. En cada nivel sigues tres pasos concretos:</p>
<ol>
<li>Acércate a los 5 niños para darles su regalo.</li>
<li>Resuelve acertijos con cajas y palancas para liberar al reno del nivel.</li>
<li>Sube al trineo para completar la fase.</li>
</ol>
<p>Si quieres repasar quién es quién antes de empezar el rescate, consulta <a href="https://jajagaming.com/es/blog/como-se-llaman-los-renos-de-santa/">los nombres de los 9 renos de Santa</a>.</p>
<p>Para comenzar tu partida en el navegador, entra a <a href="https://jajagaming.com/es/juegos/jolly-snow-tumble/">Jugar Papá Noel: Tropiezos en la Nieve</a>.</p>
<h2 id="controles">Cómo se juegan en celular y en PC</h2>
<p>Si buscas juegos navideños para jugar en el celular o prefieres usar teclado y mouse en PC, aquí tienes los controles de cada título:</p>
<h3>Controles de Santa War 3D</h3>
<ul>
<li><strong>En celular:</strong> toca la pantalla para empezar; desliza a izquierda o derecha, o mantén ◀ y ▶ para moverte.</li>
<li><strong>En PC:</strong> presiona Espacio o Enter para empezar; muévete con A/D, las flechas o el mouse; pausa con Esc o P.</li>
<li><strong>Contra el jefe:</strong> salta con Espacio, W, ↑ o el botón SALTAR.</li>
</ul>
<h3>Controles de Papá Noel: Tropiezos en la Nieve</h3>
<ul>
<li><strong>En celular:</strong> botones en pantalla.</li>
<li><strong>En PC:</strong> A/D o ←/→ para moverte; W, ↑ o Espacio para saltar y trepar; S o ↓ para bajar; R para reiniciar el nivel; Esc o P para pausar.</li>
</ul>
<h2 id="cual-elegir">¿Cuál elegir según tu estilo de juego?</h2>
<p>Elige <strong>Santa War 3D</strong> si prefieres acción arcade en 3D donde tu escuadrón dispara solo, con mejoras con oro que conservas aunque pierdas y peleas contra jefes en 6 mapas que después del nivel 6 se repiten con un recorrido más largo.</p>
<p>Ve por <strong>Papá Noel: Tropiezos en la Nieve</strong> si buscas un juego de los renos de Santa basado en plataformas 2D estilo pixel, acertijos de física con cajas y palancas y 9 niveles nevados donde repartes regalos a 5 niños por fase. Como ambos son juegos navideños gratis de navegador, puedes probar los dos y decidir cuál encaja mejor contigo.</p>
""",
"fuentes": [
    ("Santa War 3D – página del juego en JaJaGaming", MAIN + "/es/juegos/santa-war/"),
    ("Papá Noel: Tropiezos en la Nieve (Jolly Snow Tumble) – página del juego en JaJaGaming", MAIN + "/es/juegos/jolly-snow-tumble/"),
],
},
{
"slug": "buscaminas-reglas-historia-trucos",
"cat": "rompecabezas", "tendencia": 5, "juego": "minesweeper", "tint": "#2e7d32",
"titulo": "Buscaminas: cómo leer los números y por qué llegó a todas las PC con Windows",
"corto": "Buscaminas",
"desc": "Aprende a jugar buscaminas: qué significan los números, cómo marcar minas y de dónde salió el juego que traían las computadoras con Windows.",
"plataforma": "Navegador en celular y PC",
"creador": "Versión de Windows: Curt Johnson y Robert Donner (1990)",
"jugar": [("Buscaminas en JaJaGaming", MAIN + "/es/juegos/minesweeper/")],
"cuerpo": """
<p>Un tablero de casillas tapadas, unos números de colores y una sola regla de oro: no destapes una mina. El buscaminas parece un juego de suerte, pero casi siempre es pura lógica.</p>
<h2 id="como-se-juega">Cómo se juega</h2>
<ol>
<li><strong>Destapa una casilla.</strong> Si no hay mina, aparece un número o un espacio vacío.</li>
<li><strong>Lee el número.</strong> Indica cuántas minas tocan esa casilla, contando también las diagonales: de 0 a 8.</li>
<li><strong>Marca las minas.</strong> Cuando sepas dónde hay una, ponle una bandera para no tocarla.</li>
<li><strong>Gana</strong> destapando todas las casillas que no tienen mina.</li>
</ol>
<p>Una casilla con 0 no tiene minas alrededor, así que el juego destapa sola a sus vecinas. Por eso a veces se abre un buen pedazo del tablero de un solo toque.</p>
<h2 id="historia">De dónde salió</h2>
<p>El buscaminas que todos recuerdan lo hicieron dos empleados de Microsoft. Curt Johnson programó una primera versión para el sistema OS/2 de IBM, y Robert Donner la pasó a Windows. Salió por primera vez en el <em>Microsoft Entertainment Pack</em> de 1990, un paquete de juegos para Windows 3.0.</p>
<p>En 1992 Microsoft lo incluyó de serie en Windows 3.1, en lugar del Reversi. Desde entonces venía instalado en casi cualquier computadora con Windows, hasta Windows 7.</p>
<table>
<thead><tr><th>Año</th><th>Qué pasó</th></tr></thead>
<tbody>
<tr><td>1990</td><td>Sale en el Microsoft Entertainment Pack</td></tr>
<tr><td>1992</td><td>Llega de serie con Windows 3.1</td></tr>
<tr><td>2012</td><td>Deja de venir incluido; se descarga aparte desde Windows 8</td></tr>
</tbody></table>
<h2 id="trucos">Trucos para no explotar</h2>
<ul>
<li><strong>Empieza por las orillas de los huecos abiertos.</strong> Ahí los números te dan más información.</li>
<li><strong>Busca el patrón 1-2-1.</strong> En una fila recta, las minas suelen estar frente a los dos 1.</li>
<li><strong>Si un número ya tiene todas sus minas marcadas,</strong> el resto de sus vecinas son seguras.</li>
<li><strong>Adivina solo al final.</strong> Si de verdad no hay jugada segura, elige la casilla con menos riesgo.</li>
</ul>
<h2 id="gratis">Juégalo gratis</h2>
<p>En JaJaGaming el buscaminas tiene tres tamaños: Fácil (8 × 10, 12 minas), Medio (10 × 14, 24 minas) y Difícil (12 × 18, 42 minas). El primer toque siempre es seguro y abre una zona libre. Además hay un modo <strong>Sin adivinar</strong>, en el que cada tablero se revisa antes para que siempre haya una jugada segura que deducir.</p>
<h2 id="conclusion">En resumen</h2>
<p>El buscaminas premia la paciencia: casi todo se puede deducir si lees bien los números. Es un juego de hace más de 35 años que sigue funcionando perfecto en el celular.</p>
""",
"fuentes": [
    ("Microsoft Minesweeper – Wikipedia", "https://en.wikipedia.org/wiki/Microsoft_Minesweeper"),
    ("Robert Donner – Minesweeper History", "https://minesweepergame.com/history/robert-donner.php"),
    ("Minesweeper Plus – JaJaGaming", MAIN + "/es/juegos/minesweeper/"),
],
},
{
"slug": "domino-reglas-mexico-historia",
"cat": "juegos-de-mesa", "tendencia": 6, "juego": "dominoes", "tint": "#2e6b5e",
"titulo": "Dominó: reglas para jugar como en México, de las mulas al tranque",
"corto": "Dominó",
"desc": "Las reglas del dominó doble seis como se juega en México: cuántas fichas reparten, qué son las mulas, cuándo hay tranque y de dónde viene el juego.",
"plataforma": "Navegador en celular y PC",
"creador": "Juego tradicional (Europa, siglo XVIII)",
"jugar": [("Dominó en JaJaGaming", MAIN + "/es/juegos/dominoes/")],
"cuerpo": """
<p>Las fichas sobre la mesa, el golpe seco al poner la última y el grito de “¡Dominó!”. En México es el juego de las reuniones familiares por excelencia.</p>
<h2 id="fichas">Las fichas</h2>
<p>El dominó más común es el <strong>doble seis</strong>: 28 fichas con todas las combinaciones del 0 (blanco) al 6. Siete de ellas son dobles, como el 6|6. En México a las dobles les decimos <strong>mulas</strong>, y se colocan atravesadas en la fila.</p>
<h2 id="como-se-juega">Cómo se juega</h2>
<ol>
<li>Cada jugador toma 7 fichas. Si son dos, las que sobran forman el <strong>pozo</strong>.</li>
<li>Por turnos, pones una ficha en un extremo de la fila. Solo entra si uno de sus números coincide con ese extremo.</li>
<li>Si no tienes jugada, robas del pozo. Si ya no hay pozo, dices <strong>paso</strong>.</li>
<li>Gana la ronda quien se queda sin fichas y grita “¡Dominó!”. Suma los puntos que les quedan a los rivales.</li>
</ol>
<h3>¿Y si nadie puede jugar?</h3>
<p>Eso es un <strong>tranque</strong>: la fila queda cerrada y nadie tiene ficha que entre. Entonces se cuentan los puntos que tiene cada quien en la mano.</p>
<h2 id="parejas">Mano a mano o en parejas</h2>
<table>
<thead><tr><th>Modo</th><th>Jugadores</th><th>Pozo</th></tr></thead>
<tbody>
<tr><td>Mano a mano</td><td>2, con 7 fichas cada uno</td><td>Sí, 14 fichas</td></tr>
<tr><td>Parejas</td><td>4, compañeros sentados de frente</td><td>No, se reparten las 28</td></tr>
</tbody></table>
<h2 id="historia">Un poco de historia</h2>
<p>En China había juegos con fichas parecidas desde hace más de mil años. El dominó de 28 fichas que conocemos aparece en Europa a mediados del siglo XVIII, primero en Italia y luego en Francia, y de ahí se extendió por el resto de Europa y América.</p>
<h2 id="trucos">Trucos</h2>
<ul>
<li><strong>Suelta pronto las mulas altas.</strong> Valen muchos puntos si te quedas con ellas.</li>
<li><strong>Cuenta las fichas que ya salieron.</strong> Si ya se jugaron seis cincos, el último lo tiene alguien… o está en el pozo.</li>
<li><strong>En parejas, juega para tu compañero:</strong> deja abiertos los números que él ha usado.</li>
</ul>
<h2 id="gratis">Juégalo gratis</h2>
<p>En JaJaGaming juegas dominó doble seis con reglas comunes en México, mano a mano contra la computadora o en parejas con un compañero CPU. La partida termina cuando un lado llega a 100 o 200 puntos.</p>
<h2 id="conclusion">En resumen</h2>
<p>El dominó se aprende en cinco minutos, pero contar fichas y leer al rival lleva años. Por eso nunca pasa de moda.</p>
""",
"fuentes": [
    ("Dominó – Wikipedia en español", "https://es.wikipedia.org/wiki/Domin%C3%B3"),
    ("Dominoes – Wikipedia", "https://en.wikipedia.org/wiki/Dominoes"),
    ("Dominoes Plus – JaJaGaming", MAIN + "/es/juegos/dominoes/"),
],
},
{
"slug": "solitario-klondike-reglas-trucos",
"cat": "cartas", "tendencia": 7, "juego": "solitaire", "tint": "#2f5d9e",
"titulo": "Solitario clásico: reglas del Klondike y el truco del becario de Microsoft",
"corto": "Solitario",
"desc": "Reglas del solitario Klondike, la diferencia entre robar 1 y robar 3 cartas, trucos para ganar más y la historia del solitario que venía en Windows.",
"plataforma": "Navegador en celular y PC",
"creador": "Versión de Windows: Wes Cherry (1990)",
"jugar": [("Solitario en JaJaGaming", MAIN + "/es/juegos/solitaire/")],
"cuerpo": """
<p>Si alguna vez usaste una computadora en los noventa, seguro jugaste solitario. Es el juego de cartas para una persona más conocido del mundo, y su nombre técnico es <em>Klondike</em>.</p>
<h2 id="reglas">Las reglas</h2>
<ol>
<li>Se reparten 7 columnas: la primera con 1 carta y la última con 7. Solo la carta de arriba va boca arriba.</li>
<li>En las columnas se baja de mayor a menor alternando colores: un 6 rojo sobre un 7 negro.</li>
<li>Una columna vacía solo acepta una K.</li>
<li>Las cartas que sobran forman el mazo. La meta es subir las 52 cartas a 4 pilas, una por palo, de la A a la K.</li>
</ol>
<h2 id="robar">¿Robar 1 o robar 3?</h2>
<table>
<thead><tr><th>Modo</th><th>Qué pasa</th><th>Dificultad</th></tr></thead>
<tbody>
<tr><td>Robar 1</td><td>Sacas una carta del mazo cada vez</td><td>Más fácil</td></tr>
<tr><td>Robar 3</td><td>Sacas tres y solo puedes usar la de encima</td><td>Clásico, más difícil</td></tr>
</tbody></table>
<h2 id="historia">La historia del solitario de Windows</h2>
<p>En el verano de 1988, Wes Cherry era becario en Microsoft y programó un solitario por su cuenta. A un responsable de Windows le gustó y decidió incluirlo en <strong>Windows 3.0</strong>, que salió el 22 de mayo de 1990. Las cartas las diseñó Susan Kare, la misma diseñadora de muchos iconos del Macintosh.</p>
<p>El juego tenía un objetivo práctico: mucha gente nunca había usado un ratón, y moviendo cartas aprendía a arrastrar y soltar sin darse cuenta. En 2019 entró al Salón de la Fama de los videojuegos del museo The Strong, en Estados Unidos.</p>
<h2 id="trucos">Trucos para ganar más</h2>
<ul>
<li><strong>Destapa primero las columnas largas.</strong> Ahí se esconden más cartas boca abajo.</li>
<li><strong>No vacíes una columna si no tienes una K para ponerle.</strong></li>
<li><strong>No subas cartas a las pilas demasiado pronto.</strong> A veces las necesitas para acomodar otras.</li>
</ul>
<h2 id="gratis">Juégalo gratis</h2>
<p>En JaJaGaming eliges Robar 1 o Robar 3. Tocas una carta y va sola al mejor lugar, puedes deshacer jugadas y, cuando todas las cartas están boca arriba, el juego termina de subirlas por ti.</p>
<h2 id="conclusion">En resumen</h2>
<p>Más de 35 años después de Windows 3.0, el solitario sigue siendo la mejor opción para una partida rápida entre una cosa y otra.</p>
""",
"fuentes": [
    ("Microsoft Solitaire – Wikipedia", "https://en.wikipedia.org/wiki/Microsoft_Solitaire"),
    ("How an intern developed Microsoft Solitaire – Mental Floss", "https://www.mentalfloss.com/article/76427/how-intern-developed-microsoft-solitaire"),
    ("Microsoft Solitaire – The Strong National Museum of Play", "https://www.museumofplay.org/?p=2284"),
    ("Solitaire Plus – JaJaGaming", MAIN + "/es/juegos/solitaire/"),
],
},
{
"slug": "parchis-reglas-origen-pachisi",
"cat": "juegos-de-mesa", "tendencia": 8, "juego": "parchis", "tint": "#3d6fb0",
"titulo": "Parchís: reglas para comer, hacer barrera y llegar a la meta",
"corto": "Parchís",
"desc": "Cómo se juega al parchís: cuándo sale una ficha, cómo se come, qué es una barrera, qué pasa con tres seises seguidos y su origen en el pachisi de la India.",
"plataforma": "Navegador en celular y PC",
"creador": "Adaptación española del pachisi (India)",
"jugar": [("Parchís en JaJaGaming", MAIN + "/es/juegos/parchis/")],
"cuerpo": """
<p>Cuatro colores, un dado y muchas ganas de comerte las fichas de los demás. El parchís es un juego de carreras donde la suerte importa, pero la estrategia también.</p>
<h2 id="reglas">Reglas básicas</h2>
<ol>
<li>Cada jugador tiene 4 fichas en su casa.</li>
<li>Una ficha sale de casa solo con un <strong>5</strong>. Si puedes sacarla, debes hacerlo.</li>
<li>Las fichas recorren 68 casillas, entran en su pasillo de color y llegan a la meta con el número exacto.</li>
<li>Gana quien mete primero todas sus fichas en la meta.</li>
</ol>
<h2 id="comer">Comer, barreras y seguros</h2>
<ul>
<li><strong>Comer:</strong> si terminas en una casilla normal donde hay una ficha rival sola, esa ficha vuelve a su casa y tú cuentas 20 casillas.</li>
<li><strong>Seguros:</strong> en las casillas marcadas como seguro no se come.</li>
<li><strong>Barrera:</strong> dos fichas del mismo color juntas bloquean el paso. Nadie pasa, ni siquiera tú.</li>
<li><strong>Meta:</strong> meter una ficha en la meta da 10 casillas de premio.</li>
</ul>
<h2 id="seis">El 6 y los tres seises</h2>
<p>Sacar un 6 te da otra tirada. Si ya no tienes fichas en casa, el 6 cuenta como 7. Pero cuidado: si sacas <strong>tres seises seguidos</strong>, la última ficha que moviste regresa a casa.</p>
<h2 id="historia">De la India a España</h2>
<p>El parchís es una adaptación española del <strong>pachisi</strong>, un juego de mesa nacido en la India. El pachisi también dio origen al parqués de Colombia, al parcheesi de Estados Unidos y al ludo de Inglaterra. El parchís se hizo muy popular en España y en el norte de Marruecos.</p>
<table>
<thead><tr><th>Juego</th><th>Dónde</th><th>Detalle</th></tr></thead>
<tbody>
<tr><td>Pachisi</td><td>India</td><td>El original</td></tr>
<tr><td>Parchís</td><td>España</td><td>68 casillas en el recorrido</td></tr>
<tr><td>Parqués</td><td>Colombia</td><td>96 casillas, 8 seguros</td></tr>
</tbody></table>
<h2 id="trucos">Trucos</h2>
<ul>
<li><strong>Usa los seguros</strong> para esperar el momento de avanzar.</li>
<li><strong>Arma barreras</strong> justo delante de la salida de un rival.</li>
<li><strong>No dejes una ficha sola</strong> a pocas casillas de una ficha rival.</li>
</ul>
<h2 id="gratis">Juégalo gratis</h2>
<p>En JaJaGaming juegas parchís con reglas de España contra 3 máquinas. Hay partida corta con 2 fichas por color y puedes elegir si el 6 vale 7.</p>
<h2 id="conclusion">En resumen</h2>
<p>El parchís mezcla suerte y malicia en partes iguales. Una barrera bien puesta puede cambiar toda la partida.</p>
""",
"fuentes": [
    ("Parchís – Wikipedia", "https://en.wikipedia.org/wiki/Parch%C3%ADs"),
    ("Pachisi – Wikipedia", "https://en.wikipedia.org/wiki/Pachisi"),
    ("Parqués – Wikipedia", "https://en.wikipedia.org/wiki/Parqu%C3%A9s"),
    ("Parchís Plus – JaJaGaming", MAIN + "/es/juegos/parchis/"),
],
},
{
"slug": "gato-tres-en-linea-estrategia",
"cat": "juegos-de-mesa", "tendencia": 9, "juego": "tic-tac-toe", "tint": "#1e5bd8",
"titulo": "El gato (tres en línea): cómo no perder nunca y su versión gigante",
"corto": "Gato",
"desc": "Estrategia para el juego del gato o tres en línea: por qué termina en empate si nadie se equivoca, cómo ganar y cómo es el gato gigante de 9 tableros.",
"plataforma": "Navegador en celular y PC",
"creador": "Juego tradicional; primera versión de computadora: OXO (1952)",
"jugar": [("Gato en JaJaGaming", MAIN + "/es/juegos/tic-tac-toe/")],
"cuerpo": """
<p>Un cuaderno, una pluma y un compañero aburrido: así empiezan miles de partidas de gato. En México le decimos <strong>gato</strong>; en otros países, tres en línea, tres en raya o tic-tac-toe.</p>
<h2 id="reglas">Reglas</h2>
<ol>
<li>Se juega en un tablero de 3 × 3.</li>
<li>Un jugador marca X y el otro O, por turnos.</li>
<li>Gana quien pone tres marcas en línea: en una fila, una columna o una diagonal.</li>
<li>Si se llena el tablero sin línea, es empate.</li>
</ol>
<h2 id="estrategia">Cómo no perder nunca</h2>
<p>Si los dos jugadores juegan perfecto, el gato siempre termina en <strong>empate</strong>. La clave es no cometer errores:</p>
<ul>
<li><strong>Si empiezas, toma una esquina o el centro.</strong> Son las casillas que participan en más líneas.</li>
<li><strong>Bloquea siempre</strong> cuando tu rival tenga dos en línea.</li>
<li><strong>Busca la doble amenaza:</strong> una jugada que deje dos líneas por completar a la vez. Tu rival solo podrá tapar una.</li>
</ul>
<h2 id="historia">Uno de los primeros videojuegos</h2>
<p>En 1952, Alexander S. Douglas programó <strong>OXO</strong>, un gato para la computadora EDSAC de la Universidad de Cambridge, como parte de su tesis de doctorado sobre la interacción entre personas y computadoras. Se jugaba contra la máquina, y hoy se considera uno de los primeros videojuegos de la historia.</p>
<h2 id="gigante">El gato gigante</h2>
<p>Hay una versión mucho más difícil: nueve tableros de gato dentro de un tablero grande. La casilla que eliges en un tablero pequeño manda a tu rival al tablero que está en esa misma posición. Ganas un tablero pequeño con tres en línea, y la partida con tres tableros ganados en línea.</p>
<table>
<thead><tr><th></th><th>Gato clásico</th><th>Gato gigante</th></tr></thead>
<tbody>
<tr><td>Tableros</td><td>1 de 3 × 3</td><td>9 de 3 × 3</td></tr>
<tr><td>Con juego perfecto</td><td>Siempre empate</td><td>Mucho más abierto</td></tr>
<tr><td>Duración</td><td>Menos de un minuto</td><td>Varios minutos</td></tr>
</tbody></table>
<h2 id="gratis">Juégalo gratis</h2>
<p>En JaJaGaming juegas gato clásico o gigante contra la computadora en tres niveles: Fácil, Normal y Difícil. En Difícil, lo mejor que puedes lograr en el clásico es un empate.</p>
<h2 id="conclusion">En resumen</h2>
<p>El gato clásico enseña a pensar una jugada adelante; el gigante te obliga a pensar dos. Los dos caben en un descanso de cinco minutos.</p>
""",
"fuentes": [
    ("OXO (video game) – Wikipedia", "https://en.wikipedia.org/wiki/OXO_(video_game)"),
    ("Tic-tac-toe – Wikipedia", "https://en.wikipedia.org/wiki/Tic-tac-toe"),
    ("First strategy game – Guinness World Records", "https://www.guinnessworldrecords.com/world-records/first-strategy-game"),
    ("Tic-Tac-Toe Max – JaJaGaming", MAIN + "/es/juegos/tic-tac-toe/"),
],
},
{
"slug": "sudoku-reglas-trucos-historia",
"cat": "rompecabezas", "tendencia": 10, "juego": "sudoku", "tint": "#0e6e6a",
"titulo": "Sudoku: reglas, trucos para resolverlo y su viaje de Estados Unidos a Japón",
"corto": "Sudoku",
"desc": "Las reglas del sudoku, trucos para no atorarte y la historia de cómo un arquitecto de Indiana y un juez de Hong Kong lo hicieron famoso en todo el mundo.",
"plataforma": "Navegador en celular y PC",
"creador": "Howard Garns (1979, como Number Place)",
"jugar": [("Sudoku en JaJaGaming", MAIN + "/es/juegos/sudoku/")],
"cuerpo": """
<p>Una cuadrícula de 9 × 9 y los números del 1 al 9. No hace falta saber matemáticas: el sudoku es un juego de lógica, no de cuentas.</p>
<h2 id="reglas">Reglas</h2>
<p>El tablero tiene 81 casillas divididas en nueve cuadros de 3 × 3. Hay que llenarlo para que cada número del 1 al 9 aparezca una sola vez en:</p>
<ul>
<li>cada fila,</li>
<li>cada columna,</li>
<li>cada cuadro de 3 × 3.</li>
</ul>
<p>Algunas casillas ya traen números fijos. Entre menos números traiga, más difícil es el sudoku.</p>
<h2 id="trucos">Trucos para no atorarte</h2>
<ul>
<li><strong>Busca el único lugar posible.</strong> Revisa en qué casilla de un cuadro puede ir un número. Si solo cabe en una, ya lo tienes.</li>
<li><strong>Usa notas.</strong> Apunta en pequeño los números posibles de cada casilla y ve tachando.</li>
<li><strong>No adivines.</strong> Un buen sudoku tiene una sola solución y siempre se puede deducir.</li>
</ul>
<h2 id="historia">Un viaje de ida y vuelta</h2>
<p>El sudoku moderno lo inventó <strong>Howard Garns</strong>, un arquitecto jubilado de Indiana, en Estados Unidos. Se publicó en mayo de 1979 en la revista <em>Dell Pencil Puzzles and Word Games</em> con el nombre de <em>Number Place</em>, y sin su firma.</p>
<p>En 1984 lo publicó en Japón la editorial de pasatiempos <strong>Nikoli</strong>, cuyo presidente, Maki Kaji, le puso el nombre de sudoku. Años después, <strong>Wayne Gould</strong>, un juez de Nueva Zelanda que trabajaba en Hong Kong, lo descubrió en una librería de Tokio en 1997. Pasó seis años programando un generador de sudokus, y en noviembre de 2004 el diario británico <em>The Times</em> empezó a publicarlos. Desde ahí, se volvió un fenómeno mundial.</p>
<table>
<thead><tr><th>Año</th><th>Qué pasó</th></tr></thead>
<tbody>
<tr><td>1979</td><td>Number Place, de Howard Garns, en una revista Dell</td></tr>
<tr><td>1984</td><td>Nikoli lo publica en Japón como sudoku</td></tr>
<tr><td>1997</td><td>Wayne Gould lo descubre en Tokio</td></tr>
<tr><td>2004</td><td>The Times publica los sudokus de Gould</td></tr>
</tbody></table>
<h2 id="gratis">Juégalo gratis</h2>
<p>En JaJaGaming hay sudoku libre en tres niveles y un <strong>sudoku del día</strong>, igual para todos, para competir con tus amigos. Puedes apuntar notas, y si un número se repite en su fila, columna o cuadro, se pinta de rojo.</p>
<h2 id="conclusion">En resumen</h2>
<p>El sudoku es lógica pura en un cuadrito de papel. Ideal para entrenar la cabeza todos los días sin aburrirte.</p>
""",
"fuentes": [
    ("Sudoku – Wikipedia", "https://en.wikipedia.org/wiki/Sudoku"),
    ("Howard Garns – Wikipedia", "https://en.wikipedia.org/wiki/Howard_Garns"),
    ("Wayne Gould – TIME", "https://content.time.com/time/specials/packages/article/0,28804,1975813_1975838_1976198,00.html"),
    ("Sudoku Plus – JaJaGaming", MAIN + "/es/juegos/sudoku/"),
],
},
]
