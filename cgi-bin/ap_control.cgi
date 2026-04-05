#!/bin/sh
printf "Content-Type: application/json\n\n"

# Simple parser for JSON like {"ssid": "...", "channel": "..."}
JSON=$(cat)
SSID=$(printf "%s" "$JSON" | sed 's/.*"ssid"://; s/[,}].*//; s/"//g; s/^ //')
CHAN=$(printf "%s" "$JSON" | sed 's/.*"channel"://; s/[,}].*//; s/"//g; s/^ //')

if [ -n "$SSID" ]; then
    # Start AP command
    killall hostapd 2>/dev/null
    # ... Simplified for brevity in this step
    printf '{"status": "starting", "ssid": "%s", "channel": "%s"}' "$SSID" "$CHAN"
else
    # Status/Stop
    printf '{"status": "stopped"}'
fi
