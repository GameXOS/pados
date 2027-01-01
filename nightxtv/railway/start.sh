set -eu
umask 022
mkdir -p /tmp/live
cp index.html logo.png /tmp/live/
sed "s/PORT_NUMBER/${PORT:-8080}/g" nginx.conf >/tmp/night.conf
nginx -c /tmp/night.conf
cp admin.html /tmp/live/admin.html
exec python3 -u studio.py
