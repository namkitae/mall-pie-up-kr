/* 가치 × 파이업 MALL 앱 설치용 서비스워커 — 캐시하지 않고 네트워크로 그대로 전달 */
self.addEventListener('install', function(){ self.skipWaiting(); });
self.addEventListener('activate', function(e){ e.waitUntil(self.clients.claim()); });
self.addEventListener('fetch', function(e){ if (e.request.mode === 'navigate') e.respondWith(fetch(e.request)); });
