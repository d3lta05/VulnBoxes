#!/bin/bash
# Runs every minute from /etc/cron.d/cleanup-uploads (as root).
# Removes receipts older than 2 hours.
find /var/www/html/uploads -type f -mmin +120 -delete
