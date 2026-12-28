(function () {
  // Mobile menu
  var btn = document.querySelector('.menu-btn');
  var links = document.getElementById('nav-links');
  if (btn && links) {
    btn.addEventListener('click', function () {
      var open = links.classList.toggle('open');
      btn.setAttribute('aria-expanded', open);
      btn.setAttribute('aria-label', open ? 'إغلاق القائمة' : 'فتح القائمة');
    });
    links.addEventListener('click', function (e) {
      if (e.target.closest('a')) { links.classList.remove('open'); btn.setAttribute('aria-expanded', 'false'); }
    });
  }

  // Gallery lightbox
  var dlg = document.querySelector('.lightbox');
  if (dlg && dlg.showModal) {
    var img = dlg.querySelector('img'), cap = dlg.querySelector('p');
    document.querySelectorAll('.gallery button').forEach(function (b) {
      b.addEventListener('click', function () {
        var t = b.querySelector('img');
        img.src = b.dataset.full; img.alt = t.alt; cap.textContent = t.alt;
        dlg.showModal();
      });
    });
    dlg.querySelector('.close').addEventListener('click', function () { dlg.close(); });
    dlg.addEventListener('click', function (e) { if (e.target === dlg) dlg.close(); });
  }

  // Today's hours and open/closed, in Riyadh time (UTC+3)
  var now = new Date(Date.now() + (new Date().getTimezoneOffset() + 180) * 60000);
  var row = document.querySelector('.hours tr[data-day="' + now.getDay() + '"]');
  if (row) row.classList.add('today');
  var status = document.querySelector('.open-now');
  if (status) {
    var h = now.getHours() + now.getMinutes() / 60;
    var open = h >= 9 && h < 17;
    status.dataset.open = open;
    status.textContent = open ? 'مفتوح الآن حتى 5 مساءً' : 'مغلق الآن، نفتح الساعة 9 صباحًا';
  }

  var y = document.getElementById('year');
  if (y) y.textContent = new Date().getFullYear();
})();
