# db01 - Pinecrest MariaDB server
# Foothold: MySQL exposed with weak creds (webapp:webapp, also leaked on web01)
# User:     plaintext creds in pinecrest.it_accounts -> ssh as dbadmin
# Root:     dbadmin can `sudo mysql` -> `\! /bin/bash`
FROM debian:bookworm-slim

RUN apt-get update && apt-get install -y --no-install-recommends \
        mariadb-server mariadb-client openssh-server sudo procps iproute2 less nano \
    && rm -rf /var/lib/apt/lists/*

RUN useradd -m -s /bin/bash dbadmin \
 && echo 'dbadmin:Backup2026!' | chpasswd \
 && chmod 750 /home/dbadmin \
 && ln -sf /dev/null /home/dbadmin/.bash_history \
 && ln -sf /dev/null /root/.bash_history

# --- Privesc: sudo on the mysql client (GTFOBins) ----------------------------
RUN echo 'dbadmin ALL=(root) NOPASSWD: /usr/bin/mysql' > /etc/sudoers.d/dbadmin \
 && chmod 440 /etc/sudoers.d/dbadmin

# --- MariaDB: listen on all interfaces and seed data -------------------------
COPY init.sql /tmp/init.sql
RUN sed -i 's/^bind-address.*/bind-address = 0.0.0.0/' /etc/mysql/mariadb.conf.d/50-server.cnf \
 && mkdir -p /run/mysqld && chown mysql:mysql /run/mysqld \
 && (mysqld_safe --skip-syslog &) \
 && for i in $(seq 1 30); do mysqladmin ping --silent && break; sleep 1; done \
 && mysql < /tmp/init.sql \
 && mysqladmin shutdown \
 && rm /tmp/init.sql

# --- SSH ---------------------------------------------------------------------
RUN mkdir -p /run/sshd \
 && sed -i 's/^#\?PasswordAuthentication.*/PasswordAuthentication yes/' /etc/ssh/sshd_config \
 && sed -i 's/^#\?PermitRootLogin.*/PermitRootLogin no/' /etc/ssh/sshd_config

COPY entrypoint.sh /entrypoint.sh
RUN chmod 700 /entrypoint.sh

EXPOSE 3306 22
ENTRYPOINT ["/entrypoint.sh"]
