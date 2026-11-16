Two beginner-friendly, intentionally vulnerable CTF labs with a seal theme. 

> ⚠️ **These labs are vulnerable on purpose.** Run them only on a machine or isolated network you control. Never expose them to the internet.

| Lab | Folder | Difficulty | Format | Flags |
|---|---|---|---|---|
| **Harbor Seal Savings & Loan** | [`harborseal-bank/`](harborseal-bank/) | Very easy | One HackTheBox-style box: a fictional bank for seals | 2 |
| **The Rookery** | [`rookery-lab/`](rookery-lab/) | Easy | An internal network pentest against 4 seal-named servers, played from an "orca" attacker box | 8 |

**Harbor Seal Savings & Loan:** Get into the colony's online bank, get a shell, and become the Head Seal. It covers web recon, SQL injection, command injection, password reuse, and a simple `sudo` privilege escalation.

**The Rookery:** You're an orca loose on Sealworks Fish Co.'s private network. Hunt four seals: `harp` (DNS), `monk` (intranet), `leopard` (dev app), and `elephant` (database). It covers DNS zone transfers, file upload bugs, template injection, weak database creds, cron jobs, SUID binaries, and an unnecessary root service.

## Requirements

- [Docker](https://docs.docker.com/get-docker/) with Docker Compose. 
- About 2 GB of free disk space. 

## Quick start

**Harbor Seal Savings & Loan**

```bash
cd harborseal-bank
docker compose up -d --build
```

Then browse to http://127.0.0.1:8080. SSH is on port `2222`.

**The Rookery**

```bash
cd rookery-lab
docker compose up -d --build
docker exec -it orca bash
```

From the orca shell, start with `nmap -sV 10.10.10.0/24`.

## Flags

Flags work like HackTheBox: each box has a `user.txt` and a `root.txt`, each holding a random 32-character hex string. New flags are generated every time a container starts. To see the current flags (organizers only), run this inside the lab's folder:

```bash
docker compose logs | grep organizer
```

To use fixed flags instead, set `USER_FLAG` and `ROOT_FLAG` in that lab's `docker-compose.yml`.

## Resetting and stopping

```bash
docker compose down                          # stop and remove the lab
docker compose down && docker compose up -d --build   # fresh reset
```

## Repo layout

```
.
├── harborseal-bank/     # single-box bank CTF
│   ├── README.md        # setup + player info
│   └── SOLUTIONS.md     # organizer walkthrough (spoilers)
└── rookery-lab/         # 4-box internal network lab + orca attacker box
    ├── README.md
    └── SOLUTIONS.md
```

Each lab's `README.md` has the details for running it. `SOLUTIONS.md` has hints, a full walkthrough, and the fix for each vulnerability. **Don't share the solutions with players.**

## Safety notes

- The bank lab binds only to `127.0.0.1` by default.
- The Rookery runs on an internal-only Docker network with no published ports and no internet access. Players reach it only through the `orca` container.
- All companies, people, and seals in these labs are fictional.

Happy hunting. 🐋
