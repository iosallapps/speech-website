// Sayloud: mobile menu and the header's frosted background once the page scrolls.
(function () {
  'use strict';

  var header = document.querySelector('header.site');
  var menuBtn = document.querySelector('.mobile-menu-btn');
  var links = document.querySelector('.nav-links');
  var SCROLLED_AFTER_PX = 8;

  function closeMenu() {
    links.classList.remove('active');
    menuBtn.setAttribute('aria-expanded', 'false');
  }

  if (menuBtn && links) {
    menuBtn.addEventListener('click', function () {
      var open = links.classList.toggle('active');
      menuBtn.setAttribute('aria-expanded', open ? 'true' : 'false');
    });
    links.addEventListener('click', function (e) {
      if (e.target.closest('a')) closeMenu();
    });
    document.addEventListener('keydown', function (e) {
      if (e.key === 'Escape' && links.classList.contains('active')) {
        closeMenu();
        menuBtn.focus();
      }
    });
  }

  if (header) {
    var onScroll = function () { header.classList.toggle('is-scrolled', window.scrollY > SCROLLED_AFTER_PX); };
    window.addEventListener('scroll', onScroll, { passive: true });
    onScroll();
  }
})();
