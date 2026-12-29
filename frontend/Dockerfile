FROM node:24.24.0-bookworm-slim

WORKDIR /app
ENV NEXT_TELEMETRY_DISABLED=1
COPY package.json package-lock.json ./
RUN npm ci --no-fund --no-audit
COPY . .
CMD ["npm", "run", "dev", "--", "--hostname", "0.0.0.0"]
