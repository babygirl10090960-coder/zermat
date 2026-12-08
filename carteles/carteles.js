/* Carteles para imprimir: dibuja los QR con el mismo estilo de la tienda.
   Cada QR lleva su origen (?src=...) para saber en la Bandeja de dónde llegó la clienta. */
(function(){
  const T = window.TIENDA || {};
  const tienda = T.url || 'https://aromas-que-enamoran.onrender.com/';
  const numero = (T.pais || '1') + (T.whatsapp || '');

  function qrBonito(texto, color){
    const q = qrcode(0, 'Q'); q.addData(unescape(encodeURIComponent(texto))); q.make();
    const n = q.getModuleCount(), m = 3, t = n + m * 2, c = Math.floor(n / 2), hueco = Math.round(n * .09);
    const esOjo = (r, k) => (r < 7 && k < 7) || (r < 7 && k >= n - 7) || (r >= n - 7 && k < 7);
    let d = '';
    for (let r = 0; r < n; r++) for (let k = 0; k < n; k++){
      if (!q.isDark(r, k) || esOjo(r, k) || (Math.abs(r - c) <= hueco && Math.abs(k - c) <= hueco)) continue;
      d += `<circle cx="${k + m + .5}" cy="${r + m + .5}" r=".47"/>`;
    }
    const ojo = (x, y) => `<rect x="${x + .5}" y="${y + .5}" width="6" height="6" rx="1.9" fill="none" stroke="${color}" stroke-width="1"/><rect x="${x + 2}" y="${y + 2}" width="3" height="3" rx=".9"/>`;
    const h = hueco + .3, cx = c + m + .5;
    return `<svg viewBox="0 0 ${t} ${t}" role="img" aria-label="Código QR" xmlns="http://www.w3.org/2000/svg"><rect width="${t}" height="${t}" rx="3" fill="#fff"/><g fill="${color}">${d}${ojo(m, m)}${ojo(m + n - 7, m)}${ojo(m, m + n - 7)}</g>` +
      `<rect x="${cx - h}" y="${cx - h}" width="${h * 2}" height="${h * 2}" rx="${h * .6}" fill="#fff"/>` +
      `<path transform="translate(${cx} ${cx + .25}) scale(${h * .072})" fill="#b04870" d="M0 6.5C-1.2 5.4-7 1.6-7-2.6-7-5.6-4.1-7.2-2-5.8-1.1-5.2-.4-4.3 0-3.6.4-4.3 1.1-5.2 2-5.8 4.1-7.2 7-5.6 7-2.6 7 1.6 1.2 5.4 0 6.5Z"/></svg>`;
  }

  document.querySelectorAll('[data-qr]').forEach(el => {
    const src = el.dataset.qr;
    const destino = el.hasAttribute('data-wa')
      ? 'https://wa.me/' + numero + '?text=' + encodeURIComponent('Hola Araceli 🌸\nOrigen: ' + src)
      : tienda + '?src=' + src;
    el.innerHTML = qrBonito(destino, el.dataset.color || '#2a0f22');
  });
  document.querySelectorAll('[data-tel]').forEach(el => el.textContent = T.telefonoVisible || '');
})();
