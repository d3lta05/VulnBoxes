#!/bin/bash
set -e
gen() { head -c 16 /dev/urandom | od -An -tx1 | tr -d ' \n'; }
USER_FLAG="${USER_FLAG:-$(gen)}"
ROOT_FLAG="${ROOT_FLAG:-$(gen)}"

echo "$USER_FLAG" > /home/jsmith/user.txt
chown root:jsmith /home/jsmith/user.txt && chmod 640 /home/jsmith/user.txt
echo "$ROOT_FLAG" > /root/root.txt && chmod 600 /root/root.txt
echo "[organizer] web01 user.txt = $USER_FLAG"
echo "[organizer] web01 root.txt = $ROOT_FLAG"

ssh-keygen -A >/dev/null 2>&1
/usr/sbin/sshd
cron

exec apache2-foreground
