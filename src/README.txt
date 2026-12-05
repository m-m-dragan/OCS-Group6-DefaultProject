Drop your Scapy script(s) in this folder.

It is mounted live into the attacker container at /lab, so you can edit files
here on your Mac and run them immediately inside the container with no rebuild:

    docker compose exec attacker bash
    cd /lab
    python3 your_script.py

A tiny sanity-check example (sanity_check.py) sits alongside this file.
