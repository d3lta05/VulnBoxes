#!/bin/bash
set -e
gen() { head -c 16 /dev/urandom | od -An -tx1 | tr -d ' \n'; }
USER_FLAG="${USER_FLAG:-$(gen)}"
ROOT_FLAG="${ROOT_FLAG:-$(gen)}"

echo "$USER_FLAG" > /home/svc_label/user.txt
chown root:svc_label /home/svc_label/user.txt && chmod 640 /home/svc_label/user.txt
echo "$ROOT_FLAG" > /root/root.txt && chmod 600 /root/root.txt
echo "[organizer] web02 user.txt = $USER_FLAG"
echo "[organizer] web02 root.txt = $ROOT_FLAG"

cd /opt/labelforge
exec runuser -u svc_label -- python3 app.py
