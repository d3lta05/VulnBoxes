# Sunk Cost Savings & Loan -- intentionally vulnerable HTB-style box
# FOR TRAINING ONLY. Do not expose to the internet.
FROM python:3.12-slim

RUN apt-get update && apt-get install -y --no-install-recommends \
        iputils-ping openssh-server sudo procps netcat-openbsd less nano \
    && rm -rf /var/lib/apt/lists/* \
    && pip install --no-cache-dir flask==3.0.3

# --- Users -------------------------------------------------------------------
# bankweb : runs the web app (foothold user, no password)
# teller  : real user, password reused from the app config (user.txt)
RUN useradd -m -s /bin/bash bankweb \
 && useradd -m -s /bin/bash teller \
 && echo 'teller:Overdraft2026!' | chpasswd \
 && chmod 750 /home/teller \
 && ln -sf /dev/null /home/teller/.bash_history \
 && ln -sf /dev/null /root/.bash_history

# --- Privesc: teller can run find as root (GTFOBins) -------------------------
RUN echo 'teller ALL=(root) NOPASSWD: /usr/bin/find' > /etc/sudoers.d/teller \
 && chmod 440 /etc/sudoers.d/teller

# --- SSH ---------------------------------------------------------------------
RUN mkdir -p /run/sshd \
 && sed -i 's/^#\?PasswordAuthentication.*/PasswordAuthentication yes/' /etc/ssh/sshd_config \
 && sed -i 's/^#\?PermitRootLogin.*/PermitRootLogin no/' /etc/ssh/sshd_config \
 && echo 'AllowUsers teller' >> /etc/ssh/sshd_config

# --- Web app -----------------------------------------------------------------
COPY app/ /opt/bank/
RUN python3 /opt/bank/init_db.py /opt/bank/bank.db \
 && rm /opt/bank/init_db.py \
 && chown -R bankweb:bankweb /opt/bank

COPY entrypoint.sh /entrypoint.sh
RUN chmod 700 /entrypoint.sh

EXPOSE 5000 22
ENTRYPOINT ["/entrypoint.sh"]
