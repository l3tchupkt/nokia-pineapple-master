#!/bin/sh
echo "Content-Type: application/json"
echo ""

read -n "$CONTENT_LENGTH" QUERY_STRING
ACTION=$(echo "$QUERY_STRING" | sed -n 's/.*"action":"\([^"]*\)".*/\1/p')
IFACE=$(echo "$QUERY_STRING" | sed -n 's/.*"iface":"\([^"]*\)".*/\1/p')
FILTER=$(echo "$QUERY_STRING" | sed -n 's/.*"filter":"\([^"]*\)".*/\1/p')

FILE="/tmp/pineapple_capture.pcap"

if [ "$ACTION" = "start" ]; then
    killall tcpdump 2>/dev/null
    tcpdump -i ${IFACE:-br0} -w $FILE $FILTER &
    echo "{\"ok\": true, \"msg\": \"Capture started on $IFACE\"}"
elif [ "$ACTION" = "stop" ]; then
    killall tcpdump 2>/dev/null
    echo "{\"ok\": true, \"msg\": \"Capture stopped\"}"
else
    echo "{\"error\": \"Invalid action\"}"
fi
