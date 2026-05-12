#!/bin/sh
set -e

cat > /usr/share/nginx/html/config.js << EOF
window.API_URL = "${VITE_API_URL}";
EOF

exec "$@"
