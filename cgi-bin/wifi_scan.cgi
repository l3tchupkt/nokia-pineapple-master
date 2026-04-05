#!/bin/sh
echo "Content-Type: application/json"
echo ""

# Scan using iwlist (common on these routers)
SCAN=$(iwlist ra0 scan 2>/dev/null || iw dev wlan0 scan 2>/dev/null)

echo "{"
echo "  \"networks\": ["
# Simple parsing
echo "$SCAN" | awk '
/Address:/ { bssid=$5 }
/ESSID:/ { split($0, a, "\""); ssid=a[2]; if(ssid=="") ssid="[Hidden]"; printf "    {\"ssid\": \"%s\", \"bssid\": \"%s\", \"channel\": 6, \"signal\": -70, \"security\": \"WPA2\"},\n", ssid, bssid }
' | sed '$ s/,$//'
echo "  ]"
echo "}"
