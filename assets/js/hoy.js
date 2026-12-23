/* ============================================================
   Modo «hoy es la boda»

   El 30 de enero de 2027 el sitio cambia solo: en vez del sobre y todas
   las secciones, qué está pasando ahorita, qué sigue, el botón de Maps en
   grande, el itinerario y las dos sedes. Es lo que la gente abre cuando va
   llegando tarde a la iglesia.

   Los horarios y las direcciones NO están aquí: se leen del itinerario y
   de «los detalles» de index.html. Si cambian allá, cambian aquí.

   Para verlo antes:   /?hoy=17:45   o   /jane-doe?hoy=17:45
   Trae una barra para brincar de una hora a otra. Las horas de 00:00 a
   01:59 son las de la madrugada del 31, todavía en la fiesta.

   Para ver el sitio de siempre ese día:   ?completo=1
   ============================================================ */
(function () {
  'use strict';

  /* Morelia es UTC-6 todo el año desde 2022. Se trabaja con el instante y no
     con la hora del teléfono, para que a quien traiga otro huso le salga
     igual. MEDIANOCHE son las 00:00 del 30 en Morelia. */
  var MEDIANOCHE = Date.UTC(2027, 0, 30, 6, 0, 0);
  var MIN = 60000;
  /* Se acaba a las 2:00 del 31, que es cuando acaba la fiesta en el archivo
     del calendario (el `data-fin` de su renglón). No a medianoche: a esa hora
     todavía hay gente buscando cómo llegar. */
  var DURA = 26 * 60;

  var params;
  try { params = new URLSearchParams(window.location.search); }
  catch (e) { return; }

  var html = document.documentElement;
  var $ = function (id) { return document.getElementById(id); };

  /* «17:45» → minutos desde la medianoche del 30. De 0:00 a 2:00 es el 31. */
  function minutos(hhmm) {
    var m = /^(\d{1,2}):(\d{2})$/.exec((hhmm || '').trim());
    if (!m || +m[1] > 23 || +m[2] > 59) return null;
    var t = +m[1] * 60 + +m[2];
    return t <= DURA - 1440 ? t + 1440 : t;
  }

  /* En la vista previa el reloj arranca en la hora pedida y sigue corriendo. */
  var previa = params.has('hoy');
  var desfase = 0;
  if (previa) {
    var pedida = minutos(params.get('hoy'));
    desfase = MEDIANOCHE + (pedida === null ? 10 * 60 : pedida) * MIN - Date.now();
  }
  function ahora() { return (Date.now() + desfase - MEDIANOCHE) / MIN; }
  function esHoy() { var t = ahora(); return t >= 0 && t < DURA; }

  /* Los carteles de los ratos en que no está pasando nada. Los demás van en su
     renglón del itinerario. */
  var ANTES  = { tema: 'ramitas', dibujo: 'ill-raava-cartel-grande-dk', frase: 'hoy nos casamos' };
  var CAMINO = { tema: 'ramitas', dibujo: 'ill-bici-raava-dk', frase: 'vámonos al jardín' };

  var completo = params.has('completo') && !previa;
  var activo = esHoy() && !completo;
  if (activo) html.classList.add('jm-hoy');

  /* Los teléfonos guardan las pestañas abiertas por días y las regresan sin
     volver a cargar. Al volver a una que se quedó en el modo que ya no toca,
     se recarga; menos si la persona dejó algo escrito a medias. */
  var escribio = false;
  document.addEventListener('input', function () { escribio = true; });
  function revisa() {
    if (document.visibilityState !== 'visible' || previa || completo) return;
    if (esHoy() !== activo && !escribio) window.location.reload();
  }
  document.addEventListener('visibilitychange', revisa);
  window.addEventListener('pageshow', revisa);

  /* ---------- lo que dice la página ---------- */
  function sede(id) {
    var s = document.querySelector('.jm-sede[data-sede="' + id + '"]');
    return {
      id: id,
      nombre: s.querySelector('.jm-sede-nombre').textContent.trim(),
      maps: s.querySelector('.jm-sede-btn').getAttribute('href')
    };
  }

  /* Los renglones que esta invitación sí ve, en orden. Cada cosa acaba cuando
     empieza la siguiente, menos las que traen `data-fin`. */
  function eventos() {
    var filas = Array.prototype.slice.call(document.querySelectorAll('.jm-itin-row'))
      .filter(function (f) { return f.style.display !== 'none'; });
    var evs = filas.map(function (f) {
      var hora = f.firstElementChild.textContent.trim();
      return {
        fila: f, hora: hora, ini: minutos(hora), fin: minutos(f.dataset.fin),
        que: f.lastElementChild.textContent.trim(), sede: sede(f.dataset.sede)
      };
    });
    evs.forEach(function (e, i) {
      if (e.fin === null) e.fin = evs[i + 1] ? evs[i + 1].ini : DURA;
    });
    return evs;
  }

  /* Hacia arriba: a las 15:59:30 falta un minuto, no cero. */
  function faltan(min) {
    var m = Math.max(1, Math.ceil(min)), h = Math.floor(m / 60);
    m -= h * 60;
    return (h ? h + ' h' : '') + (h && m ? ' ' : '') + (m ? m + ' min' : '');
  }

  function pon(id, texto) {
    var n = $(id);
    if (n.textContent !== texto) n.textContent = texto;
  }

  /* El dibujo va como máscara y no como <img> para pintarlo del color de la
     tinta de cada cartel. Si no carga, no se ve nada, que es lo que se quiere. */
  var puesto = '';
  function ponCartel(c) {
    if (puesto === c.frase) return;
    puesto = c.frase;
    pon('jm-hoy-frase', c.frase);
    var frase = $('jm-hoy-frase');
    frase.style.setProperty('--letras', c.frase.length);
    frase.classList.toggle('is-larga', c.frase.length > 15);
    $('hoy').setAttribute('data-tema', c.tema);
    var viejo = $('jm-hoy-ill'), ill = viejo.cloneNode(false);
    var url = 'url("assets/' + c.dibujo + '.png")';
    ill.style.webkitMaskImage = url;
    ill.style.maskImage = url;
    viejo.parentNode.replaceChild(ill, viejo);   /* nodo nuevo: vuelve a entrar brincando */
  }

  function pinta() {
    if (!activo) return;
    /* Nunca más allá del final: si alguien deja la página abierta toda la
       noche, se queda en la fiesta. */
    var t = Math.min(ahora(), DURA - 1);
    var evs = eventos();
    var actual = null, sigue = null;
    evs.forEach(function (e) {
      if (t >= e.ini && t < e.fin) actual = e;
      if (t < e.ini && !sigue) sigue = e;
    });
    var e = actual || sigue;

    pon('jm-hoy-cuando', actual ? 'ahorita, desde las ' + e.hora
                               : 'a las ' + e.hora + ', en ' + faltan(e.ini - t));
    pon('jm-hoy-que', e.que);
    pon('jm-hoy-lugar', e.sede.nombre);
    var maps = $('jm-hoy-maps');
    maps.setAttribute('href', e.sede.maps);
    maps.setAttribute('aria-label', 'Cómo llegar: ' + e.sede.nombre + ', en Google Maps');

    ponCartel(actual ? e.fila.dataset : e === evs[0] ? ANTES : CAMINO);

    /* Lo que sigue. Si es en otro lado, también cómo llegar allá: de la
       iglesia la gente se va al jardín sin esperar a que cambie la página. */
    var luego = actual && sigue;
    $('jm-hoy-luego').hidden = !luego;
    if (luego) {
      pon('jm-hoy-luego-txt', 'Sigue: ' + sigue.que + ', ' + sigue.hora);
      var otra = sigue.sede.id !== actual.sede.id, link = $('jm-hoy-luego-maps');
      link.hidden = !otra;
      if (otra) {
        link.setAttribute('href', sigue.sede.maps);
        pon('jm-hoy-luego-maps', 'Cómo llegar al ' + sigue.sede.nombre);
      }
    }

    evs.forEach(function (x) {
      x.fila.classList.toggle('is-paso', t >= x.fin);
      x.fila.classList.toggle('is-ahora', x === actual);
      if (x === actual) x.fila.setAttribute('aria-current', 'time');
      else x.fila.removeAttribute('aria-current');
    });
  }

  /* El mismo link, con otro parámetro. Conserva el `?i=` de quien lo traiga. */
  function liga(clave, valor) {
    var q = new URLSearchParams(window.location.search);
    q.delete('hoy'); q.delete('completo');
    q.set(clave, valor);
    return window.location.pathname + '?' + q.toString().replace(/%3A/g, ':');
  }

  function ponBarra() {
    var barra = document.createElement('nav');
    barra.className = 'jm-hoy-previa';
    barra.setAttribute('aria-label', 'Vista previa: elegir la hora');
    var horas = ['10:00', '16:10', '18:00', '18:30', '19:10', '19:40', '20:10', '20:40', '22:00'];
    barra.innerHTML = '<span>vista previa</span>' + horas.map(function (h) {
      return '<a href="' + liga('hoy', h) + '"' +
        (h === params.get('hoy') ? ' aria-current="page"' : '') + '>' + h + '</a>';
    }).join('');
    var root = $('jm-root');
    root.insertBefore(barra, root.firstChild);
    var elegida = barra.querySelector('[aria-current]');
    if (elegida) barra.scrollLeft = elegida.offsetLeft - barra.clientWidth / 2;
  }

  /* Lo llama site.js al arrancar. Contesta si el modo quedó puesto. */
  function arranca() {
    if (!activo) return false;
    try {
      pinta();
      $('hoy').hidden = false;
      var completa = $('jm-hoy-completo');
      completa.setAttribute('href', liga('completo', '1'));
      completa.hidden = false;
      /* Ese día las horas van antes que las direcciones. */
      var det = $('detalles');
      det.parentNode.insertBefore($('itinerario'), det);
      /* La fecha sobra ese día. */
      det.querySelector('.jm-det-tit').textContent = 'dónde es';
      if (previa) ponBarra();
      setInterval(pinta, 5000);
      document.addEventListener('visibilitychange', pinta);
      return true;
    } catch (e) {
      /* Más vale el sitio de siempre que una página a medias. */
      activo = false;
      html.classList.remove('jm-hoy');
      $('hoy').hidden = true;
      if (window.console) console.error(e);
      return false;
    }
  }

  window.JMHoy = { arranca: arranca, pinta: pinta };
})();
