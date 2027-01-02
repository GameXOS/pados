set -eu
umask 022
mkdir -p /tmp/live
cp index.html logo.png tv.html /tmp/live/
python3 -u network.py &
NET_PID=$!
sed "s/PORT_NUMBER/${PORT:-8080}/g" nginx.conf >/tmp/night.conf
nginx -c /tmp/night.conf
cp admin.html /tmp/live/admin.html
python3 -u studio.py &
MAIN_PID=$!
while kill -0 "$MAIN_PID" && kill -0 "$NET_PID"; do sleep 3; done
exit 1
