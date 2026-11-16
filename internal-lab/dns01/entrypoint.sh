#!/bin/bash
set -e
gen() { head -c 16 /dev/urandom | od -An -tx1 | tr -d ' \n'; }
USER_FLAG="${USER_FLAG:-$(gen)}"
ROOT_FLAG="${ROOT_FLAG:-$(gen)}"

echo "$USER_FLAG" > /home/opsadmin/user.txt
chown root:opsadmin /home/opsadmin/user.txt && chmod 640 /home/opsadmin/user.txt
echo "$ROOT_FLAG" > /root/root.txt && chmod 600 /root/root.txt
echo "[organizer] dns01 user.txt = $USER_FLAG"
echo "[organizer] dns01 root.txt = $ROOT_FLAG"

ssh-keygen -A >/dev/null 2>&1
/usr/sbin/sshd

# The unnecessary service, running as root
nohup python3 /opt/dnsadmin/dnsadmin.py >/dev/null 2>&1 &

mkdir -p /run/named && chown bind:bind /run/named
exec named -u bind -f
