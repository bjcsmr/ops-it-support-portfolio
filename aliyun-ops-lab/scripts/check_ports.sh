#!/usr/bin/env bash
for p in 22 80 443 8080 3000 9090 9100 3306 6379; do
  if ss -tulnp | grep -q ":$p "; then echo "[OK] port $p listening"; else echo "[WARN] port $p not listening"; fi
done
