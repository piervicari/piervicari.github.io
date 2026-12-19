// Tabs, mobile menu and reveal-on-scroll.
(function () {
  // Tabs
  document.querySelectorAll("[data-tabs]").forEach(function (root) {
    var buttons = root.querySelectorAll('[role="tab"]');
    var panels = root.querySelectorAll('[role="tabpanel"]');
    buttons.forEach(function (btn, i) {
      btn.addEventListener("click", function () {
        buttons.forEach(function (b) { b.setAttribute("aria-selected", "false"); b.tabIndex = -1; });
        panels.forEach(function (p) { p.hidden = true; });
        btn.setAttribute("aria-selected", "true");
        btn.tabIndex = 0;
        panels[i].hidden = false;
      });
      btn.addEventListener("keydown", function (e) {
        var dir = (e.key === "ArrowDown" || e.key === "ArrowRight") ? 1 : (e.key === "ArrowUp" || e.key === "ArrowLeft") ? -1 : 0;
        if (!dir) return;
        e.preventDefault();
        var next = buttons[(i + dir + buttons.length) % buttons.length];
        next.click(); next.focus();
      });
    });
  });

  // Mobile menu
  var toggle = document.querySelector(".menu-toggle");
  var links = document.querySelector(".nav-links");
  if (toggle && links) {
    toggle.addEventListener("click", function () {
      var open = links.classList.toggle("open");
      toggle.setAttribute("aria-expanded", open ? "true" : "false");
    });
  }



  // Close the mobile menu after picking a section
  if (links) links.querySelectorAll("a").forEach(function (a) {
    a.addEventListener("click", function () {
      links.classList.remove("open");
      if (toggle) toggle.setAttribute("aria-expanded", "false");
    });
  });

  // Highlight the section in view (Home page only)
  var navItems = document.querySelectorAll('.nav-links a[href^="#"]');
  if (navItems.length) {
    var sections = [];
    navItems.forEach(function (a) {
      var s = document.getElementById(a.dataset.section);
      if (s) sections.push({ el: s, link: a });
    });
    var spyUpdate = function () {
      var line = window.innerHeight * 0.35, current = sections[0];
      sections.forEach(function (s) { if (s.el.getBoundingClientRect().top <= line) current = s; });
      if (window.innerHeight + window.scrollY >= document.documentElement.scrollHeight - 2) current = sections[sections.length - 1];
      navItems.forEach(function (a) { a.classList.toggle("active", a === current.link); });
    };
    window.addEventListener("scroll", spyUpdate, { passive: true });
    spyUpdate();
  }

  // Scale HTML mock-ups so they fit inside their card, centred, like a screenshot
  function fitMocks() {
    document.querySelectorAll(".visual .shot.is-mock").forEach(function (shot) {
      var box = shot.parentElement;
      var narrow = window.innerWidth <= 760;
      var s = Math.min(box.clientWidth * (narrow ? .86 : .74) / shot.offsetWidth,
                       box.clientHeight * (narrow ? .78 : .80) / shot.offsetHeight);
      shot.style.setProperty("--s", s.toFixed(3));
    });
  }
  fitMocks();
  window.addEventListener("resize", fitMocks);
  window.addEventListener("load", fitMocks);
  if ("ResizeObserver" in window) {
    var ro = new ResizeObserver(fitMocks);
    document.querySelectorAll(".visual").forEach(function (v) { ro.observe(v); });
  }
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(fitMocks);

  // Reveal on scroll
  var items = document.querySelectorAll(".reveal");
  if (!("IntersectionObserver" in window)) {
    items.forEach(function (el) { el.classList.add("in"); });
    return;
  }
  var io = new IntersectionObserver(function (entries) {
    entries.forEach(function (entry) {
      if (entry.isIntersecting) { entry.target.classList.add("in"); io.unobserve(entry.target); }
    });
  }, { threshold: 0.12, rootMargin: "0px 0px -40px 0px" });
  items.forEach(function (el) { io.observe(el); });
})();
