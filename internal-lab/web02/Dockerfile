# web02 - LabelForge dev service
# Foothold: Jinja2 SSTI -> RCE as svc_label (user.txt is in its home)
# Root:     SUID binary calls `tar` without a full path -> PATH hijack
FROM python:3.12-slim

RUN apt-get update && apt-get install -y --no-install-recommends \
        gcc libc6-dev procps iproute2 netcat-openbsd less nano \
    && pip install --no-cache-dir flask==3.0.3

RUN useradd -m -s /bin/bash svc_label \
 && chmod 750 /home/svc_label \
 && ln -sf /dev/null /home/svc_label/.bash_history \
 && ln -sf /dev/null /root/.bash_history

COPY app/ /opt/labelforge/
RUN chown -R root:root /opt/labelforge && chmod -R a+rX /opt/labelforge

# --- Privesc: SUID binary with relative command ------------------------------
COPY label-backup.c /tmp/label-backup.c
RUN gcc -o /usr/local/bin/label-backup /tmp/label-backup.c \
 && chmod 4755 /usr/local/bin/label-backup \
 && rm /tmp/label-backup.c \
 && apt-get purge -y gcc libc6-dev && apt-get autoremove -y \
 && rm -rf /var/lib/apt/lists/*

COPY entrypoint.sh /entrypoint.sh
RUN chmod 700 /entrypoint.sh

EXPOSE 5000
ENTRYPOINT ["/entrypoint.sh"]
