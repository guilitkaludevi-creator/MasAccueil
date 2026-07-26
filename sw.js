// ============================================================
// MAS Accueil — Service Worker v3
// Stratégie : Cache-first pour les assets, Network-first pour l'API
// ============================================================

const CACHE_NAME = 'mas-accueil-v3';
const OFFLINE_URL = '/index.html';

// Assets à mettre en cache immédiatement à l'installation
const PRECACHE_ASSETS = [
  './index.html',
  './manifest.json',
  './icons/icon-192.png',
  './icons/icon-512.png',
  // Google Fonts (seront mis en cache au premier accès)
];

// Patterns d'URL à toujours récupérer depuis le réseau (Firebase, APIs)
const NETWORK_ONLY_PATTERNS = [
  'firebaseio.com',
  'firestore.googleapis.com',
  'firebase.googleapis.com',
  'firebasestorage.googleapis.com',
  'identitytoolkit.googleapis.com',
  'googleapis.com/identitytoolkit',
  'cloudfunctions.net',
];

// Patterns à mettre en cache (fonts, CDN statiques)
const CACHEABLE_PATTERNS = [
  'fonts.googleapis.com',
  'fonts.gstatic.com',
  'api.qrserver.com',
  'picsum.photos',
  'www.gstatic.com/firebasejs',
];

// ============================================================
// INSTALL — Pre-cache des assets critiques
// ============================================================
self.addEventListener('install', event => {
  console.log('[SW] Installing MAS Accueil v3...');
  event.waitUntil(
    caches.open(CACHE_NAME)
      .then(cache => {
        console.log('[SW] Pre-caching assets...');
        return cache.addAll(PRECACHE_ASSETS).catch(err => {
          console.warn('[SW] Pre-cache partial failure (non-critical):', err);
        });
      })
      .then(() => self.skipWaiting())
  );
});

// ============================================================
// ACTIVATE — Nettoyer les vieux caches
// ============================================================
self.addEventListener('activate', event => {
  console.log('[SW] Activating...');
  event.waitUntil(
    caches.keys().then(cacheNames => {
      return Promise.all(
        cacheNames
          .filter(name => name !== CACHE_NAME)
          .map(name => {
            console.log('[SW] Deleting old cache:', name);
            return caches.delete(name);
          })
      );
    }).then(() => self.clients.claim())
  );
});

// ============================================================
// FETCH — Stratégie intelligente selon le type de requête
// ============================================================
self.addEventListener('fetch', event => {
  const { request } = event;
  const url = new URL(request.url);

  // Ignorer les requêtes non-GET
  if (request.method !== 'GET') return;

  // Ignorer les requêtes chrome-extension et autres
  if (!url.protocol.startsWith('http')) return;

  // === NETWORK ONLY : Firebase & APIs temps réel ===
  if (NETWORK_ONLY_PATTERNS.some(pattern => url.href.includes(pattern))) {
    return; // Laisser passer sans interception
  }

  // === CACHE FIRST : Fonts Google, CDNs, assets statiques ===
  if (CACHEABLE_PATTERNS.some(pattern => url.href.includes(pattern))) {
    event.respondWith(cacheFirstStrategy(request));
    return;
  }

  // === STALE WHILE REVALIDATE : HTML principal et assets locaux ===
  if (url.origin === self.location.origin) {
    event.respondWith(staleWhileRevalidateStrategy(request));
    return;
  }

  // Par défaut : réseau avec fallback cache
  event.respondWith(networkWithCacheFallback(request));
});

// ============================================================
// STRATÉGIES DE CACHE
// ============================================================

/**
 * Cache First : Vérifie le cache avant le réseau.
 * Idéal pour les polices et les ressources CDN immuables.
 */
async function cacheFirstStrategy(request) {
  const cached = await caches.match(request);
  if (cached) return cached;

  try {
    const networkResponse = await fetch(request);
    if (networkResponse && networkResponse.ok) {
      const cache = await caches.open(CACHE_NAME);
      cache.put(request, networkResponse.clone());
    }
    return networkResponse;
  } catch {
    return new Response('Resource unavailable offline', { status: 503 });
  }
}

/**
 * Stale While Revalidate : Retourne le cache immédiatement,
 * puis met à jour le cache en arrière-plan.
 * Idéal pour le HTML principal.
 */
async function staleWhileRevalidateStrategy(request) {
  const cache = await caches.open(CACHE_NAME);
  const cached = await cache.match(request);

  const fetchPromise = fetch(request).then(response => {
    if (response && response.ok) {
      cache.put(request, response.clone());
    }
    return response;
  }).catch(() => null);

  return cached || fetchPromise || offlineFallback();
}

/**
 * Network With Cache Fallback : Essaie le réseau, utilise le cache si échec.
 */
async function networkWithCacheFallback(request) {
  try {
    const response = await fetch(request);
    if (response && response.ok) {
      const cache = await caches.open(CACHE_NAME);
      cache.put(request, response.clone());
    }
    return response;
  } catch {
    const cached = await caches.match(request);
    return cached || offlineFallback();
  }
}

/**
 * Page de fallback offline
 */
async function offlineFallback() {
  const cached = await caches.match(OFFLINE_URL);
  if (cached) return cached;
  return new Response(
    `<!DOCTYPE html>
    <html lang="fr">
    <head>
      <meta charset="UTF-8">
      <meta name="viewport" content="width=device-width, initial-scale=1.0">
      <title>MAS Accueil — Hors ligne</title>
      <style>
        body { font-family: -apple-system, BlinkMacSystemFont, sans-serif; background: #07080f; color: #F5F7FF;
          display: flex; align-items: center; justify-content: center; min-height: 100vh; margin: 0; text-align: center; padding: 20px; }
        .ico { font-size: 64px; margin-bottom: 20px; }
        h1 { font-size: 24px; margin-bottom: 10px; }
        p { color: rgba(245,247,255,.6); font-size: 14px; line-height: 1.6; }
        button { margin-top: 24px; padding: 14px 28px; background: linear-gradient(135deg, #5B8BFF, #8B6EFF);
          border: none; border-radius: 12px; color: white; font-size: 15px; font-weight: 600; cursor: pointer; }
      </style>
    </head>
    <body>
      <div>
        <div class="ico">📡</div>
        <h1>Vous êtes hors ligne</h1>
        <p>MAS Accueil nécessite une connexion internet pour<br>accéder aux données en temps réel.</p>
        <button onclick="location.reload()">↻ Réessayer</button>
      </div>
    </body>
    </html>`,
    { headers: { 'Content-Type': 'text/html; charset=utf-8' }, status: 200 }
  );
}

// ============================================================
// PUSH NOTIFICATIONS (prêt pour l'avenir)
// ============================================================
self.addEventListener('push', event => {
  if (!event.data) return;
  try {
    const data = event.data.json();
    event.waitUntil(
      self.registration.showNotification(data.title || 'MAS Accueil', {
        body: data.body || '',
        icon: './icons/icon-192.png',
        badge: './icons/icon-72.png',
        vibrate: [100, 50, 100],
        data: { url: data.url || '/' },
        actions: data.actions || []
      })
    );
  } catch {}
});

self.addEventListener('notificationclick', event => {
  event.notification.close();
  const url = event.notification.data?.url || '/';
  event.waitUntil(
    clients.matchAll({ type: 'window', includeUncontrolled: true }).then(clientList => {
      for (const client of clientList) {
        if (client.url === url && 'focus' in client) return client.focus();
      }
      if (clients.openWindow) return clients.openWindow(url);
    })
  );
});

// ============================================================
// MESSAGE : Forcer la mise à jour
// ============================================================
self.addEventListener('message', event => {
  if (event.data && event.data.type === 'SKIP_WAITING') {
    self.skipWaiting();
  }
  if (event.data && event.data.type === 'CLEAR_CACHE') {
    caches.delete(CACHE_NAME).then(() => {
      event.ports[0]?.postMessage({ cleared: true });
    });
  }
});
