/* Be cool — grid rendering from data/designs.json */
(function () {
  var root = (document.body && document.body.dataset.root) || "";
  var state = { designs: [], niche: "", q: "", sort: "newest" };

  function esc(s) {
    return String(s).replace(/[&<>"]/g, function (c) {
      return { "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c];
    });
  }

  function priceLabel(d) {
    var cur = d.currency === "USD" ? "$" : "";
    return "from " + cur + Number(d.price_from).toFixed(2);
  }

  function chip(d) {
    if (d.links && d.links.spreadshop) return '<span class="chip ss">Be cool</span>';
    return '<span class="chip rb">Redbubble</span>';
  }

  function buyUrl(d) {
    return (d.links && (d.links.redbubble || d.links.spreadshop)) || "#";
  }

  function card(d) {
    var url = buyUrl(d);
    var img = root + d.image;
    return '<article class="card">' +
      '<a class="card-media" href="' + esc(url) + '" target="_blank" rel="noopener">' +
        '<img loading="lazy" src="' + esc(img) + '" alt="' + esc(d.title) + ' — ' + esc(d.niche) + ' design">' +
        '<span class="go">↗</span>' +
      '</a>' +
      '<a class="card-title" href="' + esc(url) + '" target="_blank" rel="noopener">' + esc(d.title) + '</a>' +
      '<div class="card-meta">' +
        '<span class="m-left">' + chip(d) + '<span class="niche">' + esc(d.niche) + '</span></span>' +
        '<span class="m-right">' + priceLabel(d) +
          '<a class="details" href="' + root + 'design/' + esc(d.slug) + '.html">Details</a></span>' +
      '</div>' +
    '</article>';
  }

  function apply(list) {
    var out = list.slice();
    if (state.q) {
      var q = state.q.toLowerCase();
      out = out.filter(function (d) {
        return (d.title + " " + d.niche + " " + (d.hook || "")).toLowerCase().indexOf(q) > -1;
      });
    }
    if (state.niche) out = out.filter(function (d) { return d.niche_slug === state.niche; });
    if (state.sort === "az") out.sort(function (a, b) { return a.title.localeCompare(b.title); });
    return out;
  }

  function renderGrid(target, list) {
    if (!target) return;
    if (!list.length) {
      target.innerHTML = '<p class="empty">No designs match that. Try another word or category.</p>';
      return;
    }
    target.innerHTML = list.map(card).join("");
  }

  function renderCounts() {
    var total = state.designs.length;
    document.querySelectorAll("[data-total]").forEach(function (el) { el.textContent = total; });
    var niches = {};
    state.designs.forEach(function (d) { niches[d.niche] = (niches[d.niche] || 0) + 1; });
    var labels = {};
    state.designs.forEach(function (d) { labels[d.niche] = d.niche_slug; });
    document.querySelectorAll("[data-nichecount]").forEach(function (el) { el.textContent = Object.keys(niches).length; });
    document.querySelectorAll("[data-niches]").forEach(function (el) {
      var html = '<a class="pill' + (state.niche ? "" : " on") + '" href="' + root + 'shop/">All</a>';
      var names = Object.keys(niches).sort(function (a, b) { return niches[b] - niches[a] || a.localeCompare(b); });
      names.slice(0, 8).sort().forEach(function (n) {
        html += '<a class="pill' + (state.niche === labels[n] ? " on" : "") + '" href="' + root + 'shop/?n=' + labels[n] + '">' +
          esc(n) + '<span class="count">' + niches[n] + '</span></a>';
      });
      el.innerHTML = html;
    });
    document.querySelectorAll("[data-sidelist]").forEach(function (el) {
      var html = '<li><a class="' + (state.niche ? "" : "on") + '" href="' + root + 'shop/">All designs <span class="n">' + total + '</span></a></li>';
      var names = Object.keys(niches).sort(function (a, b) { return niches[b] - niches[a] || a.localeCompare(b); });
      names.slice(0, 8).sort().forEach(function (n) {
        html += '<li><a class="' + (state.niche === labels[n] ? "on" : "") + '" href="' + root + 'shop/?n=' + labels[n] + '">' +
          esc(n) + ' <span class="n">' + niches[n] + '</span></a></li>';
      });
      el.innerHTML = html;
    });
  }

  function wire() {
    var search = document.querySelector("[data-search]");
    if (search) {
      search.addEventListener("input", function () {
        state.q = search.value.trim();
        paint();
      });
    }
    var sort = document.querySelector("[data-sort]");
    if (sort) {
      sort.addEventListener("change", function () {
        state.sort = sort.value;
        paint();
      });
    }
  }

  function paint() {
    var list = apply(state.designs);
    renderGrid(document.querySelector("[data-grid]"), list);
    var c = document.querySelector("[data-count]");
    if (c) c.textContent = list.length + (list.length === 1 ? " design" : " designs");
  }

  function init() {
    var body = document.body;
    state.niche = body.dataset.niche || new URLSearchParams(location.search).get("n") || "";
    fetch(root + "data/designs.json", { cache: "no-store" })
      .then(function (r) { return r.json(); })
      .then(function (data) {
        state.designs = (data.designs || []).slice().reverse(); // newest first
        if (body.dataset.limit) state.designs = state.designs.slice(0, Number(body.dataset.limit));
        renderCounts();
        paint();
        wire();
      })
      .catch(function () {
        var g = document.querySelector("[data-grid]");
        if (g) g.innerHTML = '<p class="empty">Designs could not load. Please refresh.</p>';
      });
  }

  if (document.readyState === "loading") {
    document.addEventListener("DOMContentLoaded", init);
  } else {
    init();
  }
})();
