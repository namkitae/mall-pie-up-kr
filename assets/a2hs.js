/* 바로가기 설치 띠 배너 (A2HS) — 가치 × 파이업 MALL(mall.pie-up.kr)
   - PC: 바탕화면 바로가기 / 모바일: 홈 화면 앱 설치
   - 설정: window.A2HS_CONF = {name, short, color, t1, t2, icon, manifest}
     값이 없으면 페이지의 title·theme-color·apple-touch-icon·manifest를 그대로 사용
   - 리드젠 저장 규칙 때문에 역슬래시 문자를 쓰지 않는다 */
(function(){
  if (window.__a2hsLoaded) return; window.__a2hsLoaded = true;
  var C = window.A2HS_CONF || {};
  var d = document, w = window, ua = navigator.userAgent;
  var CRLF = String.fromCharCode(13, 10);
  var meta = function(n){ var m = d.querySelector('meta[name="' + n + '"]'); return m ? m.getAttribute('content') : ''; };
  var color = C.color || meta('theme-color') || '#b0212b';
  var name = C.name || meta('apple-mobile-web-app-title') || d.title.split('|')[0].split(' - ')[0].trim() || d.title;
  var short = C.short || meta('apple-mobile-web-app-title') || name;
  var isIOS = /iPhone|iPad|iPod/.test(ua) || (navigator.platform === 'MacIntel' && navigator.maxTouchPoints > 1);
  var isAndroid = /Android/.test(ua);
  var isMobile = isIOS || isAndroid || /Mobile/.test(ua);
  var isKakao = /KAKAOTALK/i.test(ua);
  var isSamsung = /SamsungBrowser/i.test(ua);
  var isInApp = isKakao || /NAVER|Instagram|FBAN|FBAV|Line[/]|DaumApps|everytimeApp|BAND[/]|Whale[/].*Mobile.*inapp/i.test(ua);
  var isWin = /Windows/.test(ua), isMac = /Macintosh|Mac OS X/.test(ua) && !isIOS;
  var standalone = (w.matchMedia && w.matchMedia('(display-mode: standalone)').matches) || navigator.standalone === true;

  /* 현재 주소(a2hs 파라미터 제거) */
  var cleanUrl = (function(){ var u = new URL(location.href); u.searchParams.delete('a2hs'); u.hash = ''; return u.toString(); })();
  var withFlag = (function(){ var u = new URL(cleanUrl); u.searchParams.set('a2hs', '1'); return u.toString(); })();
  var hadFlag = new URL(location.href).searchParams.get('a2hs') === '1';
  if (hadFlag && history.replaceState) { try { history.replaceState(history.state, '', cleanUrl + location.hash); } catch (e) {} }

  /* 아이콘: 페이지 아이콘이 있으면 사용, 없으면 canvas로 그림 */
  function drawIcon(size){
    var cv = d.createElement('canvas'); cv.width = cv.height = size;
    var x = cv.getContext('2d'); var r = size * 0.22;
    x.fillStyle = color; x.beginPath();
    x.moveTo(r, 0); x.lineTo(size - r, 0); x.quadraticCurveTo(size, 0, size, r); x.lineTo(size, size - r);
    x.quadraticCurveTo(size, size, size - r, size); x.lineTo(r, size); x.quadraticCurveTo(0, size, 0, size - r);
    x.lineTo(0, r); x.quadraticCurveTo(0, 0, r, 0); x.closePath(); x.fill();
    x.fillStyle = '#fff'; x.textAlign = 'center'; x.textBaseline = 'middle';
    var f = '"Pretendard Variable",Pretendard,"Apple SD Gothic Neo","Malgun Gothic","Noto Sans KR",sans-serif';
    var t1 = C.t1 || short.slice(0, 2), t2 = C.t2 || '';
    if (t2) {
      x.font = '800 ' + Math.round(size * 0.27) + 'px ' + f; x.fillText(t1, size / 2, size * 0.38);
      x.font = '700 ' + Math.round(size * 0.19) + 'px ' + f; x.fillText(t2, size / 2, size * 0.66);
    } else { x.font = '800 ' + Math.round(size * Math.min(0.34, 0.8 / Math.max(1, t1.length))) + 'px ' + f; x.fillText(t1, size / 2, size * 0.53); }
    return cv.toDataURL('image/png');
  }
  var pageIcon = C.icon || (function(){ var l = d.querySelector('link[rel="apple-touch-icon"]') || d.querySelector('link[rel="icon"]'); return l ? l.href : ''; })();
  var ico = { s: pageIcon };
  function icons(){ if (!ico.s) ico.s = drawIcon(180); return ico; }

  /* 매니페스트: 페이지에 없거나 C.manifest===true 일 때만 data URL로 등록 */
  function addHead(tag, attrs){ var e = d.createElement(tag); for (var k in attrs) e.setAttribute(k, attrs[k]); d.head.appendChild(e); return e; }
  var hasManifest = !!d.querySelector('link[rel="manifest"]');
  if (C.manifest === true || !hasManifest) {
    var i192 = C.icon192 || drawIcon(192), i512 = C.icon512 || drawIcon(512), i180 = C.icon || drawIcon(180);
    ico.s = i180;
    var man = { name: name, short_name: short, id: cleanUrl, start_url: cleanUrl, scope: location.origin + '/', display: 'standalone',
      background_color: '#ffffff', theme_color: color,
      icons: [{ src: i192, sizes: '192x192', type: 'image/png', purpose: 'any' }, { src: i512, sizes: '512x512', type: 'image/png', purpose: 'any' }] };
    Array.prototype.forEach.call(d.querySelectorAll('link[rel="manifest"]'), function(l){ l.parentNode.removeChild(l); });
    addHead('link', { rel: 'manifest', href: 'data:application/manifest+json,' + encodeURIComponent(JSON.stringify(man)) });
    if (!d.querySelector('link[rel="apple-touch-icon"]')) addHead('link', { rel: 'apple-touch-icon', href: i180 });
  }
  if (!meta('apple-mobile-web-app-capable')) addHead('meta', { name: 'apple-mobile-web-app-capable', content: 'yes' });
  if (!meta('mobile-web-app-capable')) addHead('meta', { name: 'mobile-web-app-capable', content: 'yes' });
  if (!meta('apple-mobile-web-app-title')) addHead('meta', { name: 'apple-mobile-web-app-title', content: short });
  if (!meta('theme-color')) addHead('meta', { name: 'theme-color', content: color });

  /* 설치 창 이벤트 저장 */
  var deferred = w.__a2hsDeferred || null; /* 페이지 머리에서 먼저 받아 둔 설치 창 */
  w.addEventListener('beforeinstallprompt', function(e){ e.preventDefault(); deferred = e; w.__a2hsDeferred = e; });
  w.addEventListener('appinstalled', function(){ deferred = null; hideBand(); toast(isMobile ? '앱이 설치됐어요' : '바탕화면 바로가기가 만들어졌어요'); });

  /* 스타일 */
  var css = [
    '.a2hs-band{display:flex;align-items:center;gap:12px;width:100%;box-sizing:border-box;padding:10px max(14px,env(safe-area-inset-right)) 10px max(14px,env(safe-area-inset-left));background:' + color + ';color:#fff;font:600 14px/1.4 "Pretendard Variable",Pretendard,-apple-system,"Apple SD Gothic Neo","Malgun Gothic",sans-serif;letter-spacing:-.02em;position:relative;z-index:30;text-align:left}',
    '.a2hs-band *{box-sizing:border-box}',
    '.a2hs-band .a2hs-ic{width:38px;height:38px;border-radius:10px;flex:none;background:#fff center/cover no-repeat;box-shadow:0 2px 6px rgba(0,0,0,.18)}',
    '.a2hs-band .a2hs-tx{flex:1;min-width:0;margin:0;font-size:14px;font-weight:600;color:#fff;word-break:keep-all}',
    '.a2hs-band .a2hs-tx b{font-weight:800}',
    '.a2hs-band button{font:inherit;cursor:pointer;margin:0;height:auto;min-height:0;line-height:1.2;box-shadow:none;text-transform:none;-webkit-appearance:none;appearance:none}',
    '.a2hs-band .a2hs-go{flex:none;background:#fff;color:' + color + ';border:0;border-radius:999px;padding:9px 18px;font-weight:800;font-size:14px;white-space:nowrap}',
    '.a2hs-band .a2hs-x{flex:none;background:none;border:0;color:#fff;opacity:.85;text-decoration:underline;text-underline-offset:3px;font-size:13px;padding:8px 2px;white-space:nowrap}',
    '@media(max-width:480px){.a2hs-band{gap:10px;padding-top:9px;padding-bottom:9px}.a2hs-band .a2hs-ic{width:34px;height:34px;border-radius:9px}.a2hs-band .a2hs-tx{font-size:13px}.a2hs-band .a2hs-go{padding:8px 14px;font-size:13px}}',
    '.a2hs-fixed{position:fixed;top:0;left:0;right:0;z-index:2147483500;padding-top:max(10px,env(safe-area-inset-top))}',
    '.a2hs-dim{position:fixed;top:0;right:0;bottom:0;left:0;background:rgba(0,0,0,.5);z-index:2147483600;display:flex;align-items:flex-end;justify-content:center;font:15px/1.55 "Pretendard Variable",Pretendard,-apple-system,"Apple SD Gothic Neo","Malgun Gothic",sans-serif;letter-spacing:-.02em}',
    '@media(min-width:640px){.a2hs-dim{align-items:center}}',
    '.a2hs-sh{background:#fff;color:#222;width:100%;max-width:440px;border-radius:18px 18px 0 0;padding:24px 22px max(22px,env(safe-area-inset-bottom));box-sizing:border-box;text-align:left}',
    '@media(min-width:640px){.a2hs-sh{border-radius:16px}}',
    '.a2hs-sh h3{margin:0 0 10px;display:flex;align-items:center;gap:10px;font-size:19px;font-weight:800;color:#111}',
    '.a2hs-sh h3 i{width:40px;height:40px;border-radius:10px;flex:none;background:#fff center/cover no-repeat;box-shadow:0 2px 6px rgba(0,0,0,.15)}',
    '.a2hs-sh p,.a2hs-sh ol{margin:0 0 14px;color:#444;font-size:14.5px}',
    '.a2hs-sh ol{padding-left:20px;list-style:decimal}.a2hs-sh li{margin:6px 0}',
    '.a2hs-sh .a2hs-k{display:inline-block;padding:1px 8px;border-radius:6px;background:#f1f3f6;font-weight:700;color:#222}',
    '.a2hs-sh .a2hs-row{display:flex;gap:8px}',
    '.a2hs-sh button{flex:1;height:50px;border:0;border-radius:10px;font:inherit;font-size:15.5px;font-weight:800;cursor:pointer;margin:0;line-height:1;-webkit-appearance:none;appearance:none}',
    '.a2hs-sh .a2hs-p{background:' + color + ';color:#fff}.a2hs-sh .a2hs-g{background:#f1f1f1;color:#333}',
    '.a2hs-sh .a2hs-big{height:58px;font-size:17px}',
    '.a2hs-toast{position:fixed;left:50%;bottom:max(90px,env(safe-area-inset-bottom));transform:translateX(-50%);background:#222;color:#fff;padding:12px 18px;border-radius:10px;font:14px/1.4 -apple-system,"Apple SD Gothic Neo","Malgun Gothic",sans-serif;z-index:2147483647;max-width:90vw;text-align:center}'
  ].join(CRLF);

  /* 띠 배너 */
  var KEY = 'a2hsClosed:' + location.pathname + location.search.replace('a2hs=1', '');
  function closedRecently(){ try { var t = +localStorage.getItem(KEY); return t && (Date.now() - t < 864e5); } catch (e) { return false; } }
  var band = null;
  function findBox(){
    /* 숨은 모바일 메뉴(드로어) 같은 곳에 들어가지 않도록 지정한 상자만 사용 */
    var ids = ['lpWrap', 'lr'];
    for (var i = 0; i < ids.length; i++) { var e = d.getElementById(ids[i]); if (e && isScrollBox(e)) return e; }
    return null;
  }
  function isScrollBox(e){
    var s = w.getComputedStyle(e);
    return (s.position === 'fixed' || s.position === 'absolute') && (s.overflowY === 'auto' || s.overflowY === 'scroll') && e.clientHeight >= w.innerHeight * 0.8;
  }
  function showBand(){
    if (band || standalone || closedRecently()) return;
    band = d.createElement('div'); band.className = 'a2hs-band'; band.setAttribute('role', 'region'); band.setAttribute('aria-label', isMobile ? '앱 설치' : '바탕화면 바로가기');
    band.innerHTML = '<i class="a2hs-ic" aria-hidden="true"></i><p class="a2hs-tx">' + (isMobile ? '<b>앱 설치</b>하고 홈 화면에서 바로 들어오세요' : '<b>바탕화면 바로가기</b>를 만들어 두고 바로 들어오세요') +
      '</p><button type="button" class="a2hs-go">설치</button><button type="button" class="a2hs-x">닫기</button>';
    band.querySelector('.a2hs-ic').style.backgroundImage = 'url("' + icons().s + '")';
    band.querySelector('.a2hs-go').addEventListener('click', install);
    band.querySelector('.a2hs-x').addEventListener('click', function(){ try { localStorage.setItem(KEY, String(Date.now())); } catch (e) {} hideBand(); });
    var box = findBox();
    if (box) box.insertBefore(band, box.firstChild);
    else if (C.fixed) { band.classList.add('a2hs-fixed'); d.body.appendChild(band); }
    else { d.body.insertBefore(band, d.body.firstChild); setupFixed(); }
  }
  /* 화면에 고정된 상단 메뉴가 있으면 띠 아래로 내렸다가, 스크롤로 띠가 올라가면 다시 맨 위에 붙임 */
  var fixedHeads = [];
  function syncFixed(){ var t = band && band.parentNode ? Math.max(0, Math.round(band.getBoundingClientRect().bottom)) : 0;
    for (var i = 0; i < fixedHeads.length; i++) fixedHeads[i].style.top = t + 'px'; }
  function setupFixed(){
    var kids = d.body.children;
    for (var i = 0; i < kids.length; i++) { var e = kids[i]; if (e === band) continue;
      var s = w.getComputedStyle(e), r = e.getBoundingClientRect();
      if (s.position === 'fixed' && parseFloat(s.top) === 0 && r.top < 5 && r.width >= w.innerWidth * 0.6 && r.height > 0 && r.height < 200) fixedHeads.push(e); }
    if (!fixedHeads.length) return;
    syncFixed(); w.addEventListener('scroll', syncFixed, { passive: true }); w.addEventListener('resize', syncFixed);
  }
  function hideBand(){ if (band && band.parentNode) band.parentNode.removeChild(band); syncFixed(); }

  /* 안내 창 */
  var dim = null;
  function closeSheet(){ if (dim && dim.parentNode) dim.parentNode.removeChild(dim); dim = null; }
  function sheet(html){
    closeSheet();
    dim = d.createElement('div'); dim.className = 'a2hs-dim'; dim.setAttribute('role', 'dialog'); dim.setAttribute('aria-modal', 'true');
    dim.innerHTML = '<div class="a2hs-sh"><h3><i></i>' + (isMobile ? '앱 설치' : '바탕화면 바로가기') + '</h3>' + html + '</div>';
    dim.querySelector('h3 i').style.backgroundImage = 'url("' + icons().s + '")';
    dim.addEventListener('click', function(e){ if (e.target === dim || (e.target.closest && e.target.closest('[data-a2hs-close]'))) closeSheet(); });
    d.body.appendChild(dim);
    var b = dim.querySelector('button'); if (b) b.focus();
    return dim;
  }
  var okBtn = '<div class="a2hs-row"><button type="button" class="a2hs-p" data-a2hs-close>확인했어요</button></div>';
  function toast(t){ var e = d.createElement('div'); e.className = 'a2hs-toast'; e.setAttribute('role', 'status'); e.textContent = t; d.body.appendChild(e); setTimeout(function(){ if (e.parentNode) e.parentNode.removeChild(e); }, 3200); }

  /* PC 바로가기 파일 */
  function download(fileName, text, type){
    var blob = new Blob([text], { type: type }); var a = d.createElement('a');
    a.href = URL.createObjectURL(blob); a.download = fileName; d.body.appendChild(a); a.click();
    setTimeout(function(){ URL.revokeObjectURL(a.href); if (a.parentNode) a.parentNode.removeChild(a); }, 1500);
  }
  function safeName(){ return (short || name || '바로가기').replace(/[<>:"/|?*]/g, '').trim() || '바로가기'; }
  function pcShortcut(){
    if (isMac) {
      var x = '<?xml version="1.0" encoding="UTF-8"?>' + CRLF + '<!DOCTYPE plist PUBLIC "-//Apple//DTD PLIST 1.0//EN" "http://www.apple.com/DTDs/PropertyList-1.0.dtd">' + CRLF +
        '<plist version="1.0"><dict><key>URL</key><string>' + cleanUrl.replace(/&/g, '&amp;') + '</string></dict></plist>' + CRLF;
      download(safeName() + '.webloc', x, 'application/x-apple-plist');
    } else {
      var u = '[InternetShortcut]' + CRLF + 'URL=' + cleanUrl + CRLF + (ico.s && ico.s.indexOf('http') === 0 ? 'IconFile=' + ico.s + CRLF + 'IconIndex=0' + CRLF : '');
      download(safeName() + '.url', u, 'application/octet-stream');
    }
    sheet('<p>바로가기 파일(<b>' + safeName() + (isMac ? '.webloc' : '.url') + '</b>)을 내려받았어요.</p><ol><li>브라우저의 <span class="a2hs-k">다운로드</span> 폴더를 여세요.</li><li>파일을 <b>바탕화면으로 옮기세요</b>. 더블클릭하면 바로 열려요.</li></ol>' + okBtn);
  }

  /* PC 크롬·엣지: 브라우저가 설치를 허락할 때까지 기다렸다가 버튼 한 번으로 설치 */
  function pcReady(){
    var s = sheet('<p>설치 준비가 끝났어요. 아래 버튼을 누르면 바탕화면에 <b>' + safeName() + '</b> 아이콘이 생겨요.</p><div class="a2hs-row"><button type="button" class="a2hs-p a2hs-big">바탕화면에 설치</button></div>');
    s.querySelector('.a2hs-big').addEventListener('click', function(){ closeSheet(); install(); });
  }
  function pcWait(){
    var s = sheet('<p>설치를 준비하고 있어요. 잠시만 기다려 주세요…</p><p style="font-size:13px;color:#888">처음 방문하면 브라우저가 설치를 허락하기까지 최대 30초쯤 걸릴 수 있어요. 그동안 페이지를 둘러보셔도 돼요.</p><div class="a2hs-row"><button type="button" class="a2hs-g" data-a2hs-close>닫기</button></div>');
    var done = false;
    function ready(){ if (done) return; done = true; clearTimeout(t); if (dim) pcReady(); else { showBand(); if (band) { var g = band.querySelector('.a2hs-go'); if (g) g.textContent = '지금 설치'; } } }
    w.addEventListener('beforeinstallprompt', function(){ setTimeout(ready, 0); }, { once: true });
    var t = setTimeout(function(){ if (done) return; done = true; if (!dim) return;
      sheet('<p>이미 설치돼 있으면 주소창 오른쪽 <span class="a2hs-k">앱에서 열기</span>를 누르면 돼요.</p><p>아직 설치 전이라면 아래 둘 중 하나로 설치해 주세요.</p><ol><li>주소창 오른쪽의 <span class="a2hs-k">앱 설치 ⊕</span> 아이콘을 누르고 <span class="a2hs-k">설치</span>를 누르세요.</li><li>또는 오른쪽 위 <span class="a2hs-k">메뉴 ⋮</span> → <span class="a2hs-k">전송, 저장, 공유</span> → <span class="a2hs-k">페이지를 앱으로 설치</span>를 누르세요.</li></ol><div class="a2hs-row"><button type="button" class="a2hs-g a2hs-file">바로가기 파일 받기</button><button type="button" class="a2hs-p" data-a2hs-close>확인</button></div>');
      dim.querySelector('.a2hs-file').addEventListener('click', function(){ closeSheet(); pcShortcut(); });
    }, 30000);
  }

  /* 설치 버튼 */
  function waitPrompt(ms){ return new Promise(function(res){ if (deferred) return res(deferred); var t = setTimeout(function(){ res(null); }, ms);
    w.addEventListener('beforeinstallprompt', function(){ clearTimeout(t); res(deferred); }, { once: true }); }); }
  function install(e){
    if (e && e.preventDefault) e.preventDefault();
    if (standalone) { toast('이미 바로가기로 열려 있어요'); return; }
    // 1. 설치 창
    if (deferred) { var ev = deferred; ev.prompt(); ev.userChoice.then(function(r){ deferred = null; if (r && r.outcome === 'accepted') hideBand(); }, function(){}); return; }
    // 2. 카카오톡
    if (isKakao) { location.href = 'kakaotalk://web/openExternal?url=' + encodeURIComponent(withFlag); return; }
    // 3. 그 밖의 앱 안 브라우저(안드로이드) → 크롬
    if (isInApp && isAndroid) { location.href = 'intent://' + withFlag.replace(location.protocol + '//', '') + '#Intent;scheme=https;package=com.android.chrome;end'; return; }
    // 4. 아이폰
    if (isIOS) {
      var share = '<span class="a2hs-k">공유 □↑</span>';
      sheet((isInApp ? '<p>앱 안 브라우저에서는 추가할 수 없어요. 오른쪽 아래 메뉴에서 <b>Safari로 열기</b>를 누른 뒤 아래대로 해 주세요.</p>' : '<p>iPhone은 애플 정책상 사이트가 직접 설치할 수 없어서, Safari에서 두 번만 눌러 주세요.</p>') +
        '<ol><li>화면 아래 ' + share + ' 버튼을 누르세요.</li><li><span class="a2hs-k">홈 화면에 추가</span>를 누르세요.</li><li>오른쪽 위 <span class="a2hs-k">추가</span>를 누르면 끝!</li></ol>' + okBtn);
      return;
    }
    // 5. 삼성 인터넷
    if (isSamsung) { waitPrompt(1500).then(function(ev){ if (ev) return install();
      sheet('<ol><li>화면 아래 <span class="a2hs-k">메뉴 ≡</span>를 누르세요.</li><li><span class="a2hs-k">현재 페이지 추가</span>를 누르세요.</li><li><span class="a2hs-k">홈 화면</span>을 고르면 끝!</li></ol>' + okBtn); }); return; }
    // 6. 그 밖의 안드로이드
    if (isAndroid) { waitPrompt(1500).then(function(ev){ if (ev) return install();
      sheet('<ol><li>오른쪽 위 <span class="a2hs-k">메뉴 ⋮</span>를 누르세요.</li><li><span class="a2hs-k">홈 화면에 추가</span> 또는 <span class="a2hs-k">앱 설치</span>를 누르세요.</li><li><span class="a2hs-k">추가</span>를 누르면 끝!</li></ol>' + okBtn); }); return; }
    // 7. PC 크롬·엣지: 설치 창이 준비되면 버튼 한 번으로 바탕화면 설치
    if ('BeforeInstallPromptEvent' in w || 'onbeforeinstallprompt' in w) { pcWait(); return; }
    // 8. 그 밖의 PC 브라우저(파이어폭스·사파리 등): 바로가기 파일
    pcShortcut();
  }
  w.A2HS = { install: install, show: showBand };

  /* 기존 [바탕화면 설치] 버튼들도 이 설치 방식으로 연결(기존 처리보다 먼저 받음) */
  w.addEventListener('click', function(e){
    var t = e.target && e.target.closest && e.target.closest('[data-install],[data-a2hs]');
    if (!t) return; e.preventDefault(); e.stopPropagation(); install();
  }, true);

  /* 서비스워커 등록 (설치 창이 바로 뜨도록) */
  if (C.sw && 'serviceWorker' in navigator) { try { navigator.serviceWorker.register(C.sw, { scope: '/' }).catch(function(){}); } catch (e) {} }

  /* 이미 설치된 기기면 띠를 숨김 */
  function checkInstalled(){ try { if (navigator.getInstalledRelatedApps) navigator.getInstalledRelatedApps().then(function(a){ if (a && a.length) { standalone = true; hideBand(); } }, function(){}); } catch (e) {} }

  function init(){
    var st = d.createElement('style'); st.id = 'a2hs-style'; st.textContent = css; d.head.appendChild(st);
    showBand(); checkInstalled();
    if (hadFlag && !standalone) {
      var s = sheet('<p>아래 버튼을 누르면 ' + (isMobile ? '홈 화면' : '바탕화면') + '에 바로가기가 추가돼요.</p><div class="a2hs-row"><button type="button" class="a2hs-p a2hs-big">설치</button></div>');
      s.querySelector('.a2hs-big').addEventListener('click', function(){ closeSheet(); install(); });
    }
  }
  if (d.readyState === 'loading') d.addEventListener('DOMContentLoaded', init); else init();
})();
