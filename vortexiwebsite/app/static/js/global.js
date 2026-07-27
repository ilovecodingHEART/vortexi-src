/* ==========================================================================
   global.js — site-wide behaviour: sidebar, active nav, currency formatting,
   session heartbeat.
   ========================================================================== */

(function () {
  "use strict";

  /* ---- Sidebar toggle ------------------------------------------------ */
  function initSidebar() {
    var toggleBtns = document.querySelectorAll(".toggle-sidebar");
    var sidebar = document.querySelector(".sidebar");
    if (!sidebar) return;

    toggleBtns.forEach(function (btn) {
      btn.addEventListener("click", function (e) {
        e.stopPropagation();
        sidebar.classList.toggle("show");
      });
    });

    // Tap outside to dismiss on mobile.
    document.addEventListener("click", function (e) {
      if (
        window.innerWidth <= 992 &&
        sidebar.classList.contains("show") &&
        !sidebar.contains(e.target) &&
        !Array.prototype.some.call(toggleBtns, function (btn) {
          return btn.contains(e.target);
        })
      ) {
        sidebar.classList.remove("show");
      }
    });

    // Escape closes it too.
    document.addEventListener("keydown", function (e) {
      if (e.key === "Escape") sidebar.classList.remove("show");
    });
  }

  /* ---- Highlight the current page in the sidebar --------------------- */
  function initActiveNav() {
    var links = document.querySelectorAll(".sidebar-nav .nav-link");
    if (!links.length) return;

    var path = window.location.pathname.replace(/\/+$/, "") || "/";
    var best = null;
    var bestLen = -1;

    links.forEach(function (link) {
      var href = link.getAttribute("href");
      if (!href || href.charAt(0) !== "/") return; // skip external links
      var target = href.replace(/\/+$/, "") || "/";

      // Exact match wins; otherwise take the longest prefix match so
      // /games/123 highlights /games.
      var match =
        target === path || (target !== "/" && path.indexOf(target + "/") === 0);

      if (match && target.length > bestLen) {
        best = link;
        bestLen = target.length;
      }
    });

    if (best) best.classList.add("active");
  }

  /* ---- Abbreviate the navbar currency counters ----------------------- */
  function abbreviateNumber(value) {
    var n = parseInt(value, 10);
    if (isNaN(n)) return value;
    if (n >= 1e9) return (n / 1e9).toFixed(1).replace(/\.0$/, "") + "B";
    if (n >= 1e6) return (n / 1e6).toFixed(1).replace(/\.0$/, "") + "M";
    if (n >= 1e3) return (n / 1e3).toFixed(1).replace(/\.0$/, "") + "K";
    return n.toString();
  }

  function initCurrency() {
    ["robux-amount", "tix-amount"].forEach(function (id) {
      var el = document.getElementById(id);
      if (!el) return;
      var raw = el.textContent.trim();
      // Keep the exact figure available on hover.
      el.setAttribute("title", raw);
      el.textContent = abbreviateNumber(raw);
    });
  }

  /* ---- Reparent purchase modal so it isn't clipped ------------------- */
  function initModal() {
    var modal = document.getElementById("purchaseModal");
    if (modal && modal.parentNode !== document.body) {
      document.body.appendChild(modal);
    }
  }

  /* ---- Session heartbeat --------------------------------------------- */
  // Reloads the page if the session dies, so a logged-out user doesn't sit
  // on a stale authenticated view.
  function heartbeat() {
    fetch("/v1/heartbeat")
      .then(function (response) {
        return response.json();
      })
      .then(function (data) {
        if (data.success !== "true") location.reload();
      })
      .catch(function () {
        /* Network blip — don't reload, just wait for the next tick. */
      });
  }

  document.addEventListener("DOMContentLoaded", function () {
    initSidebar();
    initActiveNav();
    initCurrency();
    initModal();

    heartbeat();
    setInterval(heartbeat, 15000);
  });
})();
