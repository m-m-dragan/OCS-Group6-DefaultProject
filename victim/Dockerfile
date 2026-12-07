# -----------------------------------------------------------------------------
#  VICTIM image — a lightweight, ordinary host on the segment.
#  Just enough tooling to generate traffic and inspect its own ARP table.
# -----------------------------------------------------------------------------
FROM alpine:3.20

#   curl        - talk to the web server (plaintext creds to sniff)
#   iproute2    - `ip neigh` to see its ARP cache get poisoned
#   net-tools   - classic `arp -a`
#   iputils     - ping
#   tcpdump     - optional, watch its own traffic
RUN apk add --no-cache \
        curl \
        iproute2 \
        net-tools \
        iputils \
        tcpdump

CMD ["sleep", "infinity"]
