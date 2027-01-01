set -eu
mkdir -p /tmp/live
cp index.html /tmp/live/
sed "s/PORT_NUMBER/${PORT:-8080}/g" nginx.conf >/tmp/night.conf
nginx -c /tmp/night.conf
exec sh stream.sh
