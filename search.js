(function () {
  var index = null;
  var loading = null;
  var activeType = 'All';
  var activeDifficulty = '';

  function loadIndex() {
    if (loading) return loading;
    loading = fetch('/search-index.json')
      .then(function (r) { return r.json(); })
      .then(function (data) { index = data; return data; })
      .catch(function () { index = []; return []; });
    return loading;
  }

  function normalize(s) {
    if (Array.isArray(s)) return s.map(normalize).join(' ');
    return String(s || '').toLowerCase().trim();
  }

  function score(item, term, terms) {
    var title = normalize(item.title);
    var desc = normalize(item.desc);
    var rest = [item.type, item.category, item.slug, item.difficulty].map(normalize).join(' ');
    var haystack = title + ' ' + desc + ' ' + rest;
    for (var i = 0; i < terms.length; i++) {
      if (haystack.indexOf(terms[i]) === -1) return -1;
    }
    var points = 0;
    if (title === term) points += 100;
    else if (title.indexOf(term) === 0) points += 60;
    else if (title.indexOf(term) !== -1) points += 40;
    terms.forEach(function (t) {
      if (title.indexOf(t) !== -1) points += 12;
      if (normalize(item.slug).indexOf(t) !== -1) points += 6;
      if (desc.indexOf(t) !== -1) points += 3;
      if (rest.indexOf(t) !== -1) points += 1;
    });
    if (item.type === 'Lesson') points += 4;
    if (item.type === 'Tool') points += 2;
    return points;
  }

  function search(q, limit, useFilters) {
    var term = normalize(q);
    if (!term || !index) return [];
    var terms = term.split(/\s+/).filter(Boolean);
    return index
      .filter(function (item) {
        if (!useFilters) return true;
        if (activeType !== 'All' && item.type !== activeType) return false;
        if (activeDifficulty && normalize(item.difficulty).indexOf(normalize(activeDifficulty)) === -1) return false;
        return true;
      })
      .map(function (item) { return { item: item, points: score(item, term, terms) }; })
      .filter(function (row) { return row.points >= 0; })
      .sort(function (a, b) { return b.points - a.points || a.item.title.localeCompare(b.item.title); })
      .slice(0, limit || 8)
      .map(function (row) { return row.item; });
  }

  function snippet(text, max) {
    if (!text) return '';
    var clean = text.replace(/\s+/g, ' ').trim();
    return clean.length <= max ? clean : clean.substring(0, max - 1).trim() + '…';
  }

  function esc(text) {
    var d = document.createElement('div');
    d.textContent = text || '';
    return d.innerHTML;
  }

  function renderResults(container, results, showCount) {
    if (!container) return;
    if (!results.length) {
      container.innerHTML = '<p class="meta">No results found. Try another word, or clear the filters.</p>';
      container.hidden = false;
      return;
    }
    var head = showCount ? '<p class="meta">' + results.length + ' result' + (results.length === 1 ? '' : 's') + (activeType !== 'All' ? ' in ' + esc(activeType) + 's' : '') + (activeDifficulty ? ' · ' + esc(activeDifficulty) : '') + '</p>' : '';
    container.innerHTML = head + results.map(function (item) {
      var cat = item.category && item.category !== item.type ? '<span class="search-result-cat">' + esc(item.category) + '</span>' : '';
      var level = item.difficulty ? '<span class="search-result-cat">' + esc(item.difficulty) + '</span>' : '';
      return '<a class="search-result-item" href="' + esc(item.href) + '">' +
        '<span class="search-result-head">' +
        '<span class="search-result-type">' + esc(item.type) + '</span>' + cat + level +
        '</span>' +
        '<strong class="search-result-title">' + esc(item.title) + '</strong>' +
        (item.desc ? '<span class="search-result-desc">' + esc(snippet(item.desc, 120)) + '</span>' : '') +
        '</a>';
    }).join('');
    container.hidden = false;
  }

  function setupLiveSearch(input, resultsEl, useFilters) {
    if (!input || !resultsEl) return null;
    var timer;
    function run() {
      loadIndex().then(function () {
        renderResults(resultsEl, search(input.value, useFilters ? 30 : 6, useFilters), useFilters);
      });
    }
    input.addEventListener('input', function () {
      clearTimeout(timer);
      timer = setTimeout(run, 200);
    });
    if (useFilters) {
      document.querySelectorAll('[data-search-type]').forEach(function (btn) {
        btn.addEventListener('click', function () {
          activeType = btn.getAttribute('data-search-type');
          document.querySelectorAll('[data-search-type]').forEach(function (b) {
            b.setAttribute('aria-pressed', b === btn ? 'true' : 'false');
            b.classList.toggle('btn-primary', b === btn);
          });
          run();
        });
      });
      var level = document.getElementById('search-difficulty');
      if (level) {
        level.addEventListener('change', function () {
          activeDifficulty = level.value;
          run();
        });
      }
    }
    return run;
  }

  document.addEventListener('DOMContentLoaded', function () {
    setupLiveSearch(document.getElementById('global-search'), document.getElementById('search-results-live'), false);
    var pageInput = document.getElementById('search-page-input');
    var pageResults = document.getElementById('search-page-results');
    if (pageInput && pageResults) {
      var run = setupLiveSearch(pageInput, pageResults, true);
      var params = new URLSearchParams(window.location.search);
      var q = params.get('q');
      var type = params.get('type');
      if (type) {
        var btn = document.querySelector('[data-search-type="' + type + '"]');
        if (btn) btn.click();
      }
      if (q) {
        pageInput.value = q;
        if (run) run();
      }
    }
  });
})();
