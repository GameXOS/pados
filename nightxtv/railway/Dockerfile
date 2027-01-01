FROM alpine:3.22
RUN apk add --no-cache ffmpeg nginx python3 && mkdir -p /run/nginx
WORKDIR /app
COPY . .
CMD ["sh","start.sh"]
