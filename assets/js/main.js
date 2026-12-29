(function () {
  "use strict";
  var body = document.body;

  // ---- mobile menu
  var menuBtn = document.querySelector(".menu-btn");
  var nav = document.getElementById("site-nav");
  function setMenu(open) {
    nav.classList.toggle("open", open);
    body.classList.toggle("menu-open", open);
    menuBtn.setAttribute("aria-expanded", open);
    menuBtn.setAttribute("aria-label", open ? "إغلاق القائمة" : "فتح القائمة");
    menuBtn.innerHTML = '<svg aria-hidden="true"><use href="#i-' + (open ? "close" : "menu") + '"/></svg>';
  }
  if (menuBtn && nav) {
    menuBtn.addEventListener("click", function () { setMenu(!nav.classList.contains("open")); });
  }

  // ---- services dropdown (click for touch + keyboard; hover handled in CSS)
  document.querySelectorAll(".has-dropdown").forEach(function (li) {
    var btn = li.querySelector(".nav-toggle");
    btn.addEventListener("click", function (e) {
      e.stopPropagation();
      var open = !li.classList.contains("open");
      li.classList.toggle("open", open);
      btn.setAttribute("aria-expanded", open);
    });
  });
  document.addEventListener("click", function (e) {
    document.querySelectorAll(".has-dropdown.open").forEach(function (li) {
      if (!li.contains(e.target) && !(nav && nav.classList.contains("open"))) {
        li.classList.remove("open");
        li.querySelector(".nav-toggle").setAttribute("aria-expanded", "false");
      }
    });
  });
  document.addEventListener("keydown", function (e) {
    if (e.key !== "Escape") return;
    if (nav && nav.classList.contains("open")) { setMenu(false); menuBtn.focus(); }
    document.querySelectorAll(".has-dropdown.open").forEach(function (li) {
      li.classList.remove("open");
      li.querySelector(".nav-toggle").setAttribute("aria-expanded", "false");
    });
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
