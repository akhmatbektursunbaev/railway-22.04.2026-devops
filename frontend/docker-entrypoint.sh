#!/bin/sh
set -e

: "${PORT:=80}"
: "${VITE_API_URL:=}"

cat > /usr/share/nginx/html/config.js << EOF
window.API_URL = "${VITE_API_URL}";
EOF

sed -i "s/\${PORT}/${PORT}/g" /etc/nginx/conf.d/default.conf

exec "$@"
