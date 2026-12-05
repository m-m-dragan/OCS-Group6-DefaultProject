# Lab on Offensive Security: Default Project

A Scapy fully-fledged poisoning/spoofing tool for ARP and DNS with SSL stripping capabilities.

basic features:
- "plug-and-play" fully automated implementation
- Code adapts to several scenarios (e.g. different IPs, number of hosts)
- Different operational modes (e.g. silent vs "all out")
- Minimal but usable manual/documentation present

## Run

```powershell
uv sync
uv run main.py
```

# ARP / DNS poisoning + SSL-stripping lab

A small, self-contained Docker lab for developing and testing a Scapy-based
ARP/DNS poisoning + SSL-stripping tool — built for the TU/e *Lab on computer
security* coursework. Everything runs on one private Docker bridge, so the
attack never touches your real network or the internet.

> **Scope / ethics.** This is an isolated sandbox for authorized coursework.
> Only ever run the attack against the containers in this lab, never against a
> network you don't own.

## What's inside

| Host        | IP            | Role                                             |
|-------------|---------------|--------------------------------------------------|
| `attacker`  | `10.10.10.10` | Your workbench: Python + Scapy + packet tools    |
| `victim1`   | `10.10.10.21` | Ordinary host                                    |
| `victim2`   | `10.10.10.22` | Ordinary host                                    |
| `webserver` | `10.10.10.30` | Login page over HTTP (`:80`) and HTTPS (`:443`)  |
| gateway     | `10.10.10.1`  | The Docker bridge itself (acts as the "router")  |

Subnet: `10.10.10.0/24` on bridge `arp-lab-net`.

## Requirements

- Docker Desktop (Compose v2). On a MacBook Air this is far lighter than a VM —
  the containers are tiny and share the host kernel.

## Bring it up

```bash
cd arp-lab
docker compose up -d --build     # first run builds the images (needs internet once)
docker compose ps                # all four should be "running"
```

Enter the attacker's shell:

```bash
docker compose exec attacker bash
```

Quick sanity check that Scapy + the segment work (lists every host's real MAC):

```bash
docker compose exec attacker python3 /lab/sanity_check.py
```

## Your workflow

Your `./src` folder is mounted live at `/lab` inside the attacker. Edit the
script on your Mac in your editor; run it in the container with no rebuild:

```bash
docker compose exec attacker bash
cd /lab
python3 my_arp_poison.py
```

## Verifying the attack worked

**1. See a victim's real (clean) ARP table first**

```bash
docker compose exec victim1 ip neigh        # modern view
docker compose exec victim1 arp -a          # classic view
```

Note the MAC listed for `10.10.10.22` (victim2) or `10.10.10.1` (gateway).

**2. Run your poisoning script on the attacker**, then look again:

```bash
docker compose exec victim1 ip neigh
```

If the MAC for the target IP is now the **attacker's** MAC (`10.10.10.10`'s),
the cache is poisoned. Get the attacker's MAC with:

```bash
docker compose exec attacker ip link show eth0
```

**3. Sniff the redirected traffic** on the attacker (needs IP forwarding on so
victims stay connected — set `net.ipv4.ip_forward=1`, which your script or
`sysctl` can do thanks to `NET_ADMIN`):

```bash
docker compose exec attacker tcpdump -i eth0 -n host 10.10.10.21
```

**4. Generate victim traffic to capture.** From another terminal, have a victim
hit the web server over plaintext HTTP and submit the login form:

```bash
docker compose exec victim1 curl -s http://10.10.10.30/login \
    -d 'username=alice&password=hunter2'
```

With victim1 poisoned and forwarding through the attacker, that POST (creds in
the clear) crosses the attacker's interface — grep for it:

```bash
docker compose exec attacker tcpdump -i eth0 -A -s0 'tcp port 80' | grep -i password
```

The HTTPS endpoint (`https://10.10.10.30/`, self-signed) is there so you can
demonstrate that TLS hides the same data — and build/test SSL stripping to
downgrade a victim from HTTPS to HTTP.

## Handy commands

```bash
docker compose logs webserver          # web server logs
docker compose exec attacker bash      # attacker shell
docker compose restart victim1         # reset a victim (clears its ARP cache)
docker compose down                    # stop & remove everything
docker compose down --rmi local        # also delete the built images
```

## Adding more victims

Copy a `victimN` block in `docker-compose.yml`, give it a new name/hostname and
a free IP in `10.10.10.0/24`, then `docker compose up -d`.

## Notes & gotchas

- **`ip_forward`**: without it, a poisoned victim loses connectivity (you've
  black-holed its traffic). Enable it on the attacker to run a transparent MITM.
- **Docker bridge L2**: containers on a user-defined bridge share one L2
  segment, so ARP replies are honored just like on a real LAN switch.
- **First build needs internet** (apt/apk/pip). After that the lab is fully
  offline — the attack traffic never leaves the bridge.
- The web server's cert is self-signed; victim `curl` needs `-k` to accept it
  over HTTPS (that's fine, it's the point).
