FROM node:20-alpine
WORKDIR /app
# Copy only package.json and lock file first for better cache
COPY package.json package-lock.json ./
RUN npm ci --legacy-peer-deps
# Copy the rest of the app
COPY . .
# Build the Next.js app
RUN npm run build
EXPOSE 3005
CMD ["npx", "next", "start", "-p", "3005"]
