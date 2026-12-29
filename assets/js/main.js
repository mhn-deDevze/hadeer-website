(function () {
  "use strict";
  var body = document.body;

  // ---- mobile menu
  var menuBtn = document.querySelector(".menu-btn");
  var nav = document.getElementById("site-nav");
  var header = document.querySelector(".header");
  var desktop = window.matchMedia("(min-width: 1061px)");
  function setMenu(open) {
    if (!nav) return;
    if (open) nav.style.setProperty("--nav-top", Math.max(0, header.getBoundingClientRect().bottom) + "px");
    nav.classList.toggle("open", open);
    body.classList.toggle("menu-open", open);
    menuBtn.setAttribute("aria-expanded", open);
    menuBtn.setAttribute("aria-label", open ? "إغلاق القائمة" : "فتح القائمة");
    menuBtn.innerHTML = '<svg aria-hidden="true"><use href="#i-' + (open ? "close" : "menu") + '"/></svg>';
    if (!open) closeAll();
  }
  if (menuBtn && nav) {
    menuBtn.addEventListener("click", function () { setMenu(!nav.classList.contains("open")); });
    desktop.addEventListener("change", function (e) { if (e.matches) setMenu(false); });
  }

  // ---- services dropdown: one source of truth, the .open class
  var drops = Array.prototype.slice.call(document.querySelectorAll(".has-dropdown"));
  function setDrop(li, open) {
    li.classList.toggle("open", open);
    li.querySelector(".nav-toggle").setAttribute("aria-expanded", open);
  }
  function closeAll(except) { drops.forEach(function (li) { if (li !== except) setDrop(li, false); }); }
  drops.forEach(function (li) {
    var btn = li.querySelector(".nav-toggle"), timer, hoverAt = 0;
    btn.addEventListener("click", function (e) {
      e.stopPropagation();
      // a click that lands just after hover opened the menu should keep it open, not toggle it shut
      if (li.classList.contains("open") && Date.now() - hoverAt < 600) return;
      var open = !li.classList.contains("open");
      closeAll(li);
      setDrop(li, open);
    });
    // hover opens on desktop mouse only; a short delay stops it closing while the pointer crosses the gap
    li.addEventListener("pointerenter", function (e) {
      if (e.pointerType !== "mouse" || !desktop.matches) return;
      clearTimeout(timer); closeAll(li);
      if (!li.classList.contains("open")) { hoverAt = Date.now(); setDrop(li, true); }
    });
    li.addEventListener("pointerleave", function (e) {
      if (e.pointerType !== "mouse" || !desktop.matches) return;
      timer = setTimeout(function () { setDrop(li, false); }, 180);
    });
    // keyboard: leaving the menu with Tab closes it
    li.addEventListener("focusout", function (e) {
      if (desktop.matches && !li.contains(e.relatedTarget)) setDrop(li, false);
    });
    li.querySelector(".dropdown").addEventListener("keydown", function (e) {
      var links = Array.prototype.slice.call(li.querySelectorAll(".dropdown a")), i = links.indexOf(document.activeElement);
      if (e.key === "ArrowDown") { e.preventDefault(); links[(i + 1) % links.length].focus(); }
      if (e.key === "ArrowUp") { e.preventDefault(); links[(i - 1 + links.length) % links.length].focus(); }
    });
    btn.addEventListener("keydown", function (e) {
      if (e.key === "ArrowDown") { e.preventDefault(); setDrop(li, true); li.querySelector(".dropdown a").focus(); }
    });
  });
  document.addEventListener("click", function (e) {
    if (!e.target.closest(".has-dropdown") && desktop.matches) closeAll();
  });
  document.addEventListener("keydown", function (e) {
    if (e.key !== "Escape") return;
    var openLi = drops.filter(function (li) { return li.classList.contains("open"); })[0];
    if (openLi) { setDrop(openLi, false); openLi.querySelector(".nav-toggle").focus(); return; }
    if (nav && nav.classList.contains("open")) { setMenu(false); menuBtn.focus(); }
  });

  // ---- gallery filter
  var filterBtns = document.querySelectorAll(".filters button");
  var items = Array.prototype.slice.call(document.querySelectorAll(".gallery .item"));
  filterBtns.forEach(function (b) {
    b.addEventListener("click", function () {
      var f = b.dataset.filter;
      filterBtns.forEach(function (x) { x.setAttribute("aria-pressed", x === b); });
      items.forEach(function (it) { it.hidden = !(f === "all" || it.dataset.cat === f); });
    });
  });

  // ---- lightbox
  var dlg = document.querySelector(".lightbox");
  if (dlg && typeof dlg.showModal === "function" && items.length) {
    var lbImg = dlg.querySelector("img"), lbCap = dlg.querySelector("p"), idx = 0;
    function visible() { return items.filter(function (i) { return !i.hidden; }); }
    function show(i) {
      var list = visible(); if (!list.length) return;
      idx = (i + list.length) % list.length;
      var it = list[idx], t = it.querySelector("img");
      lbImg.src = it.dataset.full; lbImg.alt = t.alt; lbCap.textContent = t.alt;
    }
    items.forEach(function (it) {
      it.addEventListener("click", function () { show(visible().indexOf(it)); dlg.showModal(); });
    });
    dlg.querySelector(".lb-close").addEventListener("click", function () { dlg.close(); });
    dlg.querySelector(".lb-next").addEventListener("click", function () { show(idx + 1); });
    dlg.querySelector(".lb-prev").addEventListener("click", function () { show(idx - 1); });
    dlg.addEventListener("click", function (e) { if (e.target === dlg) dlg.close(); });
    dlg.addEventListener("keydown", function (e) {
      if (e.key === "ArrowLeft") show(idx + 1);
      if (e.key === "ArrowRight") show(idx - 1);
    });
  }

  // ---- opening hours (Riyadh time, UTC+3)
  var now = new Date(Date.now() + (new Date().getTimezoneOffset() + 180) * 60000);
  var row = document.querySelector('.hours tr[data-day="' + now.getDay() + '"]');
  if (row) row.classList.add("today");
  var status = document.querySelector(".status");
  if (status) {
    var h = now.getHours() + now.getMinutes() / 60, open = h >= 9 && h < 17;
    status.dataset.open = open;
    status.textContent = open ? "مفتوح الآن حتى 5 مساءً" : "مغلق الآن، نفتح الساعة 9 صباحًا";
  }

  // ---- quote form -> WhatsApp
  var form = document.getElementById("quote-form");
  if (form) {
    form.addEventListener("submit", function (e) {
      e.preventDefault();
      var ok = true;
      ["name", "service"].forEach(function (n) {
        var el = form.elements[n], field = el.closest(".field"), bad = !el.value.trim();
        field.classList.toggle("invalid", bad);
        el.setAttribute("aria-invalid", bad);
        if (bad && ok) { el.focus(); ok = false; }
      });
      if (!ok) return;
      var v = function (n) { return form.elements[n].value.trim(); };
      var lines = ["السلام عليكم، أرغب في عرض سعر.", "الاسم: " + v("name"), "الخدمة: " + v("service")];
      if (v("area")) lines.push("الحي: " + v("area"));
      if (v("size")) lines.push("المقاس التقريبي: " + v("size"));
      if (v("notes")) lines.push("تفاصيل: " + v("notes"));
      window.open("https://wa.me/966570997204?text=" + encodeURIComponent(lines.join("\n")), "_blank", "noopener");
    });
    form.addEventListener("input", function (e) {
      var f = e.target.closest(".field");
      if (f && f.classList.contains("invalid") && e.target.value.trim()) { f.classList.remove("invalid"); e.target.removeAttribute("aria-invalid"); }
    });
  }

  document.querySelectorAll("[data-year]").forEach(function (el) { el.textContent = new Date().getFullYear(); });
})();
