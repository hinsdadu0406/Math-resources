(function () {
  var reduce = window.matchMedia('(prefers-reduced-motion: reduce)');

  var intro = document.querySelector('.intro');
  if (intro) {
    var started = false;
    var clearIntro = function () { if (intro.parentNode) intro.remove(); };
    if (reduce.matches) { clearIntro(); }
    else {
      var start = function () {
        if (started) return;
        started = true;
        intro.classList.add('play');
        setTimeout(clearIntro, 1125);
      };
      var img = intro.querySelector('img');
      if (img && img.complete && img.naturalWidth) start();
      else if (img) {
        img.addEventListener('load', start, { once: true });
        img.addEventListener('error', start, { once: true });
      } else start();
      setTimeout(start, 3000);
    }
  }
})();
