#!/bin/sh
# CasaOS and other hosts bind-mount /data as root. The server runs as the
# unprivileged node user, so the mount has to be writable before the process
# drops root. setpriv is part of Debian's util-linux, already in the base
# image on both amd64 and arm64.
set -eu

if [ "$(id -u)" = 0 ]; then
  mkdir -p /data
  chown -R node:node /data
  chmod -R u+rwX /data
  exec setpriv --reuid=node --regid=node --init-groups --inh-caps=-all "$@"
fi

exec "$@"
