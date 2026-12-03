# Multi-arch image. Build with buildx for linux/amd64 and linux/arm64.
FROM node:22-bookworm-slim AS build
RUN apt-get update \
  && apt-get install -y --no-install-recommends python3 make g++ \
  && rm -rf /var/lib/apt/lists/*
WORKDIR /app
COPY package.json package-lock.json ./
RUN npm ci
COPY . .
ARG APP_VERSION=0.1.0
ARG APP_COMMIT=dev
ARG APP_DATE=
ENV PUBLIC_VERSION=$APP_VERSION \
    PUBLIC_COMMIT=$APP_COMMIT \
    PUBLIC_BUILD_DATE=$APP_DATE
RUN npm run build && npm prune --omit=dev

FROM node:22-bookworm-slim
ARG APP_VERSION=0.1.0
ARG APP_COMMIT=dev
ARG APP_DATE=
# Entrypoint starts as root so it can chown a root-owned /data mount,
# then drops to the node user with setpriv.
RUN mkdir -p /data
WORKDIR /app
COPY --from=build --chown=node:node /app/build ./build
COPY --from=build --chown=node:node /app/package.json ./
COPY --from=build --chown=node:node /app/node_modules ./node_modules
COPY docker/http-origin.mjs ./docker/http-origin.mjs
COPY docker/entrypoint.sh /usr/local/bin/docker-entrypoint.sh
RUN chmod 755 /usr/local/bin/docker-entrypoint.sh
ENV NODE_ENV=production \
    PORT=7757 \
    HOST=0.0.0.0 \
    DATA_DIR=/data \
    NODE_OPTIONS="--import /app/docker/http-origin.mjs" \
    PUBLIC_VERSION=$APP_VERSION \
    PUBLIC_COMMIT=$APP_COMMIT \
    PUBLIC_BUILD_DATE=$APP_DATE
EXPOSE 7757
VOLUME ["/data"]
ENTRYPOINT ["docker-entrypoint.sh"]
CMD ["node", "build/index.js"]
