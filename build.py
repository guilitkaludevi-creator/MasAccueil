import os
import re

src_file = r"C:\Users\g.kalusevi\Downloads\index.html"
dest_dir = r"C:\Users\g.kalusevi\.gemini\antigravity\scratch\mas-accueil"
dest_file = os.path.join(dest_dir, "index.html")

os.makedirs(dest_dir, exist_ok=True)

with open(src_file, 'r', encoding='utf-8') as f:
    content = f.read()

# 1. HEAD META TAGS
content = content.replace(
    '<meta name="viewport" content="width=device-width, initial-scale=1.0, viewport-fit=cover">',
    '<meta name="viewport" content="width=device-width, initial-scale=1.0, maximum-scale=1.0, user-scalable=no, viewport-fit=cover, interactive-widget=resizes-content">'
)

# 2. ADD MANIFEST LINK - replace old apple-touch-icon with new one + manifest
content = re.sub(r'<link rel="apple-touch-icon"[^>]+>\n?', '', content)
manifest_links = '<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">\n<link rel="manifest" href="manifest.json">\n<link rel="apple-touch-icon" href="icons/icon-192.png">'
content = content.replace('<meta name="apple-mobile-web-app-status-bar-style" content="black-translucent">', manifest_links)

# 3. FIX .btn DUPLICATE CSS - match the actual doubled block
btn_old_match = re.search(r'\.btn\{display:block;width:100%.*?\.btn-row \.btn\{flex:1\}', content, re.DOTALL)
if btn_old_match:
    clean_btn_css = """.btn{display:block;width:100%;padding:14px 20px;border-radius:var(--r2);border:none;
  font-size:15px;font-weight:600;cursor:pointer;transition:all .25s var(--ease);
  font-family:inherit;color:#fff;letter-spacing:-.2px;position:relative;overflow:hidden;isolation:isolate}
.btn::before{content:'';position:absolute;inset:0;background:linear-gradient(180deg,rgba(255,255,255,.18) 0%,transparent 55%);pointer-events:none;z-index:0}
.btn::after{content:'';position:absolute;top:0;left:-100%;width:100%;height:100%;background:linear-gradient(90deg,transparent,rgba(255,255,255,.25),transparent);transition:left .6s var(--ease);pointer-events:none;z-index:0}
.btn>*{position:relative;z-index:1}
.btn:hover::after{left:100%}
.btn:hover{transform:translateY(-1px)}
.btn:active{transform:translateY(1px) scale(.98)}
.btn-p{background:linear-gradient(135deg,#5B8BFF 0%,#8B6EFF 60%,#B57FFF 100%);box-shadow:0 6px 28px rgba(91,139,255,.5),0 1px 0 rgba(255,255,255,.2) inset}
.btn-p:hover{box-shadow:0 10px 40px rgba(139,110,255,.65),0 1px 0 rgba(255,255,255,.25) inset}
.btn-s{background:linear-gradient(135deg,#34D399 0%,#10B981 100%);box-shadow:0 6px 28px rgba(52,211,153,.5),0 1px 0 rgba(255,255,255,.2) inset}
.btn-d{background:linear-gradient(135deg,#FF4757 0%,#DC2626 100%);box-shadow:0 6px 28px rgba(255,71,87,.5),0 1px 0 rgba(255,255,255,.2) inset}
.btn-w{background:linear-gradient(135deg,#FFB020 0%,#F472B6 100%);box-shadow:0 6px 28px rgba(255,176,32,.5),0 1px 0 rgba(255,255,255,.2) inset}
.btn-g{background:var(--g2);border:1px solid var(--gb2);color:var(--t1);backdrop-filter:var(--blur-sm);-webkit-backdrop-filter:var(--blur-sm)}
.btn-g:hover{background:var(--g3);border-color:var(--gb3)}
.btn-sm{padding:10px 18px;font-size:13px;width:auto;display:inline-block}
.btn-row{display:flex;gap:10px}
.btn-row .btn{flex:1}"""
    content = content[:btn_old_match.start()] + clean_btn_css + content[btn_old_match.end():]
    print("Fix 3: .btn CSS deduplicated")
else:
    print("Fix 3: .btn pattern not found, skipping")

# 4. FIX TOAST ANIMATION CSS
toast_css_old = re.search(r'\.toast\{position:fixed;top:74px;left:50%.*?\.toast\.show\{display:flex;transform:translateX\(-50%\) translateY\(0\) translateZ\(0\);opacity:1\}', content, re.DOTALL)
if toast_css_old:
    clean_toast_css = """.toast{position:fixed;top:74px;left:50%;transform:translateX(-50%) translateY(-20px) translateZ(0);z-index:1000;
  background:rgba(20,22,36,.95);backdrop-filter:var(--blur);-webkit-backdrop-filter:var(--blur);
  border:1px solid var(--gb2);padding:14px 18px;border-radius:var(--r3);display:flex;gap:12px;
  align-items:center;box-shadow:0 16px 48px rgba(0,0,0,.7);width:min(92%,400px);
  opacity:0;visibility:hidden;pointer-events:none;
  transition:opacity .35s cubic-bezier(.4,0,.2,1),transform .4s var(--spring),visibility 0s linear .4s;
  will-change:transform,opacity}
.toast.show{transform:translateX(-50%) translateY(0) translateZ(0);opacity:1;visibility:visible;pointer-events:all;
  transition:opacity .35s cubic-bezier(.4,0,.2,1),transform .4s var(--spring),visibility 0s linear 0s}"""
    content = content[:toast_css_old.start()] + clean_toast_css + content[toast_css_old.end():]
    print("Fix 4: Toast CSS fixed")
else:
    print("Fix 4: Toast CSS pattern not found, skipping")

# 5. FIX NOTIFICATION PANEL ANIMATION CSS
notif_css_old = re.search(r'\.notif-panel\{position:fixed;top:calc\(var\(--top-h\) \+ 8px\).*?\.notif-panel\.open\{display:flex;transform:translateY\(0\) scale\(1\) translateZ\(0\);opacity:1;pointer-events:all\}', content, re.DOTALL)
if notif_css_old:
    clean_notif_css = """.notif-panel{position:fixed;top:calc(var(--top-h) + 8px);right:16px;width:380px;max-width:calc(100vw - 32px);
  z-index:300;background:rgba(12,14,26,.92);backdrop-filter:var(--blur);-webkit-backdrop-filter:var(--blur);
  border:1px solid var(--gb2);border-radius:var(--r3);box-shadow:0 32px 80px rgba(0,0,0,.7);
  display:flex;flex-direction:column;overflow:hidden;max-height:70vh;
  transform:translateY(-10px) scale(.96) translateZ(0);opacity:0;visibility:hidden;pointer-events:none;
  transition:opacity .3s var(--ease),transform .3s var(--spring),visibility 0s linear .3s;will-change:transform,opacity}
.notif-panel.open{transform:translateY(0) scale(1) translateZ(0);opacity:1;visibility:visible;pointer-events:all;
  transition:opacity .3s var(--ease),transform .3s var(--spring),visibility 0s linear 0s}"""
    content = content[:notif_css_old.start()] + clean_notif_css + content[notif_css_old.end():]
    print("Fix 5: NotifPanel CSS fixed")
else:
    print("Fix 5: NotifPanel CSS pattern not found, skipping")

# 6. ADD MOBILE KEYBOARD CSS before </style>
mobile_keyboard_css = """/* === MOBILE KEYBOARD RESIZE FIX === */
#app.keyboard-open .bottom-nav { display:none; }
#app.keyboard-open #mainContent { padding-bottom: 16px !important; }
@supports(height: 100dvh){
  .auth-wrap { min-height:100dvh; }
  #app { height:100dvh; }
}
/* Focus a11y */
*:focus-visible{outline:2px solid #5B8BFF;outline-offset:2px;border-radius:6px}
.btn:focus-visible,.ico-btn:focus-visible{outline-offset:3px}
/* Reduced motion */
@media(prefers-reduced-motion:reduce){*,*::before,*::after{animation-duration:.01ms !important;animation-iteration-count:1 !important;transition-duration:.01ms !important}.bg-blob{animation:none}}
"""
# Only add once before the first </style>
if '/* === MOBILE KEYBOARD RESIZE FIX === */' not in content:
    content = content.replace('</style>', mobile_keyboard_css + '</style>', 1)
    print("Fix 6: Mobile keyboard CSS added")
else:
    print("Fix 6: Already present, skipping")

# 7. FIX toggleNotifPanel JS
toggle_notif_old = """window.toggleNotifPanel = () => {
  const p = $('notifPanel');
  const isOpen = p.classList.contains('open');
  if(isOpen) {
    p.classList.remove('open');
    // Wait for opacity transition then hide
    setTimeout(() => { if(!p.classList.contains('open')) p.style.display='none'; }, 320);
  } else {
    p.style.display = 'flex';
    // Trigger transition on next frame
    requestAnimationFrame(() => requestAnimationFrame(() => p.classList.add('open')));
    renderNotifPanel();
  }
};"""
toggle_notif_new = """window.toggleNotifPanel = () => {
  const p = $('notifPanel');
  const isOpen = p.classList.contains('open');
  if(isOpen) {
    p.classList.remove('open');
  } else {
    requestAnimationFrame(() => { p.classList.add('open'); renderNotifPanel(); });
  }
};"""
if toggle_notif_old in content:
    content = content.replace(toggle_notif_old, toggle_notif_new)
    print("Fix 7: toggleNotifPanel fixed")
else:
    print("Fix 7: toggleNotifPanel pattern not found exactly, trying regex")
    content = re.sub(r"window\.toggleNotifPanel\s*=\s*\(\)\s*=>\s*\{.*?setTimeout\(.*?320\).*?\}\s*\};", toggle_notif_new, content, flags=re.DOTALL)

# 7b. Fix click-outside listener
click_old = "setTimeout(() => { if(!p.classList.contains('open')) p.style.display='none'; }, 320);"
if click_old in content:
    content = content.replace(click_old, '')
    print("Fix 7b: Click-outside setTimeout removed")

# 8. FIX toast JS function - NOTE: use unicode escapes to avoid emoji corruption
toast_old_pattern = re.search(r"function toast\(title,\s*msg='',\s*type='s'\)\s*\{.*?if\('vibrate' in navigator\) navigator\.vibrate\(40\);\s*\}", content, re.DOTALL)
toast_new_js = """function toast(title, msg='', type='s') {
  const icons = {s:'\u2713',e:'\u2715',w:'\u26a0',i:'\u2139'};
  $('toastIco').className = `ti-ico ${type}`;
  $('toastIco').textContent = icons[type]||'\u2139';
  $('toastTitle').textContent = title;
  $('toastMsg').textContent = msg;
  const el = $('toast');
  clearTimeout(toastTimer);
  el.classList.remove('show');
  requestAnimationFrame(() => requestAnimationFrame(() => el.classList.add('show')));
  toastTimer = setTimeout(() => el.classList.remove('show'), 4200);
  if('vibrate' in navigator) navigator.vibrate(40);
}"""
if toast_old_pattern:
    content = content[:toast_old_pattern.start()] + toast_new_js + content[toast_old_pattern.end():]
    print("Fix 8: toast() JS fixed")
else:
    print("Fix 8: toast pattern not found, skipping")

# 9. REPLACE eval() in readNotif
read_notif_old = re.search(r"window\.readNotif\s*=\s*\(id\)\s*=>\s*\{.*?saveState\(\);\s*updateNotifBadge\(\);\s*renderNotifPanel\(\);\s*\};", content, re.DOTALL)
read_notif_new = """window.readNotif = (id) => {
  const n = state.notifications.find(x=>x.id===id);
  if(n) {
    n.read = true;
    if(n.action) {
      const p = document.getElementById('notifPanel');
      if(p) p.classList.remove('open');
      try {
        const actionFn = window._notifActions && window._notifActions[n.action];
        if(actionFn) actionFn();
        else if(n.action.startsWith('navigateTo')) {
          const viewMatch = n.action.match(/navigateTo\(['\"](.*?)['"]\)/);
          if(viewMatch) navigateTo(viewMatch[1]);
        }
      } catch(e) { console.error('Notif action error', e); }
    }
  }
  saveState(); updateNotifBadge(); renderNotifPanel();
};"""
if read_notif_old:
    content = content[:read_notif_old.start()] + read_notif_new + content[read_notif_old.end():]
    print("Fix 9: eval() removed from readNotif")
else:
    print("Fix 9: readNotif pattern not found, skipping")

# 10. REPLACE inline PWA in initPWA
pwa_old = re.search(r'function initPWA\(\)\{.*?navigator\.serviceWorker\.register\(URL\.createObjectURL\(blob\)\)\.catch\(\(\)=>\{\}\);\s*\}', content, re.DOTALL)
pwa_new = """function initPWA(){
  // Manifest is linked in <head> as manifest.json
  // Service Worker - register external sw.js
  if('serviceWorker' in navigator){
    navigator.serviceWorker.register('./sw.js').catch(err => console.warn('SW registration failed:', err));
  }"""
if pwa_old:
    content = content[:pwa_old.start()] + pwa_new + content[pwa_old.end():]
    print("Fix 10: initPWA() refactored to use external sw.js")
else:
    print("Fix 10: initPWA pattern not found, skipping")

# 11. ADD visual viewport listener before initPullToRefresh
viewport_code = """// === VISUAL VIEWPORT (keyboard resize handler) ===
function initVisualViewport() {
  if (!window.visualViewport) return;
  const app = document.getElementById('app');
  let initialHeight = window.visualViewport.height;
  window.visualViewport.addEventListener('resize', () => {
    const currentHeight = window.visualViewport.height;
    const keyboardOpen = (initialHeight - currentHeight) > 100;
    if (app) app.classList.toggle('keyboard-open', keyboardOpen);
    const mainContent = document.getElementById('mainContent');
    if (mainContent) {
      mainContent.style.maxHeight = keyboardOpen ? (currentHeight - 66 + 'px') : '';
    }
  });
  window.visualViewport.addEventListener('scroll', () => {
    const offset = window.visualViewport.offsetTop || 0;
    const topbar = document.querySelector('.topbar');
    const bottomNav = document.querySelector('.bottom-nav');
    const toast = document.getElementById('toast');
    if (topbar) topbar.style.top = offset + 'px';
    if (bottomNav) bottomNav.style.bottom = -offset + 'px';
    if (toast) toast.style.top = (74 + offset) + 'px';
  });
}

function initPullToRefresh(){"""
if 'function initPullToRefresh(){' in content and 'initVisualViewport' not in content:
    content = content.replace('function initPullToRefresh(){', viewport_code)
    print("Fix 11: initVisualViewport() added")
elif 'initVisualViewport' in content:
    print("Fix 11: initVisualViewport already present")
else:
    print("Fix 11: initPullToRefresh not found, skipping")

# 12. UPDATE the setTimeout init call
old_boot = "setTimeout(()=>{ initPWA(); initPullToRefresh(); applyI18n(); updateFAB(); }, 100);"
new_boot = "setTimeout(()=>{ initPWA(); initPullToRefresh(); initVisualViewport(); applyI18n(); updateFAB(); }, 100);"
if old_boot in content:
    content = content.replace(old_boot, new_boot)
    print("Fix 12: Boot sequence updated")
else:
    print("Fix 12: Boot sequence already updated or not found")

with open(dest_file, 'w', encoding='utf-8') as f:
    f.write(content)

print("\nDone! File saved to:", dest_file)
