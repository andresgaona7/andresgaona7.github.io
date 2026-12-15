(function () {
  function initCarousel(carousel) {
    var track = carousel.querySelector('[data-carousel-track]');
    var slides = Array.prototype.slice.call(carousel.querySelectorAll('[data-carousel-slide]'));
    var dots = Array.prototype.slice.call(carousel.querySelectorAll('[data-carousel-dot]'));
    var previous = carousel.querySelector('[data-carousel-prev]');
    var next = carousel.querySelector('[data-carousel-next]');
    var currentLabel = carousel.querySelector('[data-carousel-current]');
    var current = 0;
    var pointerStart = null;

    if (!track || slides.length < 2) return;

    function show(index) {
      current = (index + slides.length) % slides.length;
      track.style.transform = 'translate3d(-' + (current * 100) + '%, 0, 0)';
      if (currentLabel) currentLabel.textContent = String(current + 1).padStart(2, '0');

      slides.forEach(function (slide, slideIndex) {
        var active = slideIndex === current;
        slide.setAttribute('aria-hidden', active ? 'false' : 'true');
        if (active) slide.removeAttribute('inert');
        else slide.setAttribute('inert', '');
      });

      dots.forEach(function (dot, dotIndex) {
        if (dotIndex === current) dot.setAttribute('aria-current', 'true');
        else dot.removeAttribute('aria-current');
      });
    }

    previous.addEventListener('click', function () { show(current - 1); });
    next.addEventListener('click', function () { show(current + 1); });
    dots.forEach(function (dot, index) {
      dot.addEventListener('click', function () { show(index); });
    });

    carousel.addEventListener('keydown', function (event) {
      if (event.key === 'ArrowLeft') show(current - 1);
      if (event.key === 'ArrowRight') show(current + 1);
    });

    carousel.addEventListener('pointerdown', function (event) {
      pointerStart = event.clientX;
    });
    carousel.addEventListener('pointerup', function (event) {
      if (pointerStart === null) return;
      var distance = event.clientX - pointerStart;
      pointerStart = null;
      if (Math.abs(distance) < 50) return;
      show(current + (distance < 0 ? 1 : -1));
    });
    carousel.addEventListener('pointercancel', function () { pointerStart = null; });

    show(0);
  }

  function init() {
    document.querySelectorAll('[data-project-carousel]').forEach(initCarousel);
  }

  if (document.readyState === 'loading') document.addEventListener('DOMContentLoaded', init);
  else init();
})();
