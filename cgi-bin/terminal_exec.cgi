#!/bin/sh
printf "Content-Type: application/json\n\n"

# Simple JSON post data parsing for shell
# This is a very basic parser for {"cmd": "..."}
CMD=$(cat | sed 's/.*"cmd"://; s/}.*//; s/"//g; s/^ //')

if [ -z "$CMD" ]; then
    printf '{"error": "No command provided"}'
    exit
fi

# Execute and capture output
OUT=$(eval "$CMD" 2>&1)
# Escape output for JSON
ESCAPED_OUT=$(printf '%s' "$OUT" | sed 's/\\/\\\\/g; s/"/\\"/g; s/\//\\\//g; s/\b/\\b/g; s/\f/\\f/g; s/\n/\\n/g; s/\r/\\r/g; s/\t/\\t/g')

printf '{"output": "%s"}' "$ESCAPED_OUT"
