"""
dns spoofing

listen for victim's dns queries, and answer with fake ips
"""


def spoof(victim_ip, fake_records):
    # victim_ip is the host we already poisoned
    # sniff the victim's dns questions (udp port 53)
    # send back a fake answers base on fake_records
    pass
