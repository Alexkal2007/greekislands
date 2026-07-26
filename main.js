// Mobile nav toggle
document.addEventListener('DOMContentLoaded', function () {
  var toggle = document.getElementById('navToggle');
  var links = document.getElementById('navLinks');
  if (toggle && links) {
    toggle.addEventListener('click', function () {
      var open = links.classList.toggle('open');
      toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
  }

  // Normalize Greek/Latin text for search: lowercase + strip accents/tonos
  // so "Κρήτη", "κρητη", "κρήτη" and "crete" all match consistently.
  function normalize(str) {
    return (str || '')
      .toString()
      .normalize('NFD')
      .replace(/[\u0300-\u036f]/g, '') // strip combining diacritical marks (tonos, etc.)
      .toLowerCase();
  }

  // Live search filter (home page grid) — also supports being pre-filled
  // via a ?region=... URL parameter, used by the region links in the navbar.
  var input = document.getElementById('searchInput');
  var grid = document.getElementById('islandGrid');
  var empty = document.getElementById('searchEmpty');

  if (input && grid) {
    var cards = Array.prototype.slice.call(grid.querySelectorAll('.island-card'));

    function runFilter() {
      var q = normalize(input.value.trim());
      var visibleCount = 0;
      cards.forEach(function (card) {
        var name = normalize(card.getAttribute('data-name'));
        var region = normalize(card.getAttribute('data-region'));
        var match = q === '' || name.indexOf(q) !== -1 || region.indexOf(q) !== -1;
        card.classList.toggle('is-hidden', !match);
        if (match) visibleCount++;
      });
      if (empty) empty.style.display = visibleCount === 0 ? 'block' : 'none';
    }

    input.addEventListener('input', runFilter);
    input.addEventListener('keyup', runFilter);
    input.addEventListener('search', runFilter); // fires on the little "x" clear button in some browsers

    // Pre-fill from ?region=... (set by the region links in the navbar)
    var params = new URLSearchParams(window.location.search);
    var regionParam = params.get('region');
    if (regionParam) {
      input.value = regionParam;
    }
    runFilter(); // run once on load, whether pre-filled or restored by the browser
  }
});
