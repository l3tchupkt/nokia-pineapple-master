#!/bin/sh
echo "Content-Type: application/json"
echo ""

read -n "$CONTENT_LENGTH" QUERY_STRING
ACTION=$(echo "$QUERY_STRING" | sed -n 's/.*"action":"\([^"]*\)".*/\1/p')
DOMAIN=$(echo "$QUERY_STRING" | sed -n 's/.*"domain":"\([^"]*\)".*/\1/p')
IP=$(echo "$QUERY_STRING" | sed -n 's/.*"ip":"\([^"]*\)".*/\1/p')

CONF="/tmp/pineapple_dnsmasq.conf"

if [ "$ACTION" = "add" ]; then
    echo "address=/$DOMAIN/${IP:-192.168.1.1}" >> $CONF
    killall dnsmasq 2>/dev/null
    dnsmasq -C /configs/etc/dnsmasq.conf --addn-hosts=/dev/null --conf-file=$CONF &
    echo "{\"ok\": true, \"msg\": \"DNS rule added: $DOMAIN -> $IP\"}"
elif [ "$ACTION" = "flush" ]; then
    rm -f $CONF
    touch $CONF
    killall dnsmasq 2>/dev/null
    dnsmasq -C /configs/etc/dnsmasq.conf --addn-hosts=/dev/null &
    echo "{\"ok\": true, \"msg\": \"DNS rules flushed\"}"
else
    echo "{\"error\": \"Invalid action\"}"
fi
