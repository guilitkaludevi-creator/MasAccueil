# Image Docker HDS v2 (non-root) — Application statique / PWA
# Compatible Clever Cloud HDS v2 (git push direct), Scaleway HDS v2, OVHcloud HDS v2, 3DS Outscale.
FROM nginxinc/nginx-unprivileged:1.27-alpine
COPY nginx.hds.conf /etc/nginx/conf.d/default.conf
COPY index.html manifest.json sw.js /usr/share/nginx/html/
EXPOSE 8080
HEALTHCHECK --interval=30s --timeout=3s CMD wget -qO- http://127.0.0.1:8080/health || exit 1
