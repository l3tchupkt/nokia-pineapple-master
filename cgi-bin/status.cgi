#!/bin/sh
printf "Content-Type: application/json\n\n"

CPU=$(top -n1 | grep "CPU:" | awk '{print $2}' | tr -d '%')
[ -z "$CPU" ] && CPU=0

RAM_TOTAL=$(free | grep "Mem:" | awk '{print $2}')
RAM_FREE=$(free | grep "Mem:" | awk '{print $4}')
RAM_PCT=$(( (RAM_TOTAL - RAM_FREE) * 100 / RAM_TOTAL ))
RAM_LABEL="$((RAM_FREE / 1024))MB free"

UP=$(uptime | awk '{print $3" "$4}' | tr -d ',')
CLIENTS=$(cat /tmp/dhcp.leases 2>/dev/null | wc -l)

cat <<EOF
{
  "cpu_percent": $CPU,
  "ram_percent": $RAM_PCT,
  "ram_label": "$RAM_LABEL",
  "uptime": "$UP",
  "clients": $CLIENTS
}
EOF
