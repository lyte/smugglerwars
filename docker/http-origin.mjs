// adapter-node assumes https when ORIGIN and PROTOCOL_HEADER are unset, so a
// plain HTTP install (CasaOS, a LAN IP, localhost) fails its CSRF check.
// The container only speaks HTTP. Default the scheme to http, and keep
// X-Forwarded-Proto when a reverse proxy sends http or https.
import http from 'node:http';

const HEADER = 'x-forwarded-proto';

if (!process.env.PROTOCOL_HEADER) {
  process.env.PROTOCOL_HEADER = HEADER;
}

function scheme(value) {
  const raw = Array.isArray(value) ? value[0] : value;
  if (typeof raw !== 'string' || raw === '') return null;
  const first = raw.split(',')[0].trim().toLowerCase();
  if (first === 'http' || first === 'https') return first;
  return null;
}

const emit = http.Server.prototype.emit;
http.Server.prototype.emit = function (event, req, ...rest) {
  if (event === 'request' && req?.headers && process.env.PROTOCOL_HEADER?.toLowerCase() === HEADER) {
    req.headers[HEADER] = scheme(req.headers[HEADER]) ?? 'http';
  }
  return emit.call(this, event, req, ...rest);
};
