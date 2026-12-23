# Jorge & Montse

Sitio de boda. Morelia, Michoacán — 30 de enero de 2027.

Es un sitio estático: HTML, CSS y un archivo de JavaScript. No hay build,
no hay dependencias, no hay framework. Se abre el `index.html` y funciona.

```
python3 -m http.server 8000     # y abrir http://localhost:8000
```

(Conviene servirlo por HTTP en vez de abrir el archivo directo: las
tipografías `@font-face` no cargan bajo `file://` en algunos navegadores.)

## Qué hace

Abre con un sobre lacrado. Al hacer click, la solapa se abre, la invitación
sale y se acomoda al lado; al bajar, la invitación crece hasta llenar la
pantalla y a partir de ahí el sitio es un scroll normal:

bienvenidos · cuenta regresiva · la boda · itinerario · vestimenta ·
solo adultos · hospedaje · galería · álbum compartido · mesa de regalos ·
RSVP · mensaje para los novios

«La boda» son dos tarjetas de papel sobre un lino, una por sede, como las
invitaciones impresas que pasaron los novios. El lino es CSS —dos tramas de
rayas cruzadas y una mancha de `feTurbulence`— y no una foto: pesa unos
cientos de bytes en vez de cientos de kilobytes en una sección que va arriba
del todo. Viene en beige y en verde; se cambia con `CONFIG.detallesFondo` o
con el atributo `data-fondo` de la sección. Los novios escogieron beige.

El mismo lino aparece una segunda vez, en «tu opinión nos importa», dentro
de la sección de confirmar: ese bloque era vino sobre vino y se perdía. Ahí
el lino no lleva tarjeta encima, es la superficie misma, y todo lo de
adentro se repinta —los campos del formulario están escritos para el vino y
ese fondo es claro.

«Las fotos de todos» es el único bloque verde de la página. Va entre la
galería y los regalos a propósito, o sea rodeado de dos secciones claras: el
verde pegado al vino se leía navideño —por eso el itinerario acabó siendo un
vino más profundo en vez de verde—, pero entre claras es el tercer color de
la paleta de los novios y hace que la sección no se pierda.

La cuenta regresiva se cambia sola por un mensaje de agradecimiento cuando
pasa la fecha de la boda.

Cuando la invitación termina de crecer y ocupa toda la pantalla, el fondo
blanco se cambia por una foto del save the date (los novios desenfocados con
la iglesia atrás), debajo de un velo crema. Nada del contenido se mueve: el
monograma, los nombres y la fecha quedan igual. Ver
[`assets/README.md`](assets/README.md).

## El modo «hoy es la boda»

El 30 de enero de 2027, de las 00:00 a las 2:00 del día siguiente en hora de
Morelia, el sitio cambia solo: qué está pasando ahorita, qué sigue, un botón
grande de Maps a la sede que toca, el itinerario y las dos sedes. Abajo queda
un link a «ver el sitio completo» (`?completo=1`).

Vive en `assets/js/hoy.js` y **no tiene horarios ni direcciones propios**: los
lee del itinerario y de «los detalles» de `index.html`. Lo único que se agregó
ahí es `data-sede` en cada renglón y `data-fin` en los dos que acaban antes de
que empiece otra cosa.

Cada momento es un cartel con el estilo de las fajillas de las pashminas. El
dibujo, el estampado y la frase van en el renglón del itinerario
(`data-dibujo`, `data-tema`, `data-frase`); los de antes de la misa y el camino
al jardín, arriba de `hoy.js`. Los estampados están en `site.css`. La letra es
`blastine-letras.woff2`: la Blastine de siempre trae sólo números.

La ceremonia civil sale sólo en las invitaciones que la
tienen, igual que en el itinerario.

Para verlo antes: `/?hoy=17:45`, o con una invitación, `/jane-doe?hoy=17:45`
(va a la civil) y `/joe-doe?hoy=17:45` (no va). Sale una barra arriba para
brincar de una hora a otra.

## De dónde viene

Es la implementación de `templates/wedding-site/WeddingSite.dc.html` del
proyecto de Claude Design **"Jorge & Montse Wedding"**. El original está
guardado sin tocar en [`design/templates/wedding-site/`](design/templates/wedding-site/)
como referencia — si el diseño cambia allá, ese archivo es el diff.

El `.dc.html` corre sobre el runtime de Claude Design (React + `support.js` +
`ds-base.js`) y usa una sintaxis propia. La traducción fue:

| En el `.dc.html` | Aquí |
|---|---|
| `ref="{{ heroRef }}"` | `id="jm-hero"` |
| `onClick="{{ openIt }}"` | `addEventListener('click', openIt)` en `site.js` |
| `style-hover="background:#631B29"` | clases `.jm-btn` / `.jm-pill` / … en `site.css` |
| `<helmet>` | el `<head>` del `index.html` |
| `<image-slot src fit="cover">` | `<img class="jm-fill">` con `object-fit:cover` |
| `class Component extends DCLogic` | IIFE en `assets/js/site.js`, método por método |
| `data-props` del panel de edición | el objeto `CONFIG` arriba de `site.js` |

Los `style` inline de cada nodo se conservan tal cual: son el diseño, y
moverlos a clases habría hecho el diff contra el original ilegible.

## Estructura

```
index.html                 markup + estilos inline (igual que el diseño)
site.webmanifest           nombre e iconos para "agregar a inicio"
assets/css/site.css        @font-face, @keyframes, :hover, responsive
assets/js/hoy.js           el modo «hoy es la boda», sólo el 30 de enero
assets/js/site.js          toda la lógica: sobre, scroll, cuenta, galería, música
assets/fonts/              las tipografías de marca
assets/icons/              favicons + icono de app
assets/*.png / *.jpeg      ilustraciones, ornamentos y fotos
assets/boda*.ics           el itinerario para el calendario, generado
panel.html                 /panel: invitaciones, confirmaciones, mesas, recados
libro.html                 /libro: los recados maquetados para leerlos
design/                    el .dc.html original, los generadores de assets
impresos/                  lo que va en papel: hoy, las tarjetas del álbum
pruebas/                   servidor local y repaso de lo que pidieron los novios
```

## Probarlo sin desplegar

```
python3 pruebas/servidor.py     # http://127.0.0.1:8766, contraseña «prueba»
node    pruebas/regresion.mjs   # repasa punto por punto lo que pidieron
python3 pruebas/qr.py           # el QR del álbum, fijado por huella
```

El servidor imita lo que en producción hacen Netlify y sus funciones: las
reescrituras de `netlify.toml`, los links bonitos, las tres APIs con datos
de mentiras, la vista previa con el nombre del invitado, y —esto es lo que
más ha servido— el filtro de Netlify Forms, que sólo se queda con los
campos escritos en `index.html`. Un campo que estrene su `name` desde
JavaScript se cae aquí igual que se caería allá.

El repaso comprueba sobre la página **pintada**, no sobre el HTML. Empieza
revisando que cada clase que usa el HTML tenga al menos una regla en el
CSS, porque una vez se borró sin querer todo el CSS de «los detalles» y la
sección siguió estando en el DOM, completa y con sus clases, pero saliendo
en blanco y con el dibujo de la iglesia del tamaño de la pantalla.

Dos cosas de `assets/` no se editan a mano, se generan:

| Qué | Con qué |
|---|---|
| Los lacres SVG | `python3 design/sello.py assets` |
| `boda.ics` y `boda-civil.ics` | `python3 design/calendario.py assets` |
| Las tarjetas del álbum | `python3 design/mesas.py` y luego `node design/imprimir.mjs` |

El del calendario existe porque los horarios ya se movieron dos veces y
editar a mano dos archivos con el plegado de RFC 5545 —75 **octetos** por
renglón, CRLF, horas en UTC— es justo donde se cuelan los errores. Los
horarios se escriben una vez, en hora de Morelia, y los dos archivos salen
solos.

## Iconos

Se generan desde `assets/monogram-mark.png` y son el lacre del sobre:
disco dorado con el monograma en tinta vino. El monograma solo es un
trazo demasiado fino para 16px — se vuelve un manchón — así que el
sello dorado es el que carga el reconocimiento y el monograma va
apareciendo conforme crece el tamaño.

- `favicon.ico` + `favicon-16/32/48.png` — fondo transparente, así se ve
  bien en pestaña clara y en pestaña oscura.
- `apple-touch-icon.png` (180px) — opaco, porque iOS pinta de negro la
  transparencia, y con margen para que el recorte en squircle no muerda
  el lacre. En la pantalla de inicio dice «Jorge & Montse».
- `icon-192/512.png` — Android, `maskable`, con la zona segura del 80%.

Para regenerarlos si cambia el monograma, el script está en el mensaje
del commit que los añadió.

## Invitaciones personalizadas

Cada invitación tiene su link: `…/jorge-cambron`. Con él, la sección de
confirmar ya sabe quién es —lo saluda por su nombre, le dice cuántos pases
trae y le prellena a sus acompañantes— y la confirmación llega identificada
sin que nadie escriba su nombre.

**Sin link, no hay sección de confirmar.** Los pases los controlan los
novios, y en un link genérico cualquiera podría escribir el nombre y los
lugares que quisiera. Así que sin `?i=` —o con un id que no existe— la
sección entera se oculta, junto con el botón «confirmar» de la nav, que si
no apuntaría a la nada. El formulario se queda en el HTML aunque no se vea:
Netlify Forms lo detecta leyendo el archivo, no la página pintada.

Ese botón de la nav vive sólo en compu. En el teléfono flotaba encima del
contenido durante todo el scroll y los novios pidieron quitarlo: abajo de
900 px la nav se queda nada más con el monograma, que regresa arriba.

- La lista vive en [`netlify/functions/invitados-datos.mts`](netlify/functions/invitados-datos.mts),
  del lado del servidor. **No se publica**: son nombres de gente real, y el
  sitio nunca descarga la lista completa — le pregunta a `/api/invitacion`
  por un id y sólo recibe esa invitación.
- Los links para repartir están en [`INVITACIONES.md`](INVITACIONES.md).
- El link bonito (`/jorge-cambron`) es una reescritura de Netlify a
  `/index.html` con status 200, así que la barra de direcciones lo conserva.
  Como entonces no hay `?i=` que leer, `personalizar()` en `site.js` saca el
  id de la ruta cuando no viene en la query. La forma vieja sigue sirviendo.
  Funciona con cualquier dominio, el de Netlify incluido.
- Para cambiar la lista se edita el `.mts` y se regenera el `.md`.
- **La ceremonia civil se elige invitación por invitación.** A la civil no va
  todo el mundo, así que cada invitación trae un campo `civil`: si es `true`,
  esa persona ve la ceremonia civil de las 18:20 en su itinerario, entre la
  iglesia y la llegada al jardín; si no, esa fila no aparece. Quien entre sin
  link personalizado ve lo que diga `CONFIG.bodaCivil`, y el panel puede pisar
  el valor por invitación. Las fotos con los novios de las 19:30 las ve todo
  el mundo: antes eran la alternativa de la civil, hasta que los novios la
  movieron más temprano.
- Hay dos invitaciones de prueba, `jane-doe` (civil sí) y `joe-doe` (civil no),
  para enseñarles a los novios las dos versiones. **Borrarlas antes de
  publicar de verdad.**

## El panel

`/panel`, con la contraseña de `PANEL_PASSWORD`. Cuatro cosas:

- **Invitaciones** — las 105, hayan contestado o no, con su estado
  (confirmada / sin contestar / no asiste) y un botón para copiar el link
  de cada una. Sirve para ver quién falta y para reenviarle su link a quien
  lo pierda.
- **Confirmaciones** — lo que llega del formulario, con buscador.
- **Mesas** — el acomodo. Se pueden sentar **todas** las invitaciones, no
  sólo las que ya confirmaron: los que faltan aparecen con su fondo rayado
  y sus pases reservados, para poder armar las mesas desde ahora. Los que
  dijeron que no, no aparecen.
- **Libro de recuerdos** — todo lo que le escribieron a los novios, para
  leerlo. No hay nada que escoger: es una vista de lectura. Arriba los
  recados de la sección nueva; abajo, en recuadro punteado, los mensajes que
  en su momento llegaron dentro de una confirmación. De aquí sale el botón
  a `/libro`, que es lo mismo pero maquetado para leerse (ver abajo).

En la tabla de confirmaciones también se ve quién contestó dos veces: la
respuesta vieja se queda a la vista, tachada y marcada «reemplazada», y
fuera de la cuenta de personas.

## El recado

El mensaje que cada invitación le deja a los novios. Tiene su propia
sección y su propia función, `POST /api/recado`, y **no pasa por Netlify
Forms**. Eso es a propósito: cuando era un campo más del formulario de
confirmar,

1. sólo se podía escribir al confirmar —quien ya había confirmado no volvía
   a ver el campo nunca—, y
2. volver a mandarlo creaba **otra confirmación**. Escribir un mensaje
   dejaba dos respuestas de la misma persona y el panel tenía que adivinar
   cuál valía.

Ahora hay un recado por invitación, en el store `recados` bajo
`porInvitacion/<id>`, y se pisa. Se puede escribir sin haber confirmado,
volver a entrar y editarlo, y guardar dos veces deja un recado, no dos.
`/api/invitacion` lo devuelve para que el sitio lo pinte en la caja.

Quién puede escribir: cualquiera que tenga el link de esa invitación, que
es el mismo nivel de confianza que ya tenía confirmar. El link es el
secreto; no hay uno más fuerte que inventar.

**Estos recados no se publican en ningún lado.** Son para Jorge y Montse,
que los van a leer todos juntos al final, de sorpresa. El panel y `/libro`
son los únicos sitios donde salen, y los dos van detrás de la misma
contraseña. Por eso el campo del sitio puede prometer «Sólo lo leen Jorge y
Montse» sin letra chiquita: es verdad, y no hace falta ni casilla de
privacidad ni curaduría que administrar.

Hubo una versión con libro público, casilla de «mejor que sea sólo para
ustedes» y aprobación uno por uno en el panel. Se quitó entera cuando los
novios dijeron que no iban a escoger nada. Si algún día quieren publicarlos,
está en el historial de git — pero entonces hay que volver a pedir permiso,
porque el texto de arriba promete lo contrario.

## El libro de recuerdos

`/libro`, con la misma contraseña del panel (y la misma sesión: quien ya
entró a uno no la vuelve a teclear en el otro). Son los mismos recados que
en el panel, pero maquetados para leerse de corrido, cada uno con su firma
y con fotos entre unos y otros. En el panel están para revisarlos; aquí
para leerlos los dos juntos, que es como se prometió que iba a pasar.

Baja de `POST /api/panel` con `accion: 'libro'`, que devuelve **sólo** los
recados con su firma —no la lista de invitados, ni teléfonos, ni alergias—.
Es una página que se abre delante de gente y a lo mejor se pasa de mano en
mano: mejor que ni siquiera descargue lo que no va a enseñar.

Las fotos son las del save the date, de relleno hasta que existan las de la
boda. Se cambian en un solo lugar: la lista `FOTOS`, arriba del script de
`libro.html`. Y hay hoja de estilo de impresión, por si lo quieren en papel.

## El álbum compartido

La sección «Las fotos de todos» del sitio y las tarjetas que van en las
mesas apuntan al mismo álbum de iCloud. La dirección vive **una sola vez**,
en `ALBUM` arriba de `design/qr.py`; `pruebas/qr.py` y el punto 10 del
repaso comprueban desde los dos lados que no se separen, porque si alguien
cambia una y olvida la otra, la mesa manda a un sitio y la página a otro.

Las tarjetas están en [`impresos/`](impresos/), con su propio README: qué
imprimir, a qué tamaño y cómo volver a generarlas. El código QR lo arma
`design/qr.py`, un codificador escrito con pura librería estándar como los
demás generadores del proyecto. Se verificó módulo por módulo contra la
librería `qrcode` de PyPI y escaneando con OpenCV la hoja a 300 puntos por
pulgada; lo que queda en el repo es la huella, en `pruebas/qr.py`.

Un detalle que hay que saber: los álbumes compartidos de iCloud **se ven**
desde cualquier teléfono con el link, pero para **subir** fotos hace falta
un aparato de Apple. Por eso el sitio lo dice en vez de prometer que
cualquiera puede. Si se prefiere que todo el mundo suba, el cambio es de
álbum (uno de Google Fotos), no de sitio: está anotado en `index.html`.

## Configurar

Arriba de `assets/js/site.js` está `CONFIG`, que es el equivalente exacto a
los controles del panel de edición del diseño:

```js
sealColor: 'verde',            // 'dorado' | 'vino' | 'verde'
backdrop: 'vino',              // 'vino' | 'tinta' | 'verde'
photoTone: 'blanco y negro',   // 'blanco y negro' | 'sepia' | 'color'
floatingDetails: false,        // los destellos (los novios los quitaron)
openOnLoad: false,             // saltarse el sobre
musicSrc: '',                  // vacío = usa el src del <audio>
bodaCivil: false,              // valor de fábrica; el panel lo pisa por
                               // invitación. true = sale la civil de las 18:20
detallesFondo: 'beige',        // el lino de «los detalles»: 'beige' | 'verde'
weddingDate: new Date(2027, 0, 30, 16, 0, 0)
```

## Apagado a la espera de datos

Ya nada. La sección de hospedaje era lo único oculto y se encendió cuando
llegaron los dos hoteles. Si algún día hay que volver a esconder algo, el
patrón es: `hidden` en la sección **y** en su link de la nav, más un
comentario `PENDIENTE` que diga qué falta y cómo encenderla.

El botón de Liverpool sí está encendido: su link funciona. No hay mesa de
Amazon y no va a haberla, así que ese botón se borró: no está oculto
esperando un link.

## Falta llenar

Los datos que faltan están entre corchetes en `index.html`, así que
`grep -n '\[' index.html` los lista todos:

- **Frase de bienvenida** — está la frase base de los novios; quieren una
  versión más cursi antes de publicar.
- **Hospedaje** — nada pendiente para publicar: están el Gamma Morelia
  Vista Bella y el Fiesta Inn Morelia Altozano.

  El Gamma dio convenio el 14 de septiembre, tarifa de boda del 29 al 31
  de enero, reservaciones al 800 504 5000. El código vigente es
  `G1XMBW@GVB`: lo mandó Montse el 23 de noviembre como «el de hotel
  Villa Italia», que es el mismo edificio (Patzimba 171, Vista Bella), y
  reemplaza al primero, `G1XMNU@GVB`. Va en su
  tarjeta, con botón de copiar (el mismo de la CLABE). El Fiesta Inn no
  dio código, así que su tarjeta sigue diciendo lo que sí funciona:
  mencionar la boda al reservar. Nunca publicar un código que no exista.
  Tampoco hay botón de «reservar»: no tenemos link de reserva de ninguno.
- **Boda civil** — ya no es un pendiente de código: se prende por invitación
  desde el panel y `CONFIG.bodaCivil` es sólo el valor de fábrica.
- **Fotos del libro de recuerdos** — hoy son las del save the date, de
  relleno; en enero se cambian por las de la boda en la lista `FOTOS` de
  `libro.html`. No es un pendiente que impida usarlo: el libro funciona.

Las sedes y horarios ya son los reales: Templo del Carmen a las 16:00 y
Jardín Los Magueyes a las 19:00. El itinerario completo va 16:00 iglesia ·
18:20 civil (sólo para quien va) · 19:00 recepción · 19:30 fotos · 20:00 entrada
· 20:30 cena · 21:30 fiesta.

## Assets

Las ilustraciones, fotos, tipografías y la música ya están en el repo
(subidas desde el proyecto de diseño). **[`assets/README.md`](assets/README.md)**
tiene la lista de qué se usa dónde. Si algún archivo llegara a faltar, el
sitio no se rompe: las imágenes que no cargan se ocultan solas.

Los iconos del itinerario (iglesia, cámara, entrada, pastel y acta civil)
son SVG dibujados a mano directamente en `index.html`, en el mismo trazo
crema de las ilustraciones `-dk`. Los dos renglones de Raava —la copa de
martini a las 19:00 y los lentes a las 21:30— sí son ilustraciones: los
objetos van como icono de línea y la perra como dibujo.

## Accesibilidad y degradación

- Sin JavaScript el sobre se queda lacrado como portada y todo el contenido
  de abajo sigue siendo navegable, con la nav visible.
- Con `prefers-reduced-motion` no hay destellos ni parallax y el sobre se abre
  solo, sin la coreografía.
- El sobre se abre con Enter o Espacio; la galería es de `<button>`; el
  lightbox se cierra con Escape, se navega con las flechas y devuelve el foco
  a la foto de donde salió.
