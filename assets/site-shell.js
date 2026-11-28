(function () {
  'use strict';

  document.querySelectorAll('.mw-header').forEach(function (header) {
    var toggle = header.querySelector('.mw-menu-toggle');
    var nav = header.querySelector('.mw-nav');
    if (!toggle || !nav) return;

    function closeMenu(returnFocus) {
      header.classList.remove('mw-header--open');
      toggle.setAttribute('aria-expanded', 'false');
      if (returnFocus) toggle.focus();
    }

    toggle.addEventListener('click', function () {
      var open = toggle.getAttribute('aria-expanded') !== 'true';
      header.classList.toggle('mw-header--open', open);
      toggle.setAttribute('aria-expanded', String(open));
    });

    nav.addEventListener('click', function (event) {
      if (event.target.closest('a')) closeMenu(false);
    });

    document.addEventListener('keydown', function (event) {
      if (event.key === 'Escape' && header.classList.contains('mw-header--open')) {
        closeMenu(true);
      }
    });

    window.addEventListener('resize', function () {
      if (window.innerWidth > 900) closeMenu(false);
    });
  });
})();
