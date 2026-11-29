// Nette Guinée — interactions (menu mobile, filtres, copie de lien, présélection du service)
(function () {
  var burger = document.querySelector('.burger');
  var nav = document.getElementById('nav');
  if (burger && nav) {
    burger.addEventListener('click', function () {
      var open = nav.classList.toggle('open');
      burger.setAttribute('aria-expanded', open ? 'true' : 'false');
      burger.setAttribute('aria-label', open ? 'Fermer le menu' : 'Ouvrir le menu');
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && nav.classList.contains('open')) { burger.click(); burger.focus(); }
    });
  }

  var filters = document.querySelectorAll('.filter');
  filters.forEach(function (btn) {
    btn.addEventListener('click', function () {
      var f = btn.getAttribute('data-filter');
      filters.forEach(function (b) { b.classList.toggle('is-on', b === btn); });
      document.querySelectorAll('.works .work').forEach(function (w) {
        w.hidden = !(f === 'all' || w.getAttribute('data-cat') === f);
      });
    });
  });

  document.querySelectorAll('.copy-link').forEach(function (b) {
    b.addEventListener('click', function () {
      var url = b.getAttribute('data-url');
      if (navigator.clipboard) {
        navigator.clipboard.writeText(url).then(function () {
          b.setAttribute('aria-label', 'Lien copié'); b.style.background = '#1faa53';
          setTimeout(function () { b.setAttribute('aria-label', 'Copier le lien'); b.style.background = ''; }, 1800);
        });
      }
    });
  });

  var sel = document.getElementById('f-service');
  if (sel) {
    var m = location.search.match(/service=([a-z-]+)/);
    if (m) sel.value = m[1];
  }

  // Masque les liens réseaux sociaux non encore renseignés ? Non : ils restent visibles, prêts à être complétés.
})();
