# web01 - Pinecrest intranet portal
# Foothold: unrestricted file upload -> PHP webshell as www-data
# User:     plaintext password in /opt/deploy/deploy.sh -> ssh as jsmith
# Root:     root cron job runs a script that the itops group can edit
FROM php:8.2-apache

RUN apt-get update && apt-get install -y --no-install-recommends \
        cron openssh-server sudo procps iproute2 netcat-openbsd python3 less nano \
    && rm -rf /var/lib/apt/lists/*

# --- Users -------------------------------------------------------------------
RUN groupadd itops \
 && useradd -m -s /bin/bash -G itops jsmith \
 && echo 'jsmith:Pinecrest#Summer26' | chpasswd \
 && chmod 750 /home/jsmith \
 && ln -sf /dev/null /home/jsmith/.bash_history \
 && ln -sf /dev/null /root/.bash_history

# --- Web app -----------------------------------------------------------------
COPY html/ /var/www/html/
RUN mkdir -p /var/www/html/uploads \
 && chown -R root:root /var/www/html \
 && chown www-data:www-data /var/www/html/uploads \
 && chmod 755 /var/www/html/uploads

# --- Lateral movement: world-readable deploy script with jsmith's password ---
COPY deploy.sh /opt/deploy/deploy.sh
RUN chmod 755 /opt/deploy /opt/deploy/deploy.sh

# --- Privesc: root cron job running a group-writable script ------------------
COPY cleanup_uploads.sh /opt/scripts/cleanup_uploads.sh
RUN chown root:itops /opt/scripts/cleanup_uploads.sh \
 && chmod 775 /opt/scripts/cleanup_uploads.sh \
 && printf '* * * * * root /opt/scripts/cleanup_uploads.sh\n' > /etc/cron.d/cleanup-uploads \
 && chmod 644 /etc/cron.d/cleanup-uploads \
 && sed -i 's/^\(session\s\+required\s\+pam_loginuid.so\)/#\1/' /etc/pam.d/cron

# --- SSH ---------------------------------------------------------------------
RUN mkdir -p /run/sshd \
 && sed -i 's/^#\?PasswordAuthentication.*/PasswordAuthentication yes/' /etc/ssh/sshd_config \
 && sed -i 's/^#\?PermitRootLogin.*/PermitRootLogin no/' /etc/ssh/sshd_config

COPY entrypoint.sh /entrypoint.sh
RUN chmod 700 /entrypoint.sh

EXPOSE 80 22
ENTRYPOINT ["/entrypoint.sh"]
