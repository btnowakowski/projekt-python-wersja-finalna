/**
 * Skrypty strony raportu:
 *  - pobranie danych z API i renderowanie wykresów Chart.js
 *  - reakcja na zmianę motywu (jasny/ciemny)
 *  - sortowanie tabel po kliknięciu nagłówka
 *
 * URL do API jest odczytywany z atrybutu data-api-url elementu #report-data.
 */

(function () {
    var cfg = document.getElementById('report-data');
    var apiUrl = cfg ? cfg.getAttribute('data-api-url') : '';
    var charts = [];

    function themeColors() {
        var styles = getComputedStyle(document.documentElement);
        return {
            primary: styles.getPropertyValue('--primary').trim() || '#b8860b',
            muted: styles.getPropertyValue('--text-muted').trim() || '#aaa',
            grid: styles.getPropertyValue('--border').trim() || 'rgba(128,128,128,0.2)'
        };
    }

    function plnFmt(v) {
        return new Intl.NumberFormat('pl-PL', { style: 'currency', currency: 'PLN', maximumFractionDigits: 0 }).format(v);
    }

    function buildAll(data) {
        if (typeof Chart === 'undefined') return;
        var c = themeColors();
        Chart.defaults.color = c.muted;
        Chart.defaults.borderColor = c.grid;
        Chart.defaults.font.family = "'Segoe UI', system-ui, sans-serif";

        charts.push(new Chart(document.getElementById('chartTrend'), {
            type: 'line',
            data: {
                labels: data.yearly_data.map(function (r) { return r.rok; }),
                datasets: [{
                    label: 'Średnie wynagrodzenie',
                    data: data.yearly_data.map(function (r) { return r.wynagrodzenie; }),
                    borderColor: c.primary,
                    backgroundColor: c.primary + '33',
                    fill: true, tension: 0.25, pointRadius: 4
                }]
            },
            options: {
                responsive: true, maintainAspectRatio: false,
                plugins: { tooltip: { callbacks: { label: function (ctx) { return plnFmt(ctx.parsed.y); } } } },
                scales: { y: { ticks: { callback: function (v) { return plnFmt(v); } } } }
            }
        }));

        var sectorSorted = data.sector_data.slice().sort(function (a, b) { return a.wynagrodzenie - b.wynagrodzenie; });
        charts.push(new Chart(document.getElementById('chartSector'), {
            type: 'bar',
            data: {
                labels: sectorSorted.map(function (r) { return r.sektor; }),
                datasets: [{ label: 'Wynagrodzenie', data: sectorSorted.map(function (r) { return r.wynagrodzenie; }), backgroundColor: c.primary }]
            },
            options: {
                indexAxis: 'y', responsive: true, maintainAspectRatio: false,
                plugins: { legend: { display: false }, tooltip: { callbacks: { label: function (ctx) { return plnFmt(ctx.parsed.x); } } } },
                scales: { x: { ticks: { callback: function (v) { return plnFmt(v); } } } }
            }
        }));

        var voivSorted = data.voivodeship_data.slice().sort(function (a, b) { return a.wynagrodzenie - b.wynagrodzenie; });
        charts.push(new Chart(document.getElementById('chartVoiv'), {
            type: 'bar',
            data: {
                labels: voivSorted.map(function (r) { return r.wojewodztwo; }),
                datasets: [{ label: 'Wynagrodzenie', data: voivSorted.map(function (r) { return r.wynagrodzenie; }), backgroundColor: c.primary }]
            },
            options: {
                indexAxis: 'y', responsive: true, maintainAspectRatio: false,
                plugins: { legend: { display: false }, tooltip: { callbacks: { label: function (ctx) { return plnFmt(ctx.parsed.x); } } } },
                scales: { x: { ticks: { callback: function (v) { return plnFmt(v); } } } }
            }
        }));

        charts.push(new Chart(document.getElementById('chartGrowth'), {
            type: 'bar',
            data: {
                labels: data.growth_data.map(function (r) { return r.rok; }),
                datasets: [{
                    label: 'Wzrost',
                    data: data.growth_data.map(function (r) { return r.wzrost_pct; }),
                    backgroundColor: data.growth_data.map(function (r) { return r.wzrost_pct >= 0 ? '#198754' : '#dc3545'; })
                }]
            },
            options: {
                responsive: true, maintainAspectRatio: false,
                plugins: { legend: { display: false }, tooltip: { callbacks: { label: function (ctx) { return ctx.parsed.y.toFixed(2) + '%'; } } } },
                scales: { y: { ticks: { callback: function (v) { return v + '%'; } } } }
            }
        }));
    }

    function load() {
        fetch(apiUrl, { credentials: 'same-origin' })
            .then(function (r) { return r.json(); })
            .then(buildAll)
            .catch(function (e) { console.error('Nie udało się załadować danych raportu:', e); });
    }

    if (document.readyState === 'loading') {
        document.addEventListener('DOMContentLoaded', load);
    } else {
        load();
    }

    new MutationObserver(function () {
        charts.forEach(function (ch) { ch.destroy(); });
        charts = [];
        load();
    }).observe(document.documentElement, { attributes: true, attributeFilter: ['data-bs-theme'] });
})();

// Sortowanie tabel
document.querySelectorAll('table.sortable').forEach(function (table) {
    var headers = table.querySelectorAll('th[data-sort]');
    headers.forEach(function (th, idx) {
        th.setAttribute('tabindex', '0');
        th.setAttribute('role', 'button');
        function activate() {
            var current = th.getAttribute('aria-sort');
            var asc = current !== 'ascending';
            headers.forEach(function (h) { h.removeAttribute('aria-sort'); });
            th.setAttribute('aria-sort', asc ? 'ascending' : 'descending');

            var tbody = table.tBodies[0];
            var rows = Array.from(tbody.querySelectorAll('tr'));
            var type = th.getAttribute('data-sort');
            rows.sort(function (a, b) {
                var ca = a.cells[idx], cb = b.cells[idx];
                var va = ca.dataset.value !== undefined ? ca.dataset.value : ca.textContent.trim();
                var vb = cb.dataset.value !== undefined ? cb.dataset.value : cb.textContent.trim();
                if (type === 'number') {
                    return (parseFloat(va) - parseFloat(vb)) * (asc ? 1 : -1);
                }
                return va.localeCompare(vb, 'pl') * (asc ? 1 : -1);
            });
            rows.forEach(function (r) { tbody.appendChild(r); });
        }
        th.addEventListener('click', activate);
        th.addEventListener('keydown', function (e) {
            if (e.key === 'Enter' || e.key === ' ') { e.preventDefault(); activate(); }
        });
    });
});
