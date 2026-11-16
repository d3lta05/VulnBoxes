#!/bin/bash
set -e
gen() { head -c 16 /dev/urandom | od -An -tx1 | tr -d ' \n'; }
USER_FLAG="${USER_FLAG:-$(gen)}"
ROOT_FLAG="${ROOT_FLAG:-$(gen)}"

echo "$USER_FLAG" > /home/dbadmin/user.txt
chown root:dbadmin /home/dbadmin/user.txt && chmod 640 /home/dbadmin/user.txt
echo "$ROOT_FLAG" > /root/root.txt && chmod 600 /root/root.txt
echo "[organizer] db01 user.txt = $USER_FLAG"
echo "[organizer] db01 root.txt = $ROOT_FLAG"

ssh-keygen -A >/dev/null 2>&1
/usr/sbin/sshd

mkdir -p /run/mysqld && chown mysql:mysql /run/mysqld
exec mysqld_safe --skip-syslog
