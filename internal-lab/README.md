# Pinecrest Logistics: Internal Network Pentest Lab

**Difficulty:** Easy | **Boxes:** 4 | **Flags:** 8 (`user.txt` + `root.txt` on each box)

You've been plugged into a network jack inside Pinecrest Logistics, a fictional company. Your job is a classic internal pentest: find every host on `10.10.10.0/24`, get a foothold on each one, and escalate to root.

> ⚠️ Everything here is intentionally vulnerable. The lab network is `internal: true`, so it has no published ports and no internet access, and players only reach it through the attacker container. Keep it that way.

## Network

| Host | IP | Role |
|---|---|---|
| `dns01` | 10.10.10.53 | Internal DNS (BIND9) |
| `web01` | 10.10.10.10 | Intranet portal (Apache/PHP) |
| `web02` | 10.10.10.20 | Dev label-printing service (Flask) |
| `db01` | 10.10.10.30 | Database server (MariaDB) |
| `attacker` | 10.10.10.100 | Your workstation |

Giving players this table is optional. It's more fun if they start with just the subnet and `nmap`.

## Running it (organizers)

```bash
docker compose up -d --build                # first build takes a few minutes
docker compose logs | grep organizer        # all 8 flag values for this run
docker exec -it attacker bash               # player shell
```

Flags are random 32-character hex strings generated on each start. To pin one, set `USER_FLAG` and `ROOT_FLAG` under that service in `docker-compose.yml`.

Reset everything to a clean state:

```bash
docker compose down && docker compose up -d --build
```

Reset one box (for example, after someone breaks web01):

```bash
docker compose up -d --force-recreate web01
```

### Multiple teams

The simplest option is one copy of the lab per team. Copy the folder, then change the project name and subnet in each copy so they don't collide:

```bash
docker compose -p team1 up -d --build
```

Each team then needs its own subnet in `docker-compose.yml` (for example `10.10.11.0/24`) and its own `container_name` values.

## Player brief

> You're on the Pinecrest internal network at `10.10.10.100`. Scope is `10.10.10.0/24`. There are four targets, each with a `user.txt` and a `root.txt`. Every box can be attacked on its own, but credentials you find on one box may help with another. Good luck.

Tools in the attacker box: `nmap`, `ncat`/`nc`, `curl`, `dig`, `mysql`, `ssh`, `sshpass`, `sqlmap`, `gobuster`, dirb wordlists, `hydra`, `python3`, `tmux`.

Hints and full walkthroughs are in `SOLUTIONS.md`.
