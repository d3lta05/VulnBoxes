#!/bin/bash
# Portal deploy helper - pushes /var/www/html to the web servers.
# Must be run as jsmith.
# TODO(jsmith): switch this to SSH keys, the password is in here in plain text
export SSHPASS='Pinecrest#Summer26'
sshpass -e rsync -az /var/www/html/ jsmith@web01:/var/www/html/
