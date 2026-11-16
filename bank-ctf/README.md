# SunkCost: Sunk Cost Savings & Loan

**Difficulty:** Very Easy | **OS:** Linux | **Flags:** `user.txt`, `root.txt`

A small community bank just launched its new online banking portal. Rumor has it the developer was in a hurry. Get a foothold, find `user.txt`, then become root and grab `root.txt`.

Sunk Cost Savings & Loan is a fictional bank built for CTF training.

> ⚠️ This box is intentionally vulnerable. Run it only on a machine or network you control. Never expose it to the internet.

## Running it (organizers)

```bash
docker compose up -d --build
docker logs sunkcost | grep organizer     # shows this run's user/root flags
```

| Service | Address |
|---|---|
| Web | http://127.0.0.1:8080 |
| SSH | `ssh -p 2222 <user>@127.0.0.1` |

Flags are random 32-character hex strings that change on every container start. To pin them (for a scoreboard, for example), uncomment the `environment:` block in `docker-compose.yml`.

The ports bind to localhost by default. For an event on an isolated LAN, change `127.0.0.1` in `docker-compose.yml` to the host's LAN IP, or run one container per team on different ports.

Reset the box to a clean state:

```bash
docker compose down && docker compose up -d --build
```

## Player info

Target: `http://<host>:8080` (web) and port `2222` (SSH).
Flags: `user.txt` and `root.txt`, HTB style.

Hints are in `SOLUTIONS.md`. Organizers: don't hand that file to players.
