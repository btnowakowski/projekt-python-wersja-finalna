/**
 * Skrypty bazowe:
 *  - auto-zamykanie komunikatów flash typu success/info
 *  - przełącznik motywu jasny/ciemny (z synchronizacją preferencji systemu)
 */

// Auto-dismiss komunikatów typu success/info po 5s (z poszanowaniem reduce-motion)
window.addEventListener('load', function () {
    var prefersReduce = window.matchMedia('(prefers-reduced-motion: reduce)').matches;
    document.querySelectorAll('.js-auto-dismiss').forEach(function (el) {
        var cat = el.getAttribute('data-category');
        if (cat !== 'success' && cat !== 'info') return;
        setTimeout(function () {
            if (window.bootstrap && bootstrap.Alert) {
                bootstrap.Alert.getOrCreateInstance(el).close();
            } else {
                el.remove();
            }
        }, prefersReduce ? 8000 : 5000);
    });
});

// Przełącznik motywu jasny/ciemny
(function () {
    var btn = document.getElementById('themeToggle');
    if (!btn) return;
    var root = document.documentElement;

    function syncAria() {
        var isLight = root.getAttribute('data-bs-theme') === 'light';
        btn.setAttribute('aria-pressed', String(isLight));
        btn.setAttribute('title',
            isLight ? 'Przełącz na motyw ciemny' : 'Przełącz na motyw jasny');
    }
    syncAria();

    btn.addEventListener('click', function () {
        var current = root.getAttribute('data-bs-theme') || 'dark';
        var next = current === 'dark' ? 'light' : 'dark';
        root.setAttribute('data-bs-theme', next);
        try { localStorage.setItem('theme', next); } catch (e) { /* ignoruj */ }
        syncAria();
    });

    // Reaguj na zmianę preferencji systemu, jeśli użytkownik nie wybrał ręcznie
    var mq = window.matchMedia('(prefers-color-scheme: light)');
    if (mq.addEventListener) {
        mq.addEventListener('change', function (e) {
            if (localStorage.getItem('theme')) return;
            root.setAttribute('data-bs-theme', e.matches ? 'light' : 'dark');
            syncAria();
        });
    }
})();
