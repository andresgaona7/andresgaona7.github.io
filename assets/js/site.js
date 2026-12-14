(function () {
  var body = document.body;
  var menuToggle = document.querySelector('[data-menu-toggle]');
  var menu = document.querySelector('[data-site-menu]');

  function setTheme(theme) {
    var next = theme === 'dark' ? 'dark' : 'light';
    body.setAttribute('theme', next);
    if (window.localStorage) window.localStorage.setItem('theme', next);
  }

  document.querySelectorAll('[data-theme-switch]').forEach(function (switcher) {
    switcher.addEventListener('click', function () {
      setTheme(body.getAttribute('theme') === 'dark' ? 'light' : 'dark');
    });
  });

  if (menuToggle && menu) {
    menuToggle.addEventListener('click', function () {
      var open = menuToggle.getAttribute('aria-expanded') === 'true';
      menuToggle.setAttribute('aria-expanded', open ? 'false' : 'true');
      menuToggle.setAttribute('aria-label', open ? 'Open navigation' : 'Close navigation');
      menu.classList.toggle('is-open', !open);
    });

    menu.addEventListener('click', function (event) {
      if (!event.target.closest('a')) return;
      menuToggle.setAttribute('aria-expanded', 'false');
      menuToggle.setAttribute('aria-label', 'Open navigation');
      menu.classList.remove('is-open');
    });
  }
}());
