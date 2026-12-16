/* Selector de disseny (comú a tots els dissenys). ES5, compatible amb Chrome 79.
   - Desa el disseny de la pàgina actual a localStorage («disseny»), perquè l'arrel hi torni.
   - En canviar de disseny, conserva l'ancoratge (#...) de la pàgina.
   - Botó per amagar/mostrar la barra (es recorda a localStorage «sd-amagat»). */
(function () {
  var html = document.documentElement;
  var actual = html.getAttribute('data-disseny');
  function desa(k, v) { try { localStorage.setItem(k, v); } catch (e) {} }
  function llegeix(k) { try { return localStorage.getItem(k); } catch (e) { return null; } }

  if (actual) desa('disseny', actual);
  if (llegeix('sd-amagat') === '1') html.className += ' sd-amagat';

  function amaga(si) {
    if (si) { if (!/(^| )sd-amagat( |$)/.test(html.className)) html.className += ' sd-amagat'; }
    else { html.className = html.className.replace(/(^| )sd-amagat( |$)/g, ' '); }
    desa('sd-amagat', si ? '1' : '0');
  }

  function prepara() {
    var barra = document.getElementById('sd');
    if (!barra) return;
    var ops = barra.querySelectorAll('.sd-op');
    for (var i = 0; i < ops.length; i++) {
      ops[i].addEventListener('click', function () {
        desa('disseny', this.getAttribute('data-d'));
        if (location.hash) this.setAttribute('href', this.getAttribute('href').split('#')[0] + location.hash);
      });
    }
    var bA = barra.querySelector('.sd-amaga'), bM = document.getElementById('sd-mostra');
    if (bA) bA.addEventListener('click', function () { amaga(true); if (bM) bM.focus(); });
    if (bM) bM.addEventListener('click', function () { amaga(false); var a = barra.querySelector('[aria-current]'); if (a) a.focus(); });
    // al mòbil, que l'opció activa es vegi encara que la barra s'hagi de desplaçar
    var cont = barra.querySelector('.sd-in'), act = barra.querySelector('[aria-current]');
    if (cont && act && act.offsetLeft + act.offsetWidth > cont.clientWidth) {
      cont.scrollLeft = act.offsetLeft - 60;
    }
  }
  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', prepara);
  else prepara();
})();
