(function () {
  'use strict';

  document.querySelectorAll('.mw-header').forEach(function (header) {
    var toggle = header.querySelector('.mw-menu-toggle');
    var nav = header.querySelector('.mw-nav');
    if (!toggle || !nav) return;

    function closeMenu(returnFocus) {
      header.classList.remove('mw-header--open');
      header.querySelectorAll('.mw-nav-group').forEach(function(group){group.open=false;});
      toggle.setAttribute('aria-expanded', 'false');
      if (returnFocus) toggle.focus();
    }

    header.querySelectorAll('.mw-nav-group').forEach(function(group){group.addEventListener('toggle',function(){if(group.open)header.querySelectorAll('.mw-nav-group').forEach(function(other){if(other!==group)other.open=false;});});});
    document.addEventListener('click',function(event){if(!header.contains(event.target))header.querySelectorAll('.mw-nav-group').forEach(function(group){group.open=false;});});
    document.addEventListener('keydown',function(event){if(event.key==='Escape')header.querySelectorAll('.mw-nav-group[open]').forEach(function(group){group.open=false;group.querySelector('summary').focus();});});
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
