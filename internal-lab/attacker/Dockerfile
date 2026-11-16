# attacker - player workstation for the Pinecrest internal pentest lab
# Usage:  docker exec -it attacker bash
FROM debian:bookworm-slim

RUN apt-get update && apt-get install -y --no-install-recommends \
        nmap ncat netcat-openbsd curl wget dnsutils mariadb-client \
        openssh-client sshpass sqlmap gobuster dirb hydra \
        python3 python3-requests iproute2 iputils-ping procps \
        vim nano less file tmux ca-certificates \
    && rm -rf /var/lib/apt/lists/*

# Handy defaults
RUN printf 'export PS1="\\[\\e[1;31m\\]attacker\\[\\e[0m\\]:\\w# "\n' >> /root/.bashrc \
 && printf 'alias ll="ls -la"\n' >> /root/.bashrc

COPY motd.txt /etc/motd.txt
RUN echo 'cat /etc/motd.txt' >> /root/.bashrc

WORKDIR /root
CMD ["sleep", "infinity"]
