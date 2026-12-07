#!/usr/bin/env python3
"""
sanity_check.py — confirms Scapy works and the lab segment is reachable.

This is NOT the attack. It just does a passive-ish ARP sweep of the /24 so you
can see the other hosts and their real MACs before you start poisoning. Run it
inside the attacker container:

    docker compose exec attacker python3 /lab/sanity_check.py
"""
from scapy.all import ARP, Ether, srp

SUBNET = "10.10.10.0/24"
IFACE = "eth0"  # the attacker's interface on the lab bridge


def main() -> None:
    # Broadcast "who has <ip>?" for the whole subnet and collect replies.
    request = Ether(dst="ff:ff:ff:ff:ff:ff") / ARP(pdst=SUBNET)
    answered, _ = srp(request, iface=IFACE, timeout=3, verbose=False)

    print(f"{'IP':<16} MAC")
    print("-" * 34)
    for _, reply in sorted(answered, key=lambda r: r[1].psrc):
        print(f"{reply.psrc:<16} {reply.hwsrc}")


if __name__ == "__main__":
    main()
