# -----------------------------------------------------------------------------
#  WEBSERVER image — nginx serving a login page over HTTP (:80) and a
#  self-signed TLS endpoint (:443). This is your SSL-strip / DNS-spoof target.
# -----------------------------------------------------------------------------
FROM nginx:1.27-alpine

# openssl is needed once, to bake a self-signed certificate into the image.
RUN apk add --no-cache openssl \
    && mkdir -p /etc/nginx/certs \
    && openssl req -x509 -nodes -newkey rsa:2048 -days 825 \
        -keyout /etc/nginx/certs/server.key \
        -out    /etc/nginx/certs/server.crt \
        -subj "/C=NL/ST=NB/L=Eindhoven/O=LabOnSecurity/CN=login.lab" \
    && apk del openssl

# Site + nginx config.
COPY nginx.conf /etc/nginx/conf.d/default.conf
COPY html/ /usr/share/nginx/html/

EXPOSE 80 443
