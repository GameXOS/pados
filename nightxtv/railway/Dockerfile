FROM alpine:3.22
RUN apk add --no-cache ffmpeg nginx
WORKDIR /app
COPY . .
CMD ["sh","start.sh"]
