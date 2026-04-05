#!/bin/sh
echo "Content-Type: application/json"
echo ""

echo "{\"status\": \"rebooting\"}"
reboot
