(function () {
  "use strict";

  const ROOT = document.body.dataset.root || "./";
  const CURRENT_SLUG = document.body.dataset.slug || "home";
  const ENTRIES = Array.isArray(window.WIKI_INDEX) ? window.WIKI_INDEX : [];
  const CATEGORY_ORDER = ["Lab Log", "Concept", "Architecture", "Tooling"];

  function escapeHtml(text) {
    return String(text)
      .replace(/&/g, "&amp;")
      .replace(/</g, "&lt;")
      .replace(/>/g, "&gt;")
      .replace(/"/g, "&quot;")
      .replace(/'/g, "&#39;");
  }

  function renderSidebar() {
    const nav = document.getElementById("wiki-sidebar-nav");
    if (!nav) return;

    const homeActive = CURRENT_SLUG === "home" ? " is-active" : "";
    let html =
      '<div class="sidebar-group">' +
      '<h2 class="sidebar-group-title">Start Here</h2>' +
      '<ul class="sidebar-list">' +
      '<li><a class="sidebar-link' +
      homeActive +
      '" href="' +
      escapeHtml(ROOT + "index.html") +
      '">Louness 首頁總覽</a></li>' +
      "</ul>" +
      "</div>";

    const byCategory = new Map();
    CATEGORY_ORDER.forEach((cat) => byCategory.set(cat, []));
    ENTRIES.forEach((entry) => {
      const cat = CATEGORY_ORDER.includes(entry.category) ? entry.category : "Other";
      if (!byCategory.has(cat)) byCategory.set(cat, []);
      byCategory.get(cat).push(entry);
    });

    byCategory.forEach((items, category) => {
      if (!items.length) return;
      html += '<div class="sidebar-group">';
      html += '<h2 class="sidebar-group-title">' + escapeHtml(category) + "</h2>";
      html += '<ul class="sidebar-list">';
      items.forEach((entry) => {
        const active = entry.slug === CURRENT_SLUG ? " is-active" : "";
        html +=
          '<li><a class="sidebar-link' +
          active +
          '" href="' +
          escapeHtml(ROOT + entry.path) +
          '">' +
          escapeHtml(entry.title) +
          "</a></li>";
      });
      html += "</ul></div>";
    });

    nav.innerHTML = html;
  }

  function initMobileSidebar() {
    const toggle = document.getElementById("sidebar-toggle");
    const sidebar = document.getElementById("wiki-sidebar");
    const backdrop = document.getElementById("sidebar-backdrop");
    if (!toggle || !sidebar || !backdrop) return;

    function setOpen(open) {
      sidebar.classList.toggle("is-open", open);
      backdrop.hidden = !open;
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    }

    toggle.addEventListener("click", () => {
      setOpen(!sidebar.classList.contains("is-open"));
    });

    backdrop.addEventListener("click", () => setOpen(false));
    document.addEventListener("keydown", (event) => {
      if (event.key === "Escape") setOpen(false);
    });
  }

  function initSearch() {
    const input = document.getElementById("wiki-search-input");
    const resultsBox = document.getElementById("wiki-search-results");
    if (!input || !resultsBox) return;

    function closeResults() {
      resultsBox.hidden = true;
      resultsBox.innerHTML = "";
    }

    function runSearch(query) {
      const q = query.trim().toLowerCase();
      if (!q) {
        closeResults();
        return;
      }

      const matches = ENTRIES.filter((entry) => {
        const haystack = [
          entry.title,
          entry.summary,
          entry.category,
          entry.slug,
          Array.isArray(entry.tags) ? entry.tags.join(" ") : ""
        ]
          .join(" ")
          .toLowerCase();
        return haystack.includes(q);
      });

      if (!matches.length) {
        resultsBox.innerHTML = '<div class="search-empty">找不到符合「' + escapeHtml(query) + "」的條目</div>";
        resultsBox.hidden = false;
        return;
      }

      resultsBox.innerHTML = matches
        .map((entry) => {
          return (
            '<a class="search-result-item" href="' +
            escapeHtml(ROOT + entry.path) +
            '">' +
            '<div class="search-result-title">' +
            escapeHtml(entry.title) +
            "</div>" +
            '<div class="search-result-meta">' +
            escapeHtml(entry.category + " ・ " + entry.phase + " ・ " + entry.date) +
            "</div>" +
            "</a>"
          );
        })
        .join("");
      resultsBox.hidden = false;
    }

    input.addEventListener("input", () => runSearch(input.value));
    input.addEventListener("focus", () => {
      if (input.value.trim()) runSearch(input.value);
    });

    document.addEventListener("click", (event) => {
      if (!resultsBox.contains(event.target) && event.target !== input) {
        closeResults();
      }
    });

    document.addEventListener("keydown", (event) => {
      const tag = document.activeElement ? document.activeElement.tagName : "";
      const isTyping = tag === "INPUT" || tag === "TEXTAREA";
      if ((event.key === "/" && !isTyping) || ((event.ctrlKey || event.metaKey) && event.key.toLowerCase() === "k")) {
        event.preventDefault();
        input.focus();
      } else if (event.key === "Escape") {
        closeResults();
        input.blur();
      }
    });
  }

  function initHomeFilter() {
    const buttons = document.querySelectorAll(".filter-btn[data-filter]");
    const cards = document.querySelectorAll(".entry-card[data-category]");
    const countLabel = document.getElementById("visible-entry-count");
    if (!buttons.length || !cards.length) return;

    function applyFilter(category) {
      let visible = 0;
      cards.forEach((card) => {
        const show = category === "ALL" || card.dataset.category === category;
        card.hidden = !show;
        if (show) visible += 1;
      });
      if (countLabel) {
        countLabel.textContent = "顯示 " + visible + " / " + cards.length + " 篇條目";
      }
    }

    buttons.forEach((btn) => {
      btn.addEventListener("click", () => {
        buttons.forEach((other) => other.classList.remove("is-active"));
        btn.classList.add("is-active");
        applyFilter(btn.dataset.filter || "ALL");
      });
    });

    applyFilter("ALL");
  }

  function initToc() {
    const article = document.querySelector("article.wiki-article");
    const tocList = document.getElementById("wiki-toc-list");
    if (!article || !tocList) return;

    const headings = Array.from(article.querySelectorAll("h2, h3")).filter(
      (el) => !el.closest("#wiki-backlinks")
    );
    if (!headings.length) return;

    const tocLinks = [];
    headings.forEach((heading, idx) => {
      if (!heading.id) {
        heading.id = "section-" + (idx + 1);
      }
      const link = document.createElement("a");
      link.href = "#" + heading.id;
      link.textContent = heading.textContent;
      link.className = "toc-link" + (heading.tagName === "H3" ? " is-sub" : "");
      tocList.appendChild(link);
      tocLinks.push({ id: heading.id, el: link });
    });

    if ("IntersectionObserver" in window && tocLinks.length) {
      const linkMap = new Map(tocLinks.map((item) => [item.id, item.el]));
      const observer = new IntersectionObserver(
        (entries) => {
          entries.forEach((entry) => {
            if (entry.isIntersecting) {
              tocLinks.forEach((item) => item.el.classList.remove("is-active"));
              const activeLink = linkMap.get(entry.target.id);
              if (activeLink) activeLink.classList.add("is-active");
            }
          });
        },
        { rootMargin: "-72px 0px -70% 0px", threshold: 0.05 }
      );
      headings.forEach((h) => observer.observe(h));
    }
  }

  function renderBacklinks() {
    const container = document.getElementById("wiki-backlinks");
    if (!container || CURRENT_SLUG === "home") return;

    const entryMap = new Map(ENTRIES.map((e) => [e.slug, e]));
    const current = entryMap.get(CURRENT_SLUG);

    const incoming = ENTRIES.filter(
      (entry) =>
        entry.slug !== CURRENT_SLUG &&
        Array.isArray(entry.links) &&
        entry.links.includes(CURRENT_SLUG)
    );

    const outgoing =
      current && Array.isArray(current.links)
        ? current.links.map((slug) => entryMap.get(slug)).filter(Boolean)
        : [];

    function renderList(items, emptyText) {
      if (!items.length) {
        return '<p class="backlinks-empty">' + escapeHtml(emptyText) + "</p>";
      }
      return (
        '<ul class="backlinks-list">' +
        items
          .map(
            (item) =>
              '<li><a class="wiki-link" href="' +
              escapeHtml(ROOT + item.path) +
              '">' +
              escapeHtml(item.title) +
              "</a></li>"
          )
          .join("") +
        "</ul>"
      );
    }

    container.innerHTML =
      '<h2 class="backlinks-heading">雙向知識連結（Knowledge Links）</h2>' +
      '<div class="backlinks-columns">' +
      '<div class="backlinks-box">' +
      '<div class="backlinks-box-title">連入此頁（Backlinks）</div>' +
      renderList(incoming, "目前尚無其他條目連入此頁。") +
      "</div>" +
      '<div class="backlinks-box">' +
      '<div class="backlinks-box-title">延伸連結（Outgoing Links）</div>' +
      renderList(outgoing, "此頁尚未設定延伸條目連結。") +
      "</div>" +
      "</div>";
  }

  document.addEventListener("DOMContentLoaded", () => {
    renderSidebar();
    initMobileSidebar();
    initSearch();
    initHomeFilter();
    initToc();
    renderBacklinks();
  });
})();
