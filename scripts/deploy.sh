#!/bin/bash
# Deploy script

export DB_PASSWORD="QhOvTnE0UR8FP08W7JIr"
export ADMIN_PASSWORD="U9atNRADTRSwThKH"
export SSH_PASSWORD="NAvgegZ1McCEof7F"

ssh deploy@server "cd /app && git pull && ./restart.sh"
