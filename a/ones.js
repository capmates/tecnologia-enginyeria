/* Ones trifàsiques animades de la portada (ES5, Chrome 79). */
(function () {
  var cv = document.getElementById('ones');
  if (!cv || !cv.getContext) return;
  var ctx = cv.getContext('2d');
  var cols = ['#FFC24B', '#3DE0FF', '#FF5FA2'];
  var quiet = window.matchMedia && window.matchMedia('(prefers-reduced-motion: reduce)').matches;
  var W = 0, H = 0, dpr = 1, freq = document.getElementById('freq'), lastF = 0;

  function mida() {
    dpr = Math.min(window.devicePixelRatio || 1, 2);
    W = cv.clientWidth; H = cv.clientHeight;
    cv.width = W * dpr; cv.height = H * dpr;
    ctx.setTransform(dpr, 0, 0, dpr, 0, 0);
  }

  function dibuixa(t) {
    ctx.clearRect(0, 0, W, H);
    var amp = H * 0.36, mid = H * 0.5, k = (Math.PI * 2) / Math.max(320, W / 4.2);
    var grad = ctx.createLinearGradient(0, 0, W, 0);
    for (var f = 0; f < 3; f++) {
      var ph = f * 2 * Math.PI / 3 - t * 1.4;
      ctx.beginPath();
      for (var x = 0; x <= W; x += 3) {
        var y = mid - amp * Math.sin(k * x + ph);
        if (x === 0) ctx.moveTo(x, y); else ctx.lineTo(x, y);
      }
      ctx.strokeStyle = cols[f];
      ctx.lineWidth = 2.4;
      ctx.shadowColor = cols[f];
      ctx.shadowBlur = 14;
      ctx.globalAlpha = 0.9;
      ctx.stroke();
    }
    ctx.shadowBlur = 0;
    ctx.globalAlpha = 1;
    // esvaeix les vores
    ctx.globalCompositeOperation = 'destination-in';
    grad.addColorStop(0, 'rgba(0,0,0,0)');
    grad.addColorStop(0.12, 'rgba(0,0,0,1)');
    grad.addColorStop(0.88, 'rgba(0,0,0,1)');
    grad.addColorStop(1, 'rgba(0,0,0,0)');
    ctx.fillStyle = grad;
    ctx.fillRect(0, 0, W, H);
    ctx.globalCompositeOperation = 'source-over';
    // punt de lectura
    var px = W * 0.62;
    for (var g = 0; g < 2; g++) {
      var yy = mid - amp * Math.sin(k * px + g * 2 * Math.PI / 3 - t * 1.4);
      ctx.beginPath(); ctx.arc(px, yy, 4.5, 0, 7); ctx.fillStyle = cols[g]; ctx.fill();
    }
    if (freq && t - lastF > 0.8) {
      lastF = t;
      freq.textContent = (49.97 + Math.random() * 0.06).toFixed(2).replace('.', ',');
    }
  }

  function bucle(ms) { dibuixa(ms / 1000); requestAnimationFrame(bucle); }
  mida();
  window.addEventListener('resize', function () { mida(); if (quiet) dibuixa(0); });
  if (quiet) dibuixa(0); else requestAnimationFrame(bucle);
})();
