(function () {
  var $ = function (s, r) { return (r || document).querySelector(s); };
  var $$ = function (s, r) { return Array.prototype.slice.call((r || document).querySelectorAll(s)); };

  // 모바일 메뉴
  var hd = $(".hd"), mb = $(".mb");
  if (mb) mb.addEventListener("click", function () { hd.classList.toggle("open"); });

  // 메가메뉴: 하위 메뉴가 겹치지 않게 칸 너비를 맞춤(흰 바탕 높이는 build.py가 가장 긴 목록 기준으로 지정)
  function megaFit() {
    var gnb = $(".gnb"); if (!gnb) return;
    var lis = $$(".gnb>ul>li");
    if (window.innerWidth <= 1000) { lis.forEach(function (li) { li.style.minWidth = ""; }); return; }
    var GAP = 40;
    lis.forEach(function (li) {
      var ul = $("ul", li); if (!ul) return;
      li.style.minWidth = "";
      ul.style.visibility = "hidden"; ul.style.display = "block";
      var need = ul.offsetWidth + 24 + GAP;                 // 왼쪽 여백 24px + 다음 칸까지 띄울 간격
      ul.style.display = ""; ul.style.visibility = "";
      if (need > li.offsetWidth) li.style.minWidth = need + "px";
    });
  }
  megaFit();
  window.addEventListener("resize", megaFit);
  if (document.fonts && document.fonts.ready) document.fonts.ready.then(megaFit);

  // 히어로 슬라이더
  var hero = $(".hero");
  if (hero) {
    var sl = $$(".sl", hero), dots = $(".dots", hero), i = 0, t = null, play = true;
    sl.forEach(function (_, k) {
      var b = document.createElement("button");
      b.setAttribute("aria-label", (k + 1) + "번째 슬라이드");
      b.addEventListener("click", function () { go(k); reset(); });
      dots.appendChild(b);
    });
    function go(k) {
      sl[i].classList.remove("on"); dots.children[i].classList.remove("on");
      i = (k + sl.length) % sl.length;
      sl[i].classList.add("on"); dots.children[i].classList.add("on");
      var im = $("img", sl[i]); if (im) im.loading = "eager";
    }
    function reset() { clearInterval(t); if (play) t = setInterval(function () { go(i + 1); }, 5000); }
    dots.children[0].classList.add("on");
    $(".ar.l", hero).addEventListener("click", function () { go(i - 1); reset(); });
    $(".ar.r", hero).addEventListener("click", function () { go(i + 1); reset(); });
    var pz = $(".pz", hero);
    pz.addEventListener("click", function () {
      play = !play; pz.textContent = play ? "Ⅱ" : "▶";
      pz.setAttribute("aria-label", play ? "자동 넘김 멈춤" : "자동 넘김 재생"); reset();
    });
    reset();
  }

  // 라인 캐러셀
  $$(".crs").forEach(function (c) {
    var trk = $(".trk", c);
    $(".ca.l", c).addEventListener("click", function () { trk.scrollBy({ left: -trk.clientWidth, behavior: "smooth" }); });
    $(".ca.r", c).addEventListener("click", function () {
      if (trk.scrollLeft + trk.clientWidth >= trk.scrollWidth - 4) trk.scrollTo({ left: 0, behavior: "smooth" });
      else trk.scrollBy({ left: trk.clientWidth, behavior: "smooth" });
    });
  });

  // 제품 목록: 탭·찾기·검색·정렬
  var list = $("#plist");
  if (list) {
    var q = new URLSearchParams(location.search);
    var f = { line: q.get("line") || "", kind: q.get("kind") || "", step: q.get("step") || "", q: (q.get("q") || "").toLowerCase().trim(), nw: q.get("new") === "1" };
    var cards = $$(".card", list), cnt = $(".cnt b"), empty = $(".empty");
    var sel = function (n, v) { var s = $('.finder select[name="' + n + '"]'); if (s && v) s.value = v; };
    sel("line", f.line); sel("kind", f.kind); sel("step", f.step);
    var si = $(".sch input"); if (si && f.q) si.value = f.q;
    function apply() {
      var n = 0;
      cards.forEach(function (c) {
        var ok = (!f.line || c.dataset.line === f.line) && (!f.kind || c.dataset.kind === f.kind) &&
          (!f.step || c.dataset.step === f.step) && (!f.q || c.dataset.q.indexOf(f.q) > -1) && (!f.nw || c.dataset.new === "1");
        c.hidden = !ok; if (ok) n++;
      });
      cnt.textContent = n; empty.hidden = n > 0;
      $$(".ptab button").forEach(function (b) { b.classList.toggle("on", b.dataset.f === f.line); });
    }
    $$(".ptab button").forEach(function (b) {
      b.addEventListener("click", function () { f.line = b.dataset.f; sel("line", f.line || ""); if (!f.line) $('.finder select[name="line"]').value = ""; apply(); });
    });
    var num = function (c, k) { var s = $(".pr b", c).textContent.replace(/[^0-9]/g, ""); return +s; };
    $(".sort").addEventListener("change", function (e) {
      var v = e.target.value, arr = cards.slice();
      arr.sort(function (a, b) {
        if (v === "low") return num(a) - num(b);
        if (v === "high") return num(b) - num(a);
        if (v === "rate") return (parseFloat(($(".st", b).textContent.match(/★ ([\d.]+)/) || [0, 0])[1]) - parseFloat(($(".st", a).textContent.match(/★ ([\d.]+)/) || [0, 0])[1]));
        return cards.indexOf(a) - cards.indexOf(b);
      });
      arr.forEach(function (c) { list.appendChild(c); });
    });
    apply();
  }

  // 후기 필터
  $$(".rvf button").forEach(function (b) {
    b.addEventListener("click", function () {
      $$(".rvf button").forEach(function (x) { x.classList.toggle("on", x === b); });
      $$(".wall li").forEach(function (li) { li.hidden = !!b.dataset.f && li.dataset.line !== b.dataset.f; });
    });
  });

  // 상세 탭 표시·상세이미지 더보기
  var nav = $(".tabs>nav");
  if (nav) {
    var links = $$("a", nav), secs = links.map(function (a) { return $(a.getAttribute("href")); });
    window.addEventListener("scroll", function () {
      var y = window.scrollY + 80, cur = 0;
      secs.forEach(function (s, k) { if (s && s.offsetTop <= y) cur = k; });
      links.forEach(function (a, k) { a.classList.toggle("on", k === cur); });
    }, { passive: true });
    var cuts = $(".cuts");
    if (cuts && cuts.children.length > 1) {
      var mbtn = document.createElement("button");
      mbtn.className = "more"; mbtn.textContent = "상세정보 더보기";
      mbtn.addEventListener("click", function () { var o = cuts.classList.toggle("open"); mbtn.textContent = o ? "상세정보 접기" : "상세정보 더보기"; });
      cuts.after(mbtn);
    }
  }

  // 푸터 드롭다운
  $$(".dd button").forEach(function (b) { b.addEventListener("click", function () { b.parentNode.classList.toggle("open"); }); });

  // 맨 위로
  var top = $(".top");
  window.addEventListener("scroll", function () { top.classList.toggle("show", window.scrollY > 500); }, { passive: true });
  top.addEventListener("click", function (e) { e.preventDefault(); window.scrollTo({ top: 0, behavior: "smooth" }); });

  // 공식몰 마지막 확인 시각(1시간마다 갱신되는 status.json)
  fetch("/status.json", { cache: "no-store" }).then(function (r) { return r.ok ? r.json() : null; }).then(function (s) {
    if (s && s.checked) $$(".chk").forEach(function (e) { e.textContent = s.checked; });
  }).catch(function () {});

  // 영상: 화면에 보일 때만 재생
  $$("video[autoplay]").forEach(function (v) {
    if (!("IntersectionObserver" in window)) return;
    new IntersectionObserver(function (es) { es.forEach(function (e) { if (e.isIntersecting) { v.preload = "auto"; v.play().catch(function () {}); } else v.pause(); }); }).observe(v);
  });
})();
