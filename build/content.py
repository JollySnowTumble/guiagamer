# -*- coding: utf-8 -*-
"""Contenido de GuíaGamer: categorías y artículos (español de México).
Cada artículo: datos comprobados con las fuentes de 'fuentes'.
Campos opcionales: 'fecha' (AAAA-MM-DD, fecha de publicación; si falta se usa la del sitio),
'seo_title' (<title> distinto del H1), 'facts' (lista de (dato, valor) para la ficha),
'antojo' (texto del recuadro "Jugar") y 'botones' (lista de (texto, url)).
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
]

ARTICULOS = [
{
"slug": "juegos-navidenos-gratis-santa",
"fecha": "2026-12-16",
"cat": "navidad", "tendencia": 1, "juego": "santa-war", "tint": "#b3261e",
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
"cat": "rompecabezas", "tendencia": 2, "juego": "minesweeper", "tint": "#2e7d32",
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
"cat": "juegos-de-mesa", "tendencia": 3, "juego": "dominoes", "tint": "#2e6b5e",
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
"cat": "cartas", "tendencia": 4, "juego": "solitaire", "tint": "#2f5d9e",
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
"cat": "juegos-de-mesa", "tendencia": 5, "juego": "parchis", "tint": "#3d6fb0",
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
"cat": "juegos-de-mesa", "tendencia": 6, "juego": "tic-tac-toe", "tint": "#1e5bd8",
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
"cat": "rompecabezas", "tendencia": 7, "juego": "sudoku", "tint": "#0e6e6a",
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
