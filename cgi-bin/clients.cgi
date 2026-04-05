#!/bin/sh
echo "Content-Type: application/json"
echo ""

# Get DHCP leases for clients
# Format: [timestamp] [mac] [ip] [hostname] [client-id]
LEASES="/var/lib/misc/dnsmasq.leases"
if [ ! -f "$LEASES" ]; then
    LEASES="/tmp/dhcp.leases"
fi

echo "{\"clients\": ["
FIRST=1
while read -r ts mac ip hostname cid; do
    if [ "$FIRST" -ne 1 ]; then echo ","; fi
    echo "{\"ip\": \"$ip\", \"mac\": \"$mac\", \"hostname\": \"$hostname\", \"since\": \"$ts\"}"
    FIRST=0
done < "$LEASES"
echo "]}"
