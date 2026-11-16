# dns01 - Pinecrest internal DNS (BIND9)
# Foothold: zone transfer (AXFR) open to anyone leaks creds in a TXT record
# User:     ssh as opsadmin
# Root:     unnecessary root-owned "dnsadmin" HTTP service on 127.0.0.1:8053
#           with command injection in the zone parameter
FROM debian:bookworm-slim

RUN apt-get update && apt-get install -y --no-install-recommends \
        bind9 bind9-dnsutils openssh-server python3 curl procps iproute2 net-tools less nano \
    && rm -rf /var/lib/apt/lists/*

RUN useradd -m -s /bin/bash opsadmin \
 && echo 'opsadmin:AXFR-is-n0t-a-backup' | chpasswd \
 && chmod 750 /home/opsadmin \
 && ln -sf /dev/null /home/opsadmin/.bash_history \
 && ln -sf /dev/null /root/.bash_history

# --- BIND --------------------------------------------------------------------
COPY named.conf.options named.conf.local db.pinecrest.local db.10.10.10 /etc/bind/
RUN chown root:bind /etc/bind/* && chmod 644 /etc/bind/db.* \
 && (test -f /etc/bind/rndc.key || rndc-confgen -a) \
 && chown root:bind /etc/bind/rndc.key && chmod 640 /etc/bind/rndc.key \
 && named-checkconf && named-checkzone pinecrest.local /etc/bind/db.pinecrest.local

# --- Privesc: unnecessary helper service running as root ---------------------
COPY dnsadmin.py /opt/dnsadmin/dnsadmin.py
RUN chmod 755 /opt/dnsadmin && chmod 644 /opt/dnsadmin/dnsadmin.py

# --- SSH ---------------------------------------------------------------------
RUN mkdir -p /run/sshd \
 && sed -i 's/^#\?PasswordAuthentication.*/PasswordAuthentication yes/' /etc/ssh/sshd_config \
 && sed -i 's/^#\?PermitRootLogin.*/PermitRootLogin no/' /etc/ssh/sshd_config

COPY entrypoint.sh /entrypoint.sh
RUN chmod 700 /entrypoint.sh

EXPOSE 53/tcp 53/udp 22
ENTRYPOINT ["/entrypoint.sh"]
