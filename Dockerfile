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
RUN mkdir -p /data && chown node:node /data
WORKDIR /app
COPY --from=build --chown=node:node /app/build ./build
COPY --from=build --chown=node:node /app/package.json ./
COPY --from=build --chown=node:node /app/node_modules ./node_modules
USER node
ENV NODE_ENV=production \
    PORT=3000 \
    HOST=0.0.0.0 \
    DATA_DIR=/data \
    PUBLIC_VERSION=$APP_VERSION \
    PUBLIC_COMMIT=$APP_COMMIT \
    PUBLIC_BUILD_DATE=$APP_DATE
EXPOSE 3000
VOLUME ["/data"]
CMD ["node", "build/index.js"]
