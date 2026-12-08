"""
ssl stripping

we keep the victim on plain http while we talk https to the real server, so the victim's
login details cross our interface in the clear.
"""


def strip(victim_ip, server_ip):
    # catch victim's traffic
    # rewrite the https to http
    # talk to server over https ourselves
    # save any sensitive info?
    pass
