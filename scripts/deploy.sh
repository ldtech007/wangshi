#!/usr/bin/env bash
# Build and deploy wangshi.ldtiger.com to the Tencent Cloud server (same box as www.ldtiger.com).
set -euo pipefail
cd "$(dirname "$0")/.."
npm run build
rsync -az --delete --chmod=D755,F644 -e "ssh -i $HOME/.ssh/id_ed25519" dist/ root@119.91.101.132:/var/www/wangshi.ldtiger.com/
echo "deployed to /var/www/wangshi.ldtiger.com/"
