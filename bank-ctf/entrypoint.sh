#!/bin/bash
# Generates HTB-style flags on every start (unless set via env), starts sshd,
# then runs the web app as the low-privileged bankweb user.
set -e

gen() { python3 -c 'import secrets; print(secrets.token_hex(16))'; }
USER_FLAG="${USER_FLAG:-$(gen)}"
ROOT_FLAG="${ROOT_FLAG:-$(gen)}"

echo "$USER_FLAG" > /home/teller/user.txt
chown root:teller /home/teller/user.txt
chmod 640 /home/teller/user.txt

echo "$ROOT_FLAG" > /root/root.txt
chmod 600 /root/root.txt

# Only visible via `docker logs` on the host, so players can't see it.
echo "[organizer] user.txt = $USER_FLAG"
echo "[organizer] root.txt = $ROOT_FLAG"

ssh-keygen -A >/dev/null 2>&1
/usr/sbin/sshd

cd /opt/bank
exec runuser -u bankweb -- python3 app.py
