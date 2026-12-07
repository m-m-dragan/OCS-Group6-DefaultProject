# -----------------------------------------------------------------------------
#  ATTACKER image — Python 3 + Scapy + the usual packet-wrangling tools.
# -----------------------------------------------------------------------------
FROM python:3.12-slim

COPY --from=ghcr.io/astral-sh/uv:0.9.2 /uv /uvx /bin/

WORKDIR /app
COPY pyproject.toml uv.lock ./
RUN uv sync --locked --no-dev --no-install-project

# Packet / network tooling:
#   tcpdump      - sniff & verify on the wire
#   iproute2     - `ip neigh` (modern ARP table), `ip addr`
#   net-tools    - classic `arp -a`, `ifconfig`
#   iputils-ping - ping victims to populate ARP caches
#   dsniff       - reference `arpspoof`/`dnsspoof` to compare against your code
#   nmap         - discover hosts on the segment
#   curl         - test HTTP(S) endpoints yourself
#   tcpflow      - reassemble TCP streams (handy to read captured creds)
RUN apt-get update && apt-get install -y --no-install-recommends \
        tcpdump \
        iproute2 \
        net-tools \
        iputils-ping \
        dsniff \
        nmap \
        curl \
        tcpflow \
    && rm -rf /var/lib/apt/lists/*

# Your code lives here (mounted from ./src on the host).
WORKDIR /lab

CMD ["sleep", "infinity"]
