#!/bin/sh
echo "Content-Type: application/json"
echo ""

CRED_FILE="/flash/pineapple/creds.log"

if [ "$REQUEST_METHOD" = "POST" ]; then
    # Clear credentials
    > "$CRED_FILE"
    echo "{\"status\": \"cleared\"}"
    exit
fi

echo "{\"creds\": ["
FIRST=1
if [ -f "$CRED_FILE" ]; then
    while read -r line; do
        if [ "$FIRST" -ne 1 ]; then echo ","; fi
        # Simple JSON escape for the log line
        ESCAPED=$(echo "$line" | sed 's/"/\\"/g')
        # Expecting format: [time] [ip] [user] [pass]
        TIME=$(echo "$ESCAPED" | awk '{print $1" "$2}')
        IP=$(echo "$ESCAPED" | awk '{print $3}')
        USER=$(echo "$ESCAPED" | awk '{print $4}')
        PASS=$(echo "$ESCAPED" | awk '{print $5}')
        echo "{\"time\": \"$TIME\", \"ip\": \"$IP\", \"username\": \"$USER\", \"password\": \"$PASS\"}"
        FIRST=0
    done < "$CRED_FILE"
fi
echo "]}"
