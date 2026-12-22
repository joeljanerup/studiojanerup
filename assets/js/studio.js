(function () {
  // Lightbox för galleriet
  var box = document.createElement('div');
  box.className = 'lightbox';
  box.innerHTML = '<img alt=""><p></p>';
  document.body.appendChild(box);
  var img = box.querySelector('img'), cap = box.querySelector('p');

  document.addEventListener('click', function (e) {
    var a = e.target.closest('[data-lightbox]');
    if (a) {
      e.preventDefault();
      img.src = a.href;
      cap.textContent = a.getAttribute('data-caption') || '';
      box.classList.add('open');
    } else if (box.contains(e.target)) {
      box.classList.remove('open');
    }
  });
  document.addEventListener('keydown', function (e) {
    if (e.key === 'Escape') box.classList.remove('open');
  });

  // E-postadressen finns aldrig som klartext i HTML (skydd mot spam-skördare)
  function address(el) { return el.getAttribute('data-mail').replace('|', '@'); }
  Array.prototype.forEach.call(document.querySelectorAll('a[data-mail]'), function (a) {
    a.href = 'mailto:' + address(a);
    if (a.classList.contains('mail-link')) a.textContent = address(a);
  });

  // Beställningsformulär: förifyll produkt och skicka via mejl om ingen endpoint är satt
  var form = document.getElementById('order-form');
  if (!form) return;
  var wanted = new URLSearchParams(location.search).get('produkt');
  if (wanted) form.elements.product.value = wanted;

  if (!form.getAttribute('action')) {
    form.addEventListener('submit', function (e) {
      e.preventDefault();
      var f = form.elements;
      var body = 'Namn: ' + f.name.value + '\nE-post: ' + f.email.value +
        '\nTelefon: ' + f.phone.value + '\nProdukt: ' + f.product.value +
        '\nAntal: ' + f.quantity.value + '\n\n' + f.message.value;
      location.href = 'mailto:' + address(form) +
        '?subject=' + encodeURIComponent('Beställning: ' + f.product.value) +
        '&body=' + encodeURIComponent(body);
    });
  }
})();
