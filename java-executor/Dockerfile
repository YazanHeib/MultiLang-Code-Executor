FROM dvmarques/openjdk-17-jdk-alpine-with-timezone


WORKDIR /app


COPY app.py .


RUN apk add --no-cache python3 py3-pip && \
    pip3 install flask


EXPOSE 5000


CMD [ "python3", "app.py"]

