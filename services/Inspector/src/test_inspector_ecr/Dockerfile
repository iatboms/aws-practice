FROM ubuntu:18.04

RUN apt-get update && apt-get install -y \
    apache2 \
    curl \
    openssl \
    python3-pip

RUN pip3 install requests==2.19.1

CMD ["apache2ctl", "-D", "FOREGROUND"]