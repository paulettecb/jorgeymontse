# Assets

Todo lo de esta carpeta viene del proyecto de Claude Design
**"Jorge & Montse Wedding"** (`413f7c81-6fdd-4b4b-ac72-a8344445ba64`),
carpeta `assets/`. El sitio los referencia por el mismo nombre, así que
sincronizar es copiar y pegar: mismo archivo, mismo nombre, misma ruta.

## Estado

El canal MCP de Claude Design truncaba los archivos grandes al importar,
así que las ilustraciones, varias fotos y algunas tipografías llegaron
después, subidas a mano (agosto 2026). **Hoy no falta ningún archivo.**

Si algo llegara a faltar, el sitio no se rompe: `site.js` detecta la
imagen que no carga, la oculta y deja el hueco con el color de fondo (ver
`handleMissing` en `assets/js/site.js`). Las celdas de galería sin foto
quedan fuera del lightbox y del conteo.

### Tipografías (`assets/fonts/`)

| Archivo | Rol | Estado |
|---|---|---|
| `Lumiare.otf` | Titulares y nombres de la pareja | ✅ |
| `Lamoric Rowen TTF.ttf` | Ya no se usa: se parecía demasiado a NoirEtBlanc y los novios pidieron sólo tres tipografías | ✅ |
| `Blastine Personal Use Only.ttf` | Script: ampersand, horas, cuenta regresiva | ✅ |
| `noiretblanc.otf` | **Cara de lectura y de detalle**: párrafos, sedes, horarios y todas las versalitas (eyebrows, botones, nav) | ✅ |
| `MovesCabse-Regular.ttf` | Alternativa de caps; hoy sin uso | ✅ |
| `blastine-letras.woff2` | Las frases de los carteles, sólo el día de la boda (con acentos, ñ y signos) | ✅ |
| `Farmhouse.otf` | Ya no se usa (los novios pidieron quitarla); queda por si acaso | ✅ |

Son tres las que el sitio carga: **Lumiare** (titulares), **NoirEtBlanc** (todo
el texto, párrafos y versalitas) y **Blastine** (sólo números y símbolos: horas,
cuenta regresiva y el «&»).

### Ilustraciones y ornamentos

Todas ✅. Las que usa el sitio hoy:

| Archivo | Dónde se usa |
|---|---|
| `monogram-mark.png` | Nav, marca de agua de la tarjeta, bienvenidos, footer, modal luna de miel |
| `sello-vino.svg` (y `-dorado`, `-verde`) | El lacre de la portada. Se generan con `design/sello.py`, no se editan a mano |
| `foto-invitacion.jpeg` | Fondo de la invitación cuando llena la pantalla |
| `ill-baile-dk.png` | Itinerario · 20:00 entrada de los novios |
| `ill-arco-raava-dk.png` | Itinerario · 19:30 ceremonia civil |
| `ill-bici-raava.png` | Mesa de regalos |
| `ill-brindis-raava-dk.png` | RSVP |
| `ill-dog-martini-dk.png` | Itinerario · 19:00 recepción (Raava recostada en la copa) |
| `ill-dog-sunglasses-dk.png` | Itinerario · 21:30 fiesta (Raava se queda de fiesta) |
| `orn-heart-dk.png` | Estado post-boda de la cuenta regresiva y "gracias" del RSVP |
| `foto-propuesta.jpeg` | Separador «donde todo empezó». Es la foto de la propuesta en la playa (la versión editada por Paulette, `assets/savethedatepics/WhatsApp Image 2026-09-01 at 11.06.01.jpg`), recortada a mano a la franja del separador —franja `y = 710..1443` del vertical de 1290×2292—: el original es un vertical de teléfono y con `cover` sólo se veía arena. **Es la única foto del sitio que no va en blanco y negro**, ver abajo |
| `foto-templo-calle.jpeg` | Separador «tú y yo, siempre» |
| `foto-forro-sobre.jpeg` | Forro del sobre de la portada (el rombo: solapa y fondo). Es la M&J-PRE-120 (Raava con el pañuelo del Save the Date) llevada a la proporción del rombo. Una foto vertical metida en el rombo sale enorme y recortada, así que se acomoda sobre un lienzo de la proporción correcta antes de subirla |
| `foto-de-la-mano.jpeg` | Separador «contando los días» |
| `ill-manos-dk.png` | Sección del mensaje para los novios. Va en crema («-dk») porque el fondo de esa sección es vino profundo |
| 33 `foto-*.jpeg` más | Galería (ver abajo) |

### La canción

`cancion.mp3` va a 64 kbps mono. Venía a 192 y pesaba 2.9 MB, que en el
celular era lo más pesado de todo el sitio y se descargaba de golpe justo al
abrir el sobre, que es cuando arranca. A 64 pesa 1.4 MB y para música de
fondo al 35% de volumen no se nota la diferencia.

### La galería

Treinta y cinco fotos: las trece de la sesión en el centro de Morelia que
subió Paulette al final, y las veintidós que ya estaban. No se quitó
ninguna.

**No se recortan.** Cada celda declara la proporción real del archivo en
`--jm-prop`, así que la foto se ve completa, como la encuadró Paulette. Lo
único que se les hizo al meterlas fue bajarlas a 1600px de lado mayor. Si
alguna vez hay que cambiar una, hay que cambiar también su `--jm-prop`: si
no coinciden, el navegador la recorta para llenar la celda y ahí se pierde
el encuadre.

Treinta y cinco es mucho para una sola tira: la forma de la galería está
por replantearse.

### Los dibujos de los novios

Trece dibujos sacados de las láminas que están en `savethedatepics/`
(`Gemini_Generated_Image_*.jpg`). Cada uno va en **dos archivos**: el de tinta
crema lleva el sufijo `-dk` y sirve para los fondos oscuros (itinerario, RSVP,
sobre); el otro, en vino, para los fondos claros. Es el mismo trazo con otro
color, no dos dibujos.

`arco` · `banca` · `baile` · `mejilla` · `farolitos` · `arco-raava` ·
`brindis-raava` · `cargada-raava` · `bici-raava` · `retrato-raava` ·
`frente-raava` · `manos` · `raava-cartel`

Salieron de las láminas por código, no a mano: el papel crema y el filo blanco
de calcomanía son claros y la tinta es oscura, así que la máscara sale del
brillo; los dibujos se separan agrupando la tinta con una dilatación y sacando
componentes conexas; y los pedazos de los dibujos vecinos que se cuelan en cada
recorte se tiran porque son chicos y quedan pegados a la orilla. Si hacen falta
más, el procedimiento está en el historial de git de este cambio.

Los iconos del itinerario (iglesia, cámara, los novios entrando, pastel y
acta civil) son SVG inline en `index.html`, no archivos. Los que llevan
relleno usan `var(--itin-bg)`, el mismo color del fondo del itinerario, para
recortar lo que tienen detrás: si cambias ese fondo, cámbialo en `site.css`
y los SVG siguen.

Tres renglones no llevan icono sino **ilustración**, en el mismo trazo
detallado: Raava en la copa a las 19:00, los novios entrando a las 20:00 y
Raava con lentes a las 21:30. El criterio quedó así: **los objetos son
iconos de línea; los novios y la perra son ilustración**.

`ill-couple-entrance-dk.png` es un dibujo de los novios, subido como
`savethedatepics/WhatsApp Image 2026-08-31 at 10.56.21.jpeg`. Venía en trazo
vino sobre papel crema: se le quitó el fondo por luminancia (el papel ronda
237 de luz y el trazo baja de 140, así que separan limpio) y se repintó al
crema `#EEEBE6`. Antes de reducir se engrosó el trazo dos pasadas: a los
132&nbsp;px del itinerario, las líneas finas del velo y el vestido se
perdían y quedaba una mancha.

`ill-dog-martini-dk.png` se derivó del dibujo que mandaron los novios,
guardado sin tocar en `savethedatepics/raava.svg`. Ese archivo dice `.svg`
pero por dentro es un PNG de 1.5 MB envuelto en un `<svg>`: no es vector.
Para el sitio se le sacó el PNG, se recortó el margen, se repintó del negro
original al crema `#EEEBE6` (el mismo de la de lentes) y se escaló a 900 px
de ancho — 158 KB en vez de 1.5 MB. Si el dibujo cambia, el procedimiento se
repite; el original se queda donde está como respaldo.

Los garigoles (`orn-divider`, `orn-flourish`, `orn-sprig`) y las
ilustraciones de la sección "Nuestra historia" (`ill-couple-smile-lt`,
`ill-couple-lift-lt`, etc.) salieron del sitio por decisión de los novios,
pero los archivos se quedan por si algo regresa.

Convención del design system: `-lt` = oro profundo (#9C7638) para fondos
claros, `-dk` = crema pálido (#E3C79B) para fondos vino. No intercambiarlos.

### `savethedatepics/`

Los originales de la sesión, tal como los subieron los novios: 38 fotos y
el dibujo de Raava, unos 130 MB. **El sitio no sirve esta carpeta**
—`netlify.toml` la manda a 404— porque son fotos privadas y el `publish`
del proyecto es la raíz del repo. Es un archivo, no una carpeta de assets:
lo que el sitio usa sale de aquí procesado y vive en `assets/`.

### Las fotos de la galería y los separadores

Salen de `savethedatepics/`, la sesión del save the date. Los originales
miden hasta 6240 px y pesan varios MB; las del sitio van a 1200–2000 px de
ancho.

La galería son **doce**, en rejilla de tres columnas. El orden importa en un
sitio: `foto-raava-banca` va en la posición 5 —el centro de la segunda
fila— porque los novios la querían al medio, no abriendo.

    1 beso-calle      2 puerta-templo   3 caminando
    4 vuelta          5 RAAVA           6 abrazo-calle
    7 sentados        8 beso-alzada     9 risa
    10 frente-a-frente 11 cachetes      12 puerta-raava

Los separadores llevan `object-position` propio, no el centro: en «donde
todo empezó» el encuadre centrado salía casi puro cielo, así que va al 78%,
anclado abajo.

**«Contando los días» necesitó más que un anclaje.** El separador mete la
foto en un contenedor del 118% de alto con `top:-9%`, y el parallax lo
mueve otro ±7%: entre las dos cosas se puede esconder hasta el 15% de
arriba. Las cabezas de los novios estaban al 3% de la foto, así que salían
cortados en cualquier anclaje. La solución fue **extenderle el cielo**:
`foto-de-la-mano.jpeg` lleva un 16% de alto añadido arriba, estirando la
banda superior de la propia foto —que está desenfocada y es un degradado
suave, así que el estirón no se ve— y con eso las cabezas bajan al 16% y
libran el recorte en todo el recorrido del scroll.

Si cambias una foto de separador, mira el encuadre en los tres momentos del
parallax (entrando, centrada y saliendo), no sólo con la sección centrada.

Las fotos viejas (`foto-cerro`, `foto-desierto`, `foto-noche`,
`foto-titulacion`, `foto-vinedo`) se quedan en el repo pero ya no se usan.
`foto-playa` ya no se usa: el separador «donde todo empezó» ahora es
`foto-propuesta`.

Todas se ven en blanco y negro (`CONFIG.photoTone`) **menos una**: el separador
«donde todo empezó» lleva `data-tono="grayscale(.55) contrast(1.04)"` en el
`[data-photo]`, y `data-tono` gana sobre `CONFIG.photoTone` (en `pintaTodo` y en
`setupGaleriaSinMouse`). Es a propósito: el motivo de esa foto es el reflejo del
atardecer sobre el agua, y en gris total desaparece y queda una mancha. A `.55`
pasa el oro sin salirse de la paleta vino y oro. Si algún día hay que volverla
blanco y negro, se borra el atributo y ya. Para las demás, `data-tono` no
existe y mandan `CONFIG.photoTone` y la regla de la galería, que **se
colorean**: en compu al pasar el mouse, y en celular —donde no hay hover—
cuando la foto cruza el centro de la pantalla al hacer scroll. Los dos
disparadores nunca conviven: `setupGaleriaSinMouse` sólo se monta si
`(hover: hover)` es falso, porque si no, mouse y scroll se pelean por el
mismo filtro. Con `prefers-reduced-motion` no se monta ninguno.

Los separadores se quedan en blanco y negro fijo: llevan una frase encima y
el color le quitaría contraste al texto.

### La foto de fondo de la invitación

`foto-invitacion.jpeg` sale de `savethedatepics/M&J-PRE-215.jpeg` (los novios
desenfocados al frente, la cúpula del templo nítida atrás). El original mide
4160×6240 y pesa 5 MB; la del sitio va a 1600 px de ancho y 250 KB, con la
saturación al 72%, el punto negro subido a 30 y el contraste al 94%: el saco
oscuro dejaba de ser un agujero y la foto se acerca al tono cálido de la
paleta sin volverse blanco y negro.

Aparece **sólo cuando la invitación ya llenó la pantalla** — `site.js` le sube
la opacidad de 0 a 1 entre `p=0.78` y `p=1`. Antes de eso la tarjeta sale
blanca del sobre, como siempre. Sin JavaScript nunca aparece.

El encuadre es `object-position: center 65%`, no el centro: centrada, la torre
quedaba justo detrás del nombre y no se veía. Bajando el anclaje, la iglesia
sube al tercio derecho y libra la columna de texto.

Encima va `.jm-hero-velo` (en `site.css`), un velo crema **radial**: casi
cerrado en el centro, donde vive el texto, y abierto en las orillas, donde la
foto se ve. Tiene que ser radial: con un velo parejo el «nos casamos» en verde
olivo no llega a AA sobre la foto — necesitaría un fondo casi blanco, y
entonces la foto ya no se vería. En móvil el velo cierra más porque el texto se
pinta a ~20 px en vez de ~36 px, y el piso de contraste sube de 3:1 a 4.5:1.

Si cambias la foto, **vuelve a medir**: el script que compara cada renglón
contra su fondo real está en el mensaje del commit que la añadió.

### Audio

| Archivo | Dónde se usa | Estado |
|---|---|---|
| `cancion.mp3` | Botón de música (abajo a la derecha) y arranque al abrir el sobre | ✅ · es la canción de Elvis que eligieron los novios, reencodeada a 64 kbps |
| `musica.m4a` | Nada. Es la canción de relleno que estuvo mientras llegaba la de Elvis | se quedó en el repo, sin usar |

El botón sólo aparece si el `<audio>` tiene `src`; hoy apunta a
`assets/cancion.mp3`. Si prefieres no poner música, borra el atributo `src`
del `<audio id="jm-audio">` en `index.html` y el botón desaparece solo.
