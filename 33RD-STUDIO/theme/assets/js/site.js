/* 33RD — minimal behaviour. No tracking, no animation libraries. */
(function () {
    var header = document.querySelector('.site-header');
    var toggle = document.querySelector('.nav-toggle');
    if (header && toggle) {
        toggle.addEventListener('click', function () {
            var open = header.classList.toggle('nav-open');
            toggle.setAttribute('aria-expanded', open ? 'true' : 'false');
            toggle.querySelector('.nav-toggle__label').textContent = open ? 'Close' : 'Menu';
        });
        document.addEventListener('keydown', function (e) {
            if (e.key === 'Escape' && header.classList.contains('nav-open')) {
                header.classList.remove('nav-open');
                toggle.setAttribute('aria-expanded', 'false');
                toggle.querySelector('.nav-toggle__label').textContent = 'Menu';
                toggle.focus();
            }
        });
    }

    /* The hero film plays only when the visitor has not asked for reduced motion. */
    var video = document.querySelector('[data-hero-video]');
    if (video) {
        var reduce = window.matchMedia('(prefers-reduced-motion: reduce)');
        var apply = function () {
            if (reduce.matches) { video.pause(); video.removeAttribute('autoplay'); }
            else { var p = video.play(); if (p && p.catch) { p.catch(function () {}); } }
        };
        apply();
        if (reduce.addEventListener) { reduce.addEventListener('change', apply); }
    }

    /* Wide tables in articles scroll inside their own box instead of the page. */
    document.querySelectorAll('.gh-content > table').forEach(function (t) {
        var w = document.createElement('div'); w.className = 'table-scroll';
        t.parentNode.insertBefore(w, t); w.appendChild(t);
    });
})();
