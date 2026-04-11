FROM node:20-alpine AS build-env

WORKDIR /app

COPY package.json package-lock.json ./
RUN --mount=type=cache,target=/root/.npm npm ci

COPY . .
RUN npm run build

#............................................................................#
FROM node:20-alpine AS runner

ENV NODE_ENV=production
WORKDIR /app

COPY --link --from=builder /app/dist ./dist
RUN --mount=type=cache,target=/root/.npm npm install serve@^14.2.6 --omit=dev

USER node
EXPOSE 3000

CMD ["npx", "serve", "-s", "dist", "-l", "3000"]

#............................................................................#
FROM node:20-alpine AS build

WORKDIR /app
COPY package*.json ./
RUN npm install

COPY . .
RUN npm run build

#............................................................................#
FROM nginx:stable-alpine AS production

COPY --from=build /app/build /usr/share/nginx/html
EXPOSE 80

CMD ["nginx", "-g", "daemon off;"]